"""Exact finite certificate for Fix(5) intersect Fix(7), independent of LP."""
from pathlib import Path
from itertools import product
from fractions import Fraction as F
import json,hashlib
ROOT=Path(__file__).resolve().parent
D=7031250
COEFF=[-58500,-11250,68,-54,33,-57]

def legal(a):return all(a[(i+7)%5]<=a[i]+(i+7)//5 for i in range(5))
def features(a):
 b=[5*a[i]+i for i in range(5)];z=[5*x-sum(b) for x in b]
 q=[sum((b[i]-b[(i+d)%5])**2 for i in range(5)) for d in (1,2)]
 return q+[sum(z[i]**3 for i in range(5))]+[sum(z[i]**2*z[(i+d)%5] for i in range(5)) for d in (1,2,3)]
def pairfeatures(a):
 b=[5*a[i]+i for i in range(5)];z=[5*x-sum(b) for x in b]
 return [sum((b[i]-b[(i+d)%5])**2 for i in range(5)) for d in (1,2)]+[sum((b[i]-b[(i+d)%5])**3 for i in range(5)) for d in (1,2)]+[sum(x**3 for x in z)]
def potential_num(a):return sum(c*x for c,x in zip(COEFF,features(a)))
def cost(a,r):return sum(max(0,a[i]-a[r]-int(i<r)) for i in range(5) if i!=r)
def insertion(x):
 y=list(x);w=0
 for i in range(1,len(y)):
  v=y[i];j=i
  while j>0 and y[j-1]>v:y[j]=y[j-1];j-=1;w+=1
  y[j]=v
 return y,w

def main():
 # Cyclic p-constraint has five positive edge bounds summing to 7.
 # From any zero coordinate to every other takes at most four edges,
 # so every normalized admissible coordinate is at most 6.
 states=[a for a in product(range(7),repeat=5) if min(a)==0 and legal(a)]
 assert len(states)==330
 state_set=set(states);edge_count=0;min_slack=None;zero_edges=0
 for a in states:
  assert potential_num(a)==potential_num([a[-1]+1]+list(a[:-1]))
  for r in range(5):
   b=list(a);b[r]+=1
   if not legal(b):continue
   lo=min(b);b=tuple(x-lo for x in b);assert b in state_set
   gap=23*D//5+potential_num(b)-potential_num(a)-D*cost(a,r)
   assert gap>=0
   edge_count+=1;min_slack=gap if min_slack is None else min(min_slack,gap);zero_edges+=gap==0
 assert edge_count==1050
 # Exact four-edge obstruction to every pairwise cyclic cubic potential.
 weighted=[((0,3,0,4,1),2,F(1,3)),((0,3,1,4,2),1,F(1,3)),((0,4,1,4,2),3,F(1,6)),((0,4,1,5,2),0,F(1,6))]
 balance=[F(0)]*5;mean=F(0);obstruction=[]
 for a,r,weight in weighted:
  b=list(a);b[r]+=1;assert legal(a) and legal(b)
  lo=min(b);b=tuple(x-lo for x in b)
  delta=[y-x for x,y in zip(pairfeatures(a),pairfeatures(b))]
  balance=[x+weight*y for x,y in zip(balance,delta)];g=cost(a,r);mean+=weight*g
  obstruction.append(dict(source=a,target=b,color=r,weight=str(weight),cost=g,pairwise_delta=delta))
 assert balance==[0]*5 and mean==F(14,3) and mean-F(23,5)==F(1,15)
 # Endpoints and sharp actual arrays.
 origin=potential_num([0]*5)
 for N in range(301):assert potential_num([N//5+int(i<N%5) for i in range(5)])==origin
 window=[0,-17,-4,-21,-8];pairs=[]
 for r,s0 in product(range(5),repeat=2):
  for ell in range(int(s0<=r),(window[r]-window[s0]-1)//5+1):pairs.append((r,s0,ell))
 assert len(pairs)==23 and sum(e for r,s0,e in pairs)==30 and max(e for r,s0,e in pairs)==4
 for M in range(5,61):
  x=[5*a+window[r] for a in range(M) for r in range(5)]
  assert len(set(x))==len(x) and all(x[i]<x[i+q] for q in (5,7) for i in range(len(x)-q))
  y,w=insertion(x);assert y==sorted(x) and w==23*M-30
 names=['scratch-agent-nonconsecutive-five-seven-proof.md','scratch-agent-nonconsecutive-five-seven-verify.py']
 result=dict(all_checks_passed=True,states=len(states),edges=edge_count,min_scaled_slack=min_slack,zero_slack_edges=zero_edges,
             sharp_rate='23/5',potential_denominator=D,potential_numerators=COEFF,
             pairwise_obstruction=obstruction,pairwise_weighted_cost=str(mean),pairwise_excess='1/15',
             endpoint_checks=301,actual_affine_arrays=56,sharp_affine_formula='23*M-30 for N=5*M, M>=5',
             lean_verified=False,global_optimality_claimed=False,
             hashes={n:hashlib.sha256((ROOT/n).read_bytes()).hexdigest() for n in names if (ROOT/n).exists()})
 (ROOT/'scratch-agent-nonconsecutive-five-seven-audit.json').write_text(json.dumps(result,indent=2)+'\n')
 print(json.dumps(result),flush=True)
if __name__=='__main__':main()
