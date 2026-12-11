"""Exactify a finite LP witness separating a natural quadratic potential from the sharp one."""
import json
import numpy as np
from scipy.optimize import linprog
from fractions import Fraction
from scratch_root_consecutive_gap_density_probe import graph

def feature(a):
 S=sum(a)
 def raw(b):
  return [(b[0]-b[1])**2,(b[0]-b[2])**2,(b[1]-b[2])**2,b[0]-b[2],b[1]-b[2]]
 terminal=tuple(int(r<S%3) for r in range(3))
 return [x-y for x,y in zip(raw(a),raw(terminal))]
def main():
 states,edges=graph(3,4);A=[];B=[]
 for i,j,g in edges:
  fi=feature(states[i]);fj=feature(states[j])
  # g <= lambda + phi_j-phi_i
  A.append([fi[t]-fj[t] for t in range(5)]+[-1]);B.append(-g)
 result=linprog([0,0,0,0,0,1],A_ub=A,b_ub=B,bounds=[(None,None)]*6,method='highs')
 assert result.success
 x=[Fraction(float(v)).limit_denominator(10000) for v in result.x]
 dual=[-Fraction(float(v)).limit_denominator(10000) for v in result.ineqlin.marginals]
 assert all(sum(Fraction(a)*b for a,b in zip(row,x))<=rhs for row,rhs in zip(A,B))
 coeff=[sum(dual[i]*A[i][j] for i in range(len(A))) for j in range(6)]
 assert coeff==[0,0,0,0,0,-1]
 lower=-sum(dual[i]*B[i] for i in range(len(A)))
 assert lower==x[-1]
 selected=[]
 for k,w in enumerate(dual):
  if w:
   i,j,g=edges[k];selected.append(dict(source=states[i],target=states[j],cost=g,weight=str(w),row=A[k],rhs=B[k]))
 print(json.dumps(dict(best_quadratic_rate=str(x[-1]),coefficients=list(map(str,x)),dual=selected),indent=2))
if __name__=='__main__':main()
