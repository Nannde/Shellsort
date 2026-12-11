"""Ordinary ALL-rank coherent span-bin charges and forest curvature fields.
No q-periodic source, independently reset cut, or global bound is used.
"""
import importlib.util,random,json,math
import numpy as np
from scipy.optimize import linprog

def load(n,p):
 s=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
C=load('C','scratch-route-inverse-pressure-credit-transport.py');R=C.R;M=load('M','scratch-route-inverse-pressure-multiresolution-forest.py')
def rankhook(x,q):
 a=[0]*q;H=[math.log(M.forest(q,q+1,tuple(a))['hook'])];pos=[0]*len(x)
 for i,k in enumerate(x):pos[k]=i
 for k in range(len(x)):
  a[pos[k]%q]+=1;H.append(math.log(M.forest(q,q+1,tuple(a))['hook']))
 assert abs(H[-1]-H[0])<1e-10
 eta=np.diff(H);assert abs(sum(eta))<1e-9
 return eta

def history(q,radix,N,seed):
 rng=random.Random(seed);x=C.linear_extension(q,N,rng);compiled=R.build(q,q+1,radix);features=[rankhook(x,q)];fees=np.zeros((N.bit_length(),N),dtype=np.int64);small=np.zeros_like(fees);phasefees=[]
 for p in compiled['phases']:
  before=int(fees.sum())
  for g in compiled['word'][p['start']:p['end']]:
   for j0 in range(g,N):
    j=j0
    while j>=g and x[j-g]>x[j]:
     i=j-g;A=x[i];B=x[j];delta=A-B;bin=delta.bit_length()-1;fees[bin,B]+=1
     overlap=max(0,min(j,A)-max(i,B))
     if overlap<g/4:small[bin,B]+=1
     x[i],x[j]=B,A;j=i
  phasefees.append(int(fees.sum())-before);features.append(rankhook(x,q))
 return fees,small,np.array(features),phasefees

def fit(q,radix,N,nsources):
 X=[];F=[];G=[];maxbin=N.bit_length();phases=None
 for seed in range(nsources):
  ff,gg,eta,pf=history(q,radix,N,1700+seed);X.append(eta);F.append(ff);G.append(gg);phases=pf
 results=[]
 for bin in range(min(6,maxbin)):
  delta=1<<bin;stencils=[];charges=[];raw=[]
  for eta,f,g in zip(X,F,G):
   # One coefficient vector for the WHOLE ordinary rank record, same q,N.
   # Fixed cyclic numeric shifts preserve exact sum0 at each checkpoint.
   stencils.append(np.concatenate([eta.T,(np.roll(eta,-delta,axis=1)-eta).T,(np.roll(eta,delta,axis=1)-eta).T],axis=1));charges.extend(g[bin]);raw.extend(f[bin])
  XX=np.concatenate(stencils);Y=np.array(charges);sol=linprog(np.r_[1.,np.zeros(XX.shape[1])],A_ub=np.c_[-np.ones(len(Y)),-XX],b_ub=-Y,bounds=[(0,None)]+[(None,None)]*XX.shape[1],method='highs');assert sol.success
  results.append(dict(bin=bin,span_min=delta,span_max=2*delta-1,raw_swaps=int(sum(raw)),small_overlap_swaps=int(sum(charges)),max_named_binfee=int(max(Y)),sampled_average_small=float(sum(charges))/len(Y),numeric_LP_price=float(sol.x[0]),coefficients=sol.x[1:].tolist()))
 out=dict(q=q,radix=radix,N=N,sources=nsources,checkpoint_count=X[0].shape[0],scope='finite ordinary inputs, discovery numerical LP only',results=results);print(out,flush=True);return out
if __name__=='__main__':
 rows=[fit(16,4,200,12),fit(16,4,300,12),fit(64,8,500,12)]
 open('scratch-route-inverse-pressure-rank-curvature.json','w').write(json.dumps(rows,indent=2))
