#!/usr/bin/env python3
"""CPU / CUDA training experiment, no Tradition Learning science.

Run under Python with PyTorch and NumPy. Optionally install psutil for RSS.
The output is a raw experiment record; never interpret a CPU-only run as CPU/GPU comparison.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import platform
import statistics
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

# Deterministic cuBLAS configuration must exist before the first CUDA context.
os.environ.setdefault("CUBLAS_WORKSPACE_CONFIG", ":4096:8")

import numpy as np
import torch
from torch import nn

try:
    import psutil
except ImportError:
    psutil = None


PROTOCOL_ID = "TL-RSRC-CPU-GPU-REG-001"
ARCHITECTURE = "Linear(3,64)-Tanh-Linear(64,64)-Tanh-Linear(64,1)"


def cpu_model_name() -> str:
    if sys.platform.startswith("linux"):
        try:
            for line in Path("/proc/cpuinfo").read_text(encoding="utf-8").splitlines():
                if line.startswith("model name") and ":" in line:
                    return line.split(":", 1)[1].strip()
        except OSError:
            pass
    return platform.processor() or "unknown"


def build_model() -> nn.Module:
    return nn.Sequential(
        nn.Linear(3, 64), nn.Tanh(), nn.Linear(64, 64), nn.Tanh(),
        nn.Linear(64, 1),
    )


def make_data(n_train: int, n_test: int, seed: int):
    """One CPU generator per dataset, then identical arrays sent to devices."""
    gen = torch.Generator(device="cpu").manual_seed(seed)

    def draw(n: int, alias_first: int) -> tuple[torch.Tensor, torch.Tensor]:
        area = torch.randint(1, 5, (n,), generator=gen, dtype=torch.int64)
        road = torch.randint(0, 2, (n,), generator=gen, dtype=torch.int64)
        proxy = torch.randint(0, 2, (n,), generator=gen, dtype=torch.int64)
        if alias_first:
            proxy[: min(alias_first, n)] = road[: min(alias_first, n)]
        noise = torch.randn(n, generator=gen, dtype=torch.float32) * 0.8
        target = 4.0 + 3.0 * area + 5.0 * road + 3.0 * area * road + noise
        features = torch.stack(
            ((area.float() - 1.0) / 3.0, road.float(), proxy.float()), dim=1
        ).contiguous()
        return features, (target.float() / 32.0).unsqueeze(1).contiguous()

    train = draw(n_train, 300)
    test = draw(n_test, 0)
    checksum = hashlib.sha256()
    for tensor in (*train, *test):
        checksum.update(tensor.numpy().tobytes(order="C"))
    return train, test, checksum.hexdigest()


def initial_state(seed: int):
    torch.manual_seed(seed)
    model = build_model()  # Created on CPU for device-independent initial tensors.
    state = {k: v.detach().clone() for k, v in model.state_dict().items()}
    checksum = hashlib.sha256()
    for key in sorted(state):
        checksum.update(key.encode("utf-8"))
        checksum.update(state[key].numpy().tobytes(order="C"))
    return state, checksum.hexdigest()


def sync(device: torch.device) -> None:
    if device.type == "cuda":
        torch.cuda.synchronize(device)


def rss_bytes():
    return int(psutil.Process().memory_info().rss) if psutil else None


def run_one(device_name: str, train_cpu, test_cpu, initial_weights, *,
            seed: int, dataset_hash: str, weights_hash: str,
            n_train: int, steps: int, lr: float, inference_reps: int) -> dict:
    device = torch.device(device_name)
    torch.manual_seed(seed)
    start_rss = rss_bytes()
    t0 = time.perf_counter()
    model = build_model()
    model.load_state_dict(initial_weights)
    model = model.to(device)
    optimizer = torch.optim.Adam(model.parameters(), lr=lr, weight_decay=0.0)
    sync(device)
    setup_s = time.perf_counter() - t0

    t0 = time.perf_counter()
    x_train, y_train = (v.to(device) for v in train_cpu)
    x_test, y_test = (v.to(device) for v in test_cpu)
    sync(device)
    transfer_s = time.perf_counter() - t0
    # Untimed warmup: initialize kernels and Adam state; then restore identical
    # initial weights and a fresh optimizer for the measured training run.
    warmup_start = time.perf_counter()
    for _ in range(5):
        optimizer.zero_grad(set_to_none=True)
        warmup_pred = model(x_train)
        warmup_loss = torch.mean((warmup_pred - y_train) ** 2)
        warmup_loss.backward()
        optimizer.step()
    sync(device)
    warmup_s = time.perf_counter() - warmup_start
    del optimizer, warmup_pred, warmup_loss
    model.load_state_dict(initial_weights)
    optimizer = torch.optim.Adam(model.parameters(), lr=lr, weight_decay=0.0)
    sync(device)
    if device.type == "cuda":
        torch.cuda.reset_peak_memory_stats(device)

    t0 = time.perf_counter()
    for _ in range(steps):
        optimizer.zero_grad(set_to_none=True)
        predictions = model(x_train)
        loss = torch.mean((predictions - y_train) ** 2)
        loss.backward()
        optimizer.step()
    sync(device)
    train_s = time.perf_counter() - t0

    model.eval()
    with torch.no_grad():
        sync(device)
        predicted = model(x_test)
        rmse_kusd = float((torch.mean((predicted - y_test) ** 2).sqrt() * 32.0).item())
        mae_kusd = float((torch.mean((predicted - y_test).abs()) * 32.0).item())
        # Fixed timing count, no adaptive stopping based on measured results.
        for _ in range(min(5, inference_reps)):
            _ = model(x_test)
        sync(device)
        t0 = time.perf_counter()
        for _ in range(inference_reps):
            _ = model(x_test)
        sync(device)
        inference_s = time.perf_counter() - t0

    result = {
        "device": device_name,
        "seed": seed,
        "n_train": n_train,
        "n_test": int(x_test.shape[0]),
        "dataset_sha256": dataset_hash,
        "initial_weights_sha256": weights_hash,
        "steps": steps,
        "learning_rate": lr,
        "setup_s": setup_s,
        "host_to_device_transfer_s": transfer_s,
        "warmup_s_excluded": warmup_s,
        "train_s": train_s,
        "step_ms": train_s * 1000.0 / steps,
        "inference_batch_ms": inference_s * 1000.0 / inference_reps,
        "end_to_end_partial_s": setup_s + transfer_s + train_s + inference_s,
        "test_rmse_kusd": rmse_kusd,
        "test_mae_kusd": mae_kusd,
        "process_rss_before_bytes": start_rss,
        "process_rss_after_bytes": rss_bytes(),
        # Torch caching allocator tracks tensor allocations, not all driver/context use.
        "gpu_peak_allocated_bytes": (int(torch.cuda.max_memory_allocated(device))
                                     if device.type == "cuda" else None),
        "gpu_peak_reserved_bytes": (int(torch.cuda.max_memory_reserved(device))
                                    if device.type == "cuda" else None),
    }
    return result


def summarize(runs: list[dict]):
    groups: dict[str, list[dict]] = {}
    for run in runs:
        groups.setdefault(f"{run['device']}|n={run['n_train']}", []).append(run)
    return {
        group: {
            key: {"median": statistics.median(row[key] for row in rows),
                  "min": min(row[key] for row in rows), "max": max(row[key] for row in rows)}
            for key in ("train_s", "step_ms", "test_rmse_kusd", "test_mae_kusd",
                        "host_to_device_transfer_s", "inference_batch_ms")
        }
        for group, rows in groups.items()
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--devices", nargs="+", choices=["cpu", "cuda"], default=None)
    parser.add_argument("--samples", nargs="+", type=int, default=[1600, 32768])
    parser.add_argument("--test-size", type=int, default=512)
    parser.add_argument("--repeats", type=int, default=5)
    parser.add_argument("--steps", type=int, default=150)
    parser.add_argument("--seed", type=int, default=20261202)
    parser.add_argument("--threads", type=int, default=2)
    parser.add_argument("--lr", type=float, default=0.01)
    parser.add_argument("--inference-reps", type=int, default=50)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if any(v <= 0 for v in [*args.samples, args.test_size, args.repeats, args.steps,
                             args.threads, args.inference_reps]) or args.lr <= 0:
        parser.error("All sizes, steps, threads and learning rate must be positive")
    if args.devices is None:
        args.devices = ["cpu"] + (["cuda"] if torch.cuda.is_available() else [])
    if "cuda" in args.devices and not torch.cuda.is_available():
        parser.error("CUDA requested but unavailable: no comparative GPU results possible")
    args.devices = list(dict.fromkeys(args.devices))
    torch.set_num_threads(args.threads)
    torch.backends.cudnn.benchmark = False
    if hasattr(torch.backends, "cuda"):
        torch.backends.cuda.matmul.allow_tf32 = False
    torch.use_deterministic_algorithms(True)
    metadata = {
        "protocol_id": PROTOCOL_ID,
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "status": "CPU/GPU comparison complete" if len(args.devices) == 2 else "partial: one device only",
        "command": " ".join(sys.argv),
        "python": sys.version.split()[0], "torch": torch.__version__,
        "numpy": np.__version__, "psutil": psutil.__version__ if psutil else None,
        "platform": platform.platform(), "processor": cpu_model_name(),
        "system_ram_bytes": int(psutil.virtual_memory().total) if psutil else None,
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "cpu_count_logical": os.cpu_count(), "torch_threads": torch.get_num_threads(),
        "cuda_available": torch.cuda.is_available(), "cuda_runtime": torch.version.cuda,
        "cuda_device": (torch.cuda.get_device_name(0) if torch.cuda.is_available() else None),
        "devices_ran": args.devices, "architecture": ARCHITECTURE,
        "dtype": "torch.float32", "optimizer": "Adam", "batch_policy": "full_batch",
        "deterministic_algorithms": True, "tf32_enabled": False,
        "dataset_kind": "synthetic property regression (not original Nov 15 bytes)",
        "metrics_limitations": {
            "rss": "snapshots of whole-process RSS, NOT peak or model-only allocations",
            "gpu_allocated": "PyTorch tensor allocations, not total VRAM incl. driver/context",
            "energy": "not measured",
            "transfer": "once-per-run host to device, training tensors resident on device",
            "end_to_end": "partial sum; excludes data generation, warmup/reset, device runtime startup",
            "cpu_gpu_numeric": "same initial weights/data, not guaranteed bitwise-equal outcomes",
        },
        "settings": {"samples": args.samples, "test_size": args.test_size,
                     "repeats": args.repeats, "steps": args.steps,
                     "seed": args.seed, "threads": args.threads, "lr": args.lr,
                     "inference_reps": args.inference_reps},
    }
    runs = []
    for n in args.samples:
        train, test, digest = make_data(n, args.test_size, args.seed + n)
        for repeat in range(args.repeats):
            seed = args.seed + repeat
            weights, weights_hash = initial_state(seed)
            # Order alternates to reduce a systematic device-order advantage.
            devices = args.devices if repeat % 2 == 0 else list(reversed(args.devices))
            for dev in devices:
                run = run_one(dev, train, test, weights,
                              seed=seed, dataset_hash=digest,
                              weights_hash=weights_hash, n_train=n,
                              steps=args.steps, lr=args.lr,
                              inference_reps=args.inference_reps)
                runs.append(run)
                print(f"{dev} n={n} repeat={repeat+1}/{args.repeats} "
                      f"train={run['train_s']:.4f}s rmse={run['test_rmse_kusd']:.3f} kUSD",
                      flush=True)
    output = {"metadata": metadata, "runs": runs, "summary": summarize(runs)}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(output, indent=2, sort_keys=True, default=str) + "\n",
                           encoding="utf-8")
    print("Saved:", args.output, flush=True)


if __name__ == "__main__":
    main()
