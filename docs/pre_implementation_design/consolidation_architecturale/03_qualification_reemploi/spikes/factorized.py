# Concrete finite representation fixtures, not an equivalence for arbitrary TL geometry.
import numpy as np, time, statistics, json

def med(f):
    f();t=[]
    for _ in range(7):
        s=time.perf_counter();f();t.append((time.perf_counter()-s)*1000)
    return statistics.median(t)

out=[]
for n in (8,16,32):
    rng=np.random.default_rng(42);A=rng.normal(size=(n,n));B=rng.normal(size=(n,n));X=rng.normal(size=(n,n));K=np.kron(A,B)
    dense=lambda:K@X.ravel()
    factor=lambda:(A@X@B.T).ravel()
    err=float(np.max(np.abs(dense()-factor())));assert np.allclose(dense(),factor(),rtol=1e-11,atol=1e-11)
    out.append(dict(n=n,full_bytes=K.nbytes,factor_bytes=A.nbytes+B.nbytes,dense_action_ms=med(dense),factor_action_ms=med(factor),materialize_ms=med(lambda:np.kron(A,B)),max_abs_diff=err))
# Pullback of two finite maps to a common base: compatible pairs only.
f=[0,1,1];g=[1,2,0];pairs=[(i,j) for i,a in enumerate(f) for j,b in enumerate(g) if a==b]
assert pairs==[(0,2),(1,0),(2,0)]
print(json.dumps({'kronecker':out,'finite_pullback_pairs':pairs},indent=2))
