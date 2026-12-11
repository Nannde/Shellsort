import importlib.util
from scipy.optimize import linprog
spec=importlib.util.spec_from_file_location('v','verify_root_residue_congestion_potential.py');v=importlib.util.module_from_spec(spec);spec.loader.exec_module(v)
from scipy.sparse import lil_matrix
for k in range(2,9):
 s,e=v.graph(k,k+1,(1,))
 for q in range(2,k+1):
  A=lil_matrix((len(e),len(s)+1)); b=[]
  for z,(i,j,r,inv) in enumerate(e):
   w=v.fee(s[i],r,(q,)); after=v.fee(s[i],r,(q,1))-w
   loss=q*w+after-inv
   A[z,0]=-1; A[z,1+i]+=1;A[z,1+j]-=1;b.append(-loss)
  out=linprog([1]+[0]*len(s),A_ub=A.tocsr(),b_ub=b,bounds=[(None,None)]*(len(s)+1),method='highs')
  print(k,q,len(s),round(out.fun,8),flush=True)
