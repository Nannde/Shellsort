"""Integer check of the explicit three-moment cubic candidate."""
from scratch_root_consecutive_gap_density_probe import graph
import json
def potential(a):
 k=len(a);b=[k*a[i]+i for i in range(k)];Q=C=0
 for d in range(1,k):
  dif=[b[i]-b[(i+d)%k] for i in range(k)]
  Q+=d*(k-d)*sum(x*x for x in dif)
  C+=(k-2*d)*sum(x**3 for x in dif)
 Z=[k*x-sum(b) for x in b]
 return -6*k*(k*k-1)*Q-k*(k-1)*C+2*(k+1)*sum(x**3 for x in Z)
def check(k):
 states,edges=graph(k,k+1);H=[potential(a) for a in states]
 D=12*(k-1)*k**5*(k+1);P=D*(k*k-1)//6
 slacks=[P+H[j]-H[i]-D*g for i,j,g in edges]
 bad=[(states[i],states[j],g,s) for (i,j,g),s in zip(edges,slacks) if s<0]
 return dict(k=k,states=len(states),edges=len(edges),min_slack=min(slacks),bad=bad[:1])
if __name__=='__main__':
 for k in range(2,10):print(json.dumps(check(k)),flush=True)
