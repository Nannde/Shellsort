"""Fresh wholeword multi-resolution forest LP on the new two-bank prefix.
All numeric LP coefficients remain finite discovery only.
"""
import importlib.util,json,math,sys
import numpy as np
from scipy.optimize import linprog

def load(n,p):
 s=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
M=load('M','scratch-route-inverse-pressure-multiresolution-forest.py');T=load('T','scratch-route-global-positive-two-bank.py')
def run(q):
 compiled=T.build(q,q+1);B=dict(word=compiled['word'],phases=tuple((p['d'],p['start'],end,0)for p in compiled['phases']for end in(p['middle'],p['end'])))
 states=M.L.states(q,q<=8,trials=350);X=[];Y=[];witness=[]
 for a in states:
  for r in range(q):
   b=list(a);b[r]+=1
   if not all(b[(s+q+1)%q]<=b[s]+(s+q+1)//q for s in range(q)):continue
   f,rows,cp=M.field(a,r,B);X.append(rows);Y.append(f);witness.append((a,r))
 X=np.asarray(X);Y=np.asarray(Y);results=[]
 for mode,XX in [('initial_all_levels',X[:,0,:]),('initial_plus_final',np.concatenate([X[:,0,:],X[:,-1,:]],axis=1)),('all_bank_checkpoints_all_levels',X.reshape(len(X),-1))]:
  sol=linprog(np.r_[1.,np.zeros(XX.shape[1])],A_ub=np.c_[-np.ones(len(Y)),-XX],b_ub=-Y,bounds=[(0,None)]+[(None,None)]*XX.shape[1],method='highs');assert sol.success
  residual=Y-XX@sol.x[1:];i=int(np.argmax(residual));results.append(dict(mode=mode,price=float(sol.x[0]),normalized_price=float(sol.x[0])/math.log(q+1),coefficients=sol.x[1:].tolist(),witness_counts=witness[i][0],witness_r=witness[i][1],witness_fee=int(Y[i]),witness_forest_fields=X[i].tolist()))
 out=dict(q=q,word=B['word'],conductor=compiled['conductor'],exact_state_set=q<=8,states=len(states),edges=len(Y),max_marker_fee=int(max(Y)),bank_checkpoints=cp,levels=list(range(q.bit_length()-1)),results=results);print(out,flush=True);return out
if __name__=='__main__':
 rows=[run(q)for q in map(int,sys.argv[1:]or['4','8','16','32'])]
 open('scratch-route-inverse-pressure-two-bank-forest.json','w').write(json.dumps(rows,indent=2))
