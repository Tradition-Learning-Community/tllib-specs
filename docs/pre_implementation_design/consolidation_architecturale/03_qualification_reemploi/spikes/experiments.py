# Independent qualification fixtures, not normative TL algorithms.
import json, time, statistics, gc, platform, resource
import numpy as np
import scipy, scipy.sparse as sp
from scipy.sparse.linalg import eigsh
from scipy.optimize import linprog
import torch

def median_ms(fn,reps=7):
    fn()
    times=[]
    for _ in range(reps):
        t=time.perf_counter();fn();times.append((time.perf_counter()-t)*1000)
    return statistics.median(times)

out={'versions':{'python':platform.python_version(),'numpy':np.__version__,'scipy':scipy.__version__,'torch':torch.__version__},'sparse':[],'memory':[]}
# Same symmetric path Laplacian, dense and CSR.
for n in (256,1024,4096):
    diag=np.full(n,2.);diag[[0,-1]]=1.
    L=sp.diags([-np.ones(n-1),diag,-np.ones(n-1)],[-1,0,1],format='csr')
    D=L.toarray();x=np.sin(np.arange(n)*.03)
    error=float(np.max(np.abs(D@x-L@x)));assert error<1e-12
    out['sparse'].append(dict(n=n,dense_bytes=D.nbytes,csr_bytes=L.data.nbytes+L.indices.nbytes+L.indptr.nbytes,dense_ms=median_ms(lambda:D@x),csr_ms=median_ms(lambda:L@x),max_abs_diff=error))
    del D,L,x
n=256;diag=np.full(n,2.);diag[[0,-1]]=1.
L=sp.diags([-np.ones(n-1),diag,-np.ones(n-1)],[-1,0,1],format='csr')
w,v=eigsh(L,k=2,which='SM',tol=1e-10,v0=np.linspace(1,2,n));idx=np.argsort(w);w=w[idx];v=v[:,idx]
truth=2-2*np.cos(np.pi/n);res=float(np.linalg.norm(L@v-v*w));assert abs(w[1]-truth)<1e-9 and res<1e-8
out['spectrum']=dict(n=n,eigenvalues=w.tolist(),lambda2_exact=float(truth),residual=res)
# Stationary exponential history, piecewise constant signal, exact per step.
for n in (1000,5000):
    beta,h=.4,.01;a=np.exp(-beta*h);b=-np.expm1(-beta*h)/beta
    x=np.sin(np.arange(n)*.03);weights=a**np.arange(n)
    def full():return np.array([b*np.dot(weights[:k+1],x[k::-1]) for k in range(n)])
    def recurrence():
        state=0.;y=np.empty(n)
        for k,z in enumerate(x):state=a*state+b*z;y[k]=state
        return y
    error=float(np.max(np.abs(full()-recurrence())));assert error<1e-12
    out['memory'].append(dict(n=n,full_ms=median_ms(full,5),recurrence_ms=median_ms(recurrence,5),max_abs_diff=error,input_history_bytes=x.nbytes,online_accumulator_bytes=8))
# Defined LP, not a TL objective: min x+2y, x+y>=1, 0<=x,y<=1.
r=linprog([1.,2.],A_ub=[[-1.,-1.]],b_ub=[-1.],bounds=[(0,1),(0,1)],method='highs')
assert r.success and np.allclose(r.x,[1,0]) and abs(r.fun-1)<1e-9
bad=linprog([1.,2.],A_ub=[[-1.,-1.]],b_ub=[-3.],bounds=[(0,1),(0,1)],method='highs');assert bad.status==2
out['optimization']=dict(solution=r.x.tolist(),objective=r.fun,infeasible_status=bad.status)
# Host CPU interchange and explicit independent clone.
x=np.arange(1024*1024,dtype=np.float64).reshape(1024,1024)
def borrowed():return torch.from_dlpack(x)
def copied():return torch.from_numpy(x.copy())
t=borrowed();c=t.clone();same=t.data_ptr()==x.__array_interface__['data'][0];independent=c.data_ptr()!=t.data_ptr();assert same and independent
out['interop']=dict(bytes=x.nbytes,shared_address=same,clone_independent=independent,borrow_ms=median_ms(borrowed),copy_ms=median_ms(copied))
del x;gc.collect();assert t[0,1].item()==1.0;out['interop']['consumer_survives_producer_reference_release']=True
# Process-wide peak RSS, not isolated per case or allocator measurement.
out['process_peak_rss_kib']=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
print(json.dumps(out,indent=2))
