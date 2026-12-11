"""Finite audit of sorted-half reflection path formulas."""
import itertools,json,math
from fractions import Fraction
from pathlib import Path
from verify_agent_forced_adjacent_survival_61 import fullpass

def fvals(n):
 f=[Fraction(0)]*(n+1);f[0]=1
 for m in range(1,n+1):f[m]=1+sum((f[r] for r in range(m-1,-1,-2)),Fraction())/(m+1)
 return f

def pathheights(x,H):
 # merged rank membership: U for left token, D for right token
 rankpos={v:i for i,v in enumerate(x)}
 L=sorted(x[:H]);R=sorted(x[H:]);seq=[]
 for v in sorted(L+R):seq.append(1 if v in R else -1)
 h=0;out=[]
 for step in seq:
  if step==-1:h-=1;out.append(h)
  else:out.append(h);h+=1
 assert h==0
 return out

def main():
 f=fvals(80)
 for m in range(1,80):
  c=Fraction(math.comb(2*((m+1)//2),((m+1)//2)),4**((m+1)//2))
  if m%2==0:assert f[m]==f[m-1]
 for H in range(1,9):
  x=list(range(H,2*H))+list(range(H));heights=pathheights(x,H)
  assert heights==list(range(H))+list(range(H-1,-1,-1))
  total=0
  for o in itertools.permutations(range(H)):
   y=x[:];w=0
   for d in o:y,z,r=fullpass(y,H+d);w+=z
   total+=w
  expect=2*sum(f[m] for m in range(H))
  assert Fraction(total,len(list(itertools.permutations(range(H)))))==expect/2
  for d in range(H):
   y=x[:];y,z,r=fullpass(y,H+d)
   assert len(pathheights(y,H))==2*H
 result=dict(recurrence_values=80,exact_halfrotation_orders=sum(math.factorial(H) for H in range(1,9)),all_checks_passed=True)
 Path('scratch-agent-sorted-half-reflection-path-audit-61.json').write_text(json.dumps(result,indent=2),encoding='utf-8');print(json.dumps(result))
if __name__=='__main__':main()
