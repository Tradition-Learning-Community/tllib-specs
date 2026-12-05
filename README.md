<div align="center">

<img src="docs/assets/tllib-specs-banner.svg" alt="tllib-specs — scientific sources, normative handoff and integrated realization guide leading to tllib" width="100%" />

# tllib-specs

**Scientific, mathematical, algorithmic and engineering specifications for `tllib`, from theory to integrated product realization.**

[Scientific sources](maths/) · [Preparatory studies](docs/pre_implementation_design/) · [Feature handoff](handoff/) · [V1 implementation guide](implementation/) · [Global catalog](handoff/catalog.json) · [Contributor guide](CONTRIBUTING.md) · [Repository guide](docs/REPOSITORY-GUIDE.md) · [Validation](#validation) · [Security](SECURITY.md)

</div>

## Start here

`tllib-specs` prepares the scientific and engineering foundations for building the Tradition Learning library. Its final operational reference is [`implementation/`](implementation/), supported by the normative contracts in [`handoff/`](handoff/). The two deliverables are complementary: one organizes realization; the other defines observable feature obligations.

| What you want to do | Where to start |
|---|---|
| Understand Tradition Learning | [Scientific sources](maths/), [integrative texts](maths/integration/) and [preparatory studies](docs/pre_implementation_design/) |
| Build or contribute to tllib | [Implementation guide](implementation/) → [development programme](implementation/delivery/PROGRAM.md) → applicable [handoff bundle](handoff/) |
| Verify a scientific or engineering obligation | [Mathematical contracts](registry/math-contracts/), [algorithms](registry/algorithms/), [handoff catalog](handoff/catalog.json) and [conformance guide](implementation/verification/CONFORMANCE.md) |
| Use or develop the software itself | [tllib repository](https://github.com/Tradition-Learning-Community/tllib) |

**The specification is prepared; the product is being built.** V1 is the complete target, reached through successive v0.x deliveries. A completed specification is not a completed runtime.

## Project identity

**Tradition Learning** is a theory and research programme for learning approaches that do not depend on big-data training regimes.

**Tradition Learning Community (TLC)** is the community of scientists, mathematicians, algorithm designers, engineers, programmers, reviewers, and other contributors who study, formalize, promote, and implement that theory. TLC is an organization of people; it is not the name of the theory and it is not one of the theory's mathematical objects.

**`tllib`** is the principal software product prepared from these specifications: a scientific library intended for use in artificial intelligence as a complement to machine learning, deep learning, reinforcement learning, and related methods. Its intended role is comparable to that of a reusable AI library such as TensorFlow or PyTorch, while exposing concepts and capabilities specific to Tradition Learning.

**`tllib-specs`** is the upstream specification repository where scientists, mathematicians, algorithm designers, and specification engineers prepare `tllib` for runtime implementation. It transforms the theory into traceable, testable, language-neutral Feature Handoff Packages and provides an adopted V1 realization guide for their integration into the downstream product.

Tradition Learning studies learning through the relations between Master, Disciple and Community and eight fundamental objects: Message, Principles, Values, Virtues, Capacities, Competencies, Practice and Lived Experience. Its scope includes transmission, transformation, evaluation, regulation, memory, cohorts, generations and the development of a living Tradition. It can mobilize existing AI methods without being restricted to a particular model architecture or learning paradigm. See the [scientific sources](maths/) and their [integrative texts](maths/integration/) for the authoritative exposition.

> The **Community** domain under `maths/02-community/community.md` is Domain 02 of the 36 Tradition Learning domains. It must not be confused with the Tradition Learning Community organization.

## Specification and product version status

Three version identifiers must not be conflated:

| Identifier | Meaning |
|---|---|
| `tllib` 0.1.0 | Current product package version: foundations, not the completed scientific library. |
| Feature Handoff Package v1.0 | Version of the language-neutral package model and contract format, independent of the product version. |
| tllib V1 realization guide | Adopted design and development programme for the complete product target described in the downstream [Definition of Done](https://github.com/Tradition-Learning-Community/tllib/blob/main/docs/v1/DEFINITION-OF-DONE.md); not a released product version. |

The current product baseline is v0.1.0 (foundations). Subsequent v0.x releases progressively deliver and verify capabilities toward the complete V1 target. Integration stages I1–I4 below describe technical delivery objectives, not a predetermined mapping to version numbers. The handoff format and individual feature package versions are independent of the product release sequence.

`tllib-specs` contains the complete specification model, validation, traceability, and language-neutral handoff packages for the 36-domain Tradition Learning corpus. It does not contain the downstream runtime library.

| Published artifact | Finalized population |
|---|---:|
| Domain catalogs | **36** |
| Feature Handoff Packages | **694** |
| Shared structural contracts | **8** |
| Standalone exports validated by CI | **694** |
| Development lots mapped in the realization guide | **178** |
| Design verification cases | **236** |
| Runtime implementations in this repository | **0** |

Feature Handoff Package v1.0 is structurally finalized. The [V1 realization guide](implementation/) was adopted on 5 December 2026, closing the documentary preparation for product realization. This is not a declaration of complete scientific resolution, runtime conformity, or a released tllib V1. The [recorded scientific and contractual reservations](implementation/verification/CONFORMANCE.md) remain applicable. The published model is independent of C++, Rust, Ruby, Python, or any other implementation language. Production runtime code, bindings, solvers, kernels, binary packages, and release archives belong in downstream implementation repositories.

## How the repositories relate

<p align="center"><img src="docs/assets/repository-flow.svg" alt="Repository flow: scientific sources and intermediate pipeline lead to normative handoff; handoff and preparatory studies inform implementation; both handoff and implementation guide the downstream tllib product" width="100%" /></p>

```text
Tradition Learning theory
        ↓
Tradition Learning Community
  research · formalization · review · implementation
        ↓
tllib-specs
  scientific and engineering specification
        ↓
Normative handoff + preparatory studies
        ↓
implementation/ (integrated realization guide)
        ↓
tllib
  downstream runtime library for AI systems
  progressive v0.x deliveries → complete V1
```

The repository boundary is intentional:

- this repository defines what `tllib` must mean and how conformity is tested;
- the V1 realization guide establishes shared realization choices and contribution boundaries for tllib; final language-specific APIs, memory ownership, build, packaging and optimization decisions are qualified in the downstream product, without changing normative feature semantics;
- unresolved scientific semantics remain unresolved until reviewed by the proper scientific authority.

## Choose your path

### Scientist or domain expert

Start with the authoritative text under [`maths/`](maths/), then identify the affected feature IDs and scientific review records. The [pre-implementation studies](docs/pre_implementation_design/) offer additional context, hypotheses, experiments and design rationale, without normative authority. Clarify meaning, evidence, unresolved questions, and scientific authority without introducing software defaults.

### Mathematician

Start with [`registry/math-contracts/`](registry/math-contracts/) and the referenced scientific source. Work on definitions, assumptions, domains, invariants, proof obligations, and formal consistency. Missing mathematical semantics remain explicit.

### Algorithm designer

Start with [`registry/algorithms/`](registry/algorithms/), the finalized IR, and the corresponding oracle. Distinguish observable behavior, required partial order, and internal strategy. An upstream step list is not automatically a mandatory total runtime sequence.

### Specification engineer

Work across `registry/`, `handoff/`, schemas, catalogs, reports, and validators. Preserve identity, provenance, unresolved semantics, deterministic outputs, and language neutrality. Shared representation does not establish scientific equivalence.

### Runtime implementer

Start from the [V1 implementation guide](implementation/) and its [development programme](implementation/delivery/PROGRAM.md) for shared realization choices, work allocation and contribution boundaries, then use a resolved standalone bundle exported from [`handoff/`](handoff/) as the normative contract. Ordinary implementation should not require interpretation of the mathematical sources or intermediate pipeline. Report handoff ambiguities with the feature ID and bundle fingerprint.

### Reviewer or auditor

Review scientific integrity, structural correctness, implementation neutrality, and verifiability as separate dimensions. Use the committed reports and deterministic fingerprints as evidence.

Detailed role boundaries and workflows are in [`CONTRIBUTING.md`](CONTRIBUTING.md) and the [`Repository operating guide`](docs/REPOSITORY-GUIDE.md).

## Repository architecture

```text
maths/                         authoritative Tradition Learning source texts
ir/                            candidate IRs, coverage and validation records
registry/                      compiler-like intermediate specification pipeline
  math-contracts/              mathematical contracts
  ir/                          source intermediate representations
  test-plans/                  source test plans
  optimized-ir/                finalized engineering-facing IR
  algorithms/                  authoritative algorithm specifications
  oracles/                     acceptance oracles
  domain-finalization/         domain decisions and inventories
  global-finalization/         integrated upstream model
handoff/                       final language-neutral programmer interface
  schemas/                     JSON Schemas
  shared/                      eight shared structural contracts
  domains/                     36 complete catalogs
  features/                    694 autonomous feature packages
  catalog.json                 deterministic global catalog
implementation/                adopted V1 realization guide (not a normative handoff)
docs/                          contributor operations and decision records
  pre_implementation_design/   preparatory studies, experiments and design rationale
  assets/                      documentation illustrations and assets
framework/                     scientific-review automation policy
execution-manifests/           domain completion execution manifests
reviews/                       review records
reports/                       domain and global audit evidence
  handoff/                     handoff audit evidence
tools/                         specification pipeline and validation tooling
  handoff/                     official handoff validation, catalog and export tools
scripts/                       domain preparation and validation scripts
```

The repository functions as a controlled transformation system:

```text
Tradition Learning scientific authority
    → mathematical contracts
    → source IR
    → finalized engineering IR
    → algorithm specifications
    → acceptance oracles
    → Feature Handoff Packages
    → standalone implementation bundles
    → integrated realization in implementation/ (with preparatory studies)
    → downstream tllib implementation
```

`registry/` is the auditable intermediate pipeline. The root `ir/` retains candidate representations and related evidence; it is not the finalized engineering IR in `registry/optimized-ir/`. `handoff/` is the published normative programmer-facing result. Neither candidate IRs nor preparatory studies override a published feature contract.

## From scientific understanding to product realization

| Resource | Purpose | How to use it |
|---|---|---|
| [`maths/`](maths/) | Scientific authority | Establish definitions, relations and mathematical meaning. |
| [`docs/pre_implementation_design/`](docs/pre_implementation_design/) | Preparatory studies | Understand computational interpretations, alternatives, hypotheses, experiments without TL and design rationale. These studies do not create obligations. |
| [`registry/`](registry/) and [`ir/`](ir/) | Traceable specification preparation | Audit the transformation from science to contracts, including candidate and finalized representations. |
| [`handoff/`](handoff/) | Normative feature contracts | Determine exact observable obligations and mandatory acceptance tests. |
| [`implementation/`](implementation/) | Adopted V1 realization guide | Understand how the features fit together in one coherent library, qualify contributions and coordinate parallel development. |
| [`tllib`](https://github.com/Tradition-Learning-Community/tllib) | Downstream product | Implement, integrate, test, optimize, document and release the library. |

The realization guide complements the handoff; it does not replace it. Its main entry points are:

| Area | Documents |
|---|---|
| Foundations | [Model](implementation/foundations/MODEL.md), [representations](implementation/foundations/REPRESENTATIONS.md), [numerics](implementation/foundations/NUMERICS.md), [resources](implementation/foundations/RESOURCES.md) |
| Common mechanisms | [Activities](implementation/mechanisms/ACTIVITIES.md), [examination](implementation/mechanisms/EXAMINATION.md), [history](implementation/mechanisms/HISTORY.md), [search](implementation/mechanisms/SEARCH.md) |
| TL system | [Constitution](implementation/system/CONSTITUTION.md), [transmission](implementation/system/TRANSMISSION.md), [collectives](implementation/system/COLLECTIVES.md), [Tradition](implementation/system/TRADITION.md), [operations](implementation/system/OPERATIONS.md) |
| Engineering | [Engine](implementation/architecture/ENGINE.md), [interfaces and contracts](implementation/interfaces/CONTRACTS.md), [API](implementation/interfaces/API.md) |
| Verification | [Conformance](implementation/verification/CONFORMANCE.md), [experimentation](implementation/verification/EXPERIMENTATION.md), [design cases](implementation/verification/EPREUVES.md) |
| Development and delivery | [Programme](implementation/delivery/PROGRAM.md), [build](implementation/delivery/BUILD.md), [usage](implementation/delivery/USAGE.md) |

For the complete V1 target, the guide adopts a single native C++20 scientific engine with C++ and Python APIs. It organizes 694 obligations into 178 development lots and provides 236 design cases. Maintainers and scientific-conformance reviewers qualify contributions against the pinned contracts and the actual product before work is assigned. Agreed interfaces permit independent preparation and parallel development; integration and conformity require real implementations and evidence. Proposed signatures are not automatically available APIs. The [organization guide](implementation/ORGANISATION.md) explains the mapping and reading landmarks.

<p align="center"><img src="docs/assets/realization-roadmap.svg" alt="Four integration stages I1 through I4, with parallel contributions and progressive v0.x deliveries toward the full V1 target" width="100%" /></p>

The [development programme](implementation/delivery/PROGRAM.md#3-organisation-des-livraisons) describes the four integration stages and their evidence requirements. Work can proceed in parallel against agreed interfaces; an integration or release is qualified only when its applicable criteria are met.

The preparatory studies remain accessible for deeper understanding and scientific or architectural review. They are not a second implementation programme and do not need to be reread for every contribution. The adopted realization guide is the operational starting point.

## Where downstream programmers start

Begin with [`implementation/`](implementation/) to understand the work, locate its owning components and qualify the contribution. Use the exact feature bundle from the snapshot adopted by `tllib` to implement and verify the applicable observable obligations.

A resolved standalone bundle contains exactly:

```text
feature/
shared/
bundle-lock.json
```

The feature package states observable behavior, valid inputs, required outputs, invariants, errors, forbidden behavior, acceptance tests, traceability, and implementation freedoms. `shared/` contains the exact versioned structural dependencies needed by the feature. `bundle-lock.json` fixes versions, paths, and SHA-256 fingerprints without volatile timestamps.

Create or inspect one bundle:

```bash
python tools/handoff/export_bundle.py TLC-FC-00-MASTER-005 --check
python tools/handoff/export_bundle.py TLC-FC-00-MASTER-005 ./bundle
```

Exports do not copy scientific source texts, registry artifacts, intermediate IRs, or generated archives.

## Feature package contract

Every feature directory contains:

- `README.md` — human implementer guide;
- `manifest.json` — identity, version, statuses, files, and shared dependencies;
- `contract.json` — normative observable engineering contract;
- `acceptance.json` — mandatory conformance tests;
- `traceability.json` — audit links to upstream authority;
- optional `examples.json` only when a source-backed fixture is justified.

The authority order is documented in [`handoff/README.md`](handoff/README.md). README prose and examples cannot create obligations absent from the normative structured contracts.

## Language and low-level freedom

Unless a feature contract makes a property observable, an implementation remains free to choose:

- programming language and naming at the language-neutral handoff level (the adopted product architecture uses C++20 and Python);
- storage, allocation, ownership, aliasing, and layout;
- copying, movement, retention, and lifetime strategy;
- serialization representation;
- concurrency, scheduling, and error transport;
- internal architecture and algorithm decomposition.

The handoff can express low-level obligations when required, but it does not select a language-specific mechanism without observable justification. A mathematical abstraction need not be reproduced literally in code: a suitable graph, matrix, tensor or other representation, a numerical approximation or an estimator, and existing libraries may be used where the operation's meaning, assumptions and acceptance criteria are preserved. A numerical approximation is not an exact result or a scientific proof unless the relevant conditions justify that claim.

## Scientific boundary

Structural finalization does not authorize scientific invention. A contributor or downstream implementation must not invent missing:

- missing scientific equations, prescribed solver semantics, convergence claims, scientific domains or scientific types;
- proof completion or truth values;
- thresholds, scores, rankings, metrics, or categories;
- state transitions, evaluators, providers, or causal meaning;
- relation endpoints, direction, arity, composition, or membership;
- defaults for unresolved parameters or decisions.

Opaque values remain opaque. Unresolved items remain explicit. Provider-required features remain structurally implementable without fabricating provider behavior. The global scientific-review registry preserves 147 recorded review questions, while domain-level unresolved and provider boundaries remain authoritative in their respective registries.

## Global catalog

[`handoff/catalog.json`](handoff/catalog.json) is a deterministic projection of the 36 domain catalogs, 694 feature manifests, and eight shared packages. It records:

- model and tool versions;
- authoritative domain order and populations;
- feature IDs, paths, package versions, and multidimensional statuses;
- optional example presence;
- exact shared dependencies;
- deterministic package and descriptor SHA-256 fingerprints;
- explicit deprecation and substitution fields.

The catalog contains no timestamp or other volatile normative field. CI reconstructs it and rejects any mismatch.

## Validation

The sole official handoff validation CLI is:

```bash
python tools/handoff/validate_handoff.py
```

Complete handoff validation:

```bash
python tools/handoff/generate_catalog.py --check
python tools/handoff/validate_handoff.py --self-test
python tools/handoff/export_bundle.py --all --check --verify-determinism
```

The validator checks exact populations and order, schemas, required files, feature ownership, shared dependencies, cross-file identities, traceability, errors, strategies, test uniqueness, global catalog equality, and absence of normative implementation-language code.

The permanent workflow also generates each of the 694 standalone bundles twice and compares their locks and fingerprints for determinism.

## Change workflow

Use the repository issue forms and pull request template rather than unstructured changes.

1. Choose the correct scientific, specification, handoff, validation, or documentation path.
2. Identify affected domains, feature IDs, and authority.
3. Preserve unresolved science explicitly.
4. Update all affected layers or state why they are unaffected.
5. Run the relevant validation.
6. Open a focused pull request with compatibility and reviewer guidance.
7. Merge only after required checks and reviews succeed.

Cross-domain or difficult-to-reverse decisions should use a record based on [`docs/decisions/0000-template.md`](docs/decisions/0000-template.md).

## Contradictions and unresolved items

When two authoritative artifacts appear contradictory:

1. stop the affected finalization or implementation path;
2. identify the exact feature ID, operation, files, and conflicting obligations;
3. preserve current scientific and execution statuses;
4. report a minimal reproducer or conflicting acceptance case;
5. request scientific or specification adjudication;
6. do not choose the most convenient meaning.

An unresolved item is a preserved boundary, not an invitation to create an implementation default. A local reservation restricts the affected operation, not independent implementation work or an entire domain. Corrected contracts are adopted through the snapshot and compatibility procedure. See [the Expansion and Community clarification](implementation/verification/CONFORMANCE.md#raccord-ciblé-expansion-et-communauté--révision-du-handoff).

## Domains

The repository defines 36 domains of the **Tradition Learning theory**. The domain named **Community** is a theoretical domain and is distinct from the Tradition Learning Community organization.

| # | Domain | Features |
|---:|---|---:|
| 00 | Master | 16 |
| 01 | Disciple | 10 |
| 02 | Community | 8 |
| 03 | Huit Dimensions | 11 |
| 04 | Invariants | 10 |
| 05 | Dynamics | 7 |
| 06 | Theorems | 9 |
| 07 | Message | 6 |
| 08 | Principle | 10 |
| 09 | Values | 14 |
| 10 | Virtues | 10 |
| 11 | Capacities | 15 |
| 12 | Competencies | 13 |
| 13 | Practice | 10 |
| 14 | Lived Experience | 12 |
| 15 | Relations | 5 |
| 16 | Cohort | 17 |
| 17 | Cascade Transmission | 64 |
| 18 | Evaluation | 20 |
| 19 | Regulation | 20 |
| 20 | Robustness | 35 |
| 21 | Fairness | 18 |
| 22 | Temporality | 9 |
| 23 | Memory | 10 |
| 24 | Context | 12 |
| 25 | Culture | 8 |
| 26 | Identity | 13 |
| 27 | Reflexivity | 9 |
| 28 | Finality and Evolutionary Teleology | 22 |
| 29 | Generational Propagation | 28 |
| 30 | Expansion | 29 |
| 31 | Institutionalization | 37 |
| 32 | Drift and Correction | 18 |
| 33 | Low Data Architecture | 32 |
| 34 | Transmission Lifecycle | 109 |
| 35 | Fidelity to Invariant Core | 18 |
|  | **Total** | **694** |

The scientific source index is maintained in [`maths/README.md`](maths/README.md); the machine-readable production population is authoritative in [`handoff/catalog.json`](handoff/catalog.json).

## Governance and support

- [`CONTRIBUTING.md`](CONTRIBUTING.md) — role-based contribution and review standard;
- [`docs/REPOSITORY-GUIDE.md`](docs/REPOSITORY-GUIDE.md) — operating model, decision ownership, change levels, and definitions of ready and done;
- [`SUPPORT.md`](SUPPORT.md) — correct pathway for scientific, specification, handoff, and tooling questions;
- [`SECURITY.md`](SECURITY.md) — sensitive integrity and validator disclosures;
- [`docs/decisions/`](docs/decisions/) — durable records for cross-domain or difficult-to-reverse choices.

## Audit evidence

Global evidence is maintained under [`reports/`](reports/), including handoff validation, domain finalization, global structural finalization, dependency analysis, reconciliation records, deterministic export evidence, and implementation-readiness reports.

## Repository boundary

Changes are acceptable only when they preserve scientific identity, traceability, unresolved semantics, the declared catalog population, deterministic validation, and language neutrality. The V1 preparation baseline is adopted; this repository is maintained through justified scientific or contractual corrections and future revisions. Runtime implementation, integration, product testing and release delivery belong in the separate downstream repository [`tllib`](https://github.com/Tradition-Learning-Community/tllib).
