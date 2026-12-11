"""Exact multi-resolution cyclic-forest fields on actual wholeword covers.
LP outputs are discovery data only, not a global asymptotic claim.
"""
import importlib.util,json,math,functools,sys
import numpy as np
from scipy.optimize import linprog

def load(n,p):
 s=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
L=load('L','scratch-route-inverse-pressure-checkpoint-hook-lp.py');F=load('F','scratch-route-inverse-pressure-forest-hook.py')
@functools.lru_cache(None)
def forest(d,R,a):
 aa=[0]*R
 for r,h in enumerate(a):
  for j in range(h):aa[(r+d*j)%R]+=1
 return F.from_counts(d,R,aa)
def eta_level(a,r,j):
 q=len(a);s=1<<j;d=q//s;R=q+1;c=r%s;local=(r-c)//s;b=tuple(a[c+s*t]for t in range(d));v=min(b);b=tuple(x-v for x in b);p=local+d*b[local]
 ff=forest(d,R,b);rat=F.edge_ratio(ff,p%R)['ratio'];assert rat>=F.Fraction(1,d+1)
 return math.log(rat.numerator)-math.log(rat.denominator)
def field(a,r,B):
 q=len(a);J=q.bit_length()-1;aa=list(a);p=r+q*aa[r];fee=0;ends={b for d,beg,b,K in B['phases']};rows=[[eta_level(aa,r,j)for j in range(J)]];cp=[0]
 assert abs(rows[0][0]-L.eta(aa,r))<1e-9
 for t,g in enumerate(B['word'],1):
  e=[aa[s]-aa[(s-g)%q]+(s-g)//q for s in range(q)];u=[max(x,0)for x in e];r=p%q;ll=e[r]>=0;rr=e[(r+g)%q]>0;assert not(ll and rr)
  if ll:fee+=1;p-=g
  elif rr:p+=g
  aa=[aa[s]-u[s]+u[(s+g)%q]for s in range(q)]
  if t in ends:rows.append([eta_level(aa,p%q,j)for j in range(J)]);cp.append(t)
 return fee,rows,cp

def run(q):
 B=L.P.W.build(q,q+1);states=L.states(q,q<=8,trials=350);X=[];Y=[];witness=[]
 for a in states:
  for r in range(q):
   b=list(a);b[r]+=1
   if not all(b[(s+q+1)%q]<=b[s]+(s+q+1)//q for s in range(q)):continue
   f,rows,cp=field(a,r,B);X.append(rows);Y.append(f);witness.append((a,r))
 X=np.asarray(X);Y=np.asarray(Y);results=[]
 for mode,XX in [('initial_all_levels',X[:,0,:]),('initial_plus_final',np.concatenate([X[:,0,:],X[:,-1,:]],axis=1)),('all_phases_all_levels',X.reshape(len(X),-1))]:
  sol=linprog(np.r_[1.,np.zeros(XX.shape[1])],A_ub=np.c_[-np.ones(len(Y)),-XX],b_ub=-Y,bounds=[(0,None)]+[(None,None)]*XX.shape[1],method='highs');assert sol.success
  residual=Y-XX@sol.x[1:];i=int(np.argmax(residual));results.append(dict(mode=mode,price=float(sol.x[0]),normalized_price=float(sol.x[0])/math.log(q+1),coefficients=sol.x[1:].tolist(),witness_counts=witness[i][0],witness_r=witness[i][1],witness_fee=int(Y[i]),witness_forest_fields=X[i].tolist()))
 out=dict(q=q,word=B['word'],exact_state_set=q<=8,states=len(states),edges=len(Y),phase_checkpoints=cp,levels=list(range(q.bit_length()-1)),results=results);print(out,flush=True);return out
if __name__=='__main__':
 rows=[run(q)for q in map(int,sys.argv[1:]or['4','8','16','32'])]
 open('scratch-route-inverse-pressure-multiresolution-forest.json','w').write(json.dumps(rows,indent=2))
