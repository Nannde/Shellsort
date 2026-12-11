"""Independent finite insertion and static-potential verification for the all-k family."""
from pathlib import Path
from fractions import Fraction
from itertools import combinations
import hashlib,json,random
ROOT=Path(__file__).resolve().parent

def direct(x,q=1):
 y=list(x);w=0
 for i in range(q,len(y)):
  v=y[i];j=i
  while j>=q and y[j-q]>v:y[j]=y[j-q];j-=q;w+=1
  y[j]=v
 return y,w
def count_inversions(x):
 return sum(x[i]>x[j] for i in range(len(x)) for j in range(i+1,len(x)))
def main():
 certpath=ROOT/'scratch-root-consecutive-static-certificates.json'
 source_before=hashlib.sha256(certpath.read_bytes()).hexdigest()
 data=json.loads(certpath.read_text())
 checks=dict(all_k_actual_families=0,ordered_tail_lengths=0,scaled_q_families=0,semigroup_gap_counts=0,
             potential_states=0,potential_edges=0,actual_small_certificate_inputs=0)
 rows=[]
 for k in range(2,41):
  for t in (k-1,k,k+3,2*k+1):
   N=k*t;x=[k*a-(k-1)*r for a in range(t) for r in range(k)]
   assert len(set(x))==N
   assert all(x[i]<x[i+k] for i in range(N-k))
   assert all(x[i]<x[i+k+1] for i in range(N-k-1))
   expected=Fraction(N*(k*k-1),6)-Fraction(k*(k*k-1)*(k-2),24)
   assert expected.denominator==1
   y,w=direct(x);assert y==sorted(x) and w==expected
   assert w>=Fraction(N*(k*k-1),8);checks['all_k_actual_families']+=1
   if k<=10:
    assert count_inversions(x)==expected
   rows.append(dict(k=k,N=N,moves=w))
  missing=[a*k+b for b in range(1,k) for a in range(b)]
  assert len(missing)==k*(k-1)//2 and len(set(missing))==len(missing)
  for h in range(1,k*(k-1)+k):
   represented=any(h-b*(k+1)>=0 and (h-b*(k+1))%k==0 for b in range(h//(k+1)+1))
   assert represented==(h not in missing);checks['semigroup_gap_counts']+=1
  for extra in (1,k-1):
   N=2*k*k+extra;N0=k*(N//k)
   x=[k*a-(k-1)*r for a in range(N0//k) for r in range(k)]
   top=max(x)
   x.extend(top+j+1 for j in range(extra))
   assert len(x)==N and all(x[i]<x[i+k] for i in range(N-k))
   assert all(x[i]<x[i+k+1] for i in range(N-k-1))
   _,w=direct(x)
   assert w>=Fraction((k*k-1)*N,16)
   checks['ordered_tail_lengths']+=1
 for k in range(2,9):
  t=k+2;L=k*t;base=[k*a-(k-1)*r for a in range(t) for r in range(k)]
  rank={v:i for i,v in enumerate(sorted(base))}
  for q in (2,3,5):
   N=q*L;x=[0]*N
   for r in range(q):
    for j,v in enumerate(base):x[r+q*j]=r*L+rank[v]
   assert all(x[i]<x[i+k*q] for i in range(N-k*q))
   assert all(x[i]<x[i+(k+1)*q] for i in range(N-(k+1)*q))
   y,w=direct(x,q)
   expected=Fraction(N*(k*k-1),6)-Fraction(q*k*(k*k-1)*(k-2),24)
   assert w==expected;checks['scaled_q_families']+=1
 for cert in data['certificates']:
  k=cert['k'];P=cert['numerator'];D=cert['denominator']
  table={tuple(row['state']):row['h'] for row in cert['potentials']}
  assert Fraction(P,D)==Fraction(k*k-1,6)
  reached={(0,)*k};front=[(0,)*k];edges=0
  for a in front:
   assert a in table and min(a)==0
   for r in range(k):
    b=list(a);b[r]+=1
    if any(b[(s+1)%k]>b[s]+(s+k+1)//k for s in range(k)):continue
    lo=min(b);b=tuple(v-lo for v in b)
    G=sum(max(0,a[s]-a[r]-(s<r)) for s in range(k) if s!=r)
    assert b in table and D*G<=P+table[b]-table[a];edges+=1
    if b not in reached:reached.add(b);front.append(b)
  assert reached==set(table) and len(reached)==cert['states'] and edges==cert['edges']
  for r in range(k):
   terminal=tuple(int(s<r) for s in range(k));lo=min(terminal);terminal=tuple(v-lo for v in terminal)
   assert table[terminal]==table[(0,)*k]
  checks['potential_states']+=len(table);checks['potential_edges']+=edges
  # A sampled finite walk is reconstructed into actual distinct ranks and checked directly.
  rng=random.Random(20261011+k)
  for _ in range(70):
   counts=[0]*k;colors=[]
   for j in range(30):
    allowed=[]
    for r in range(k):
     b=counts.copy();b[r]+=1
     if all(b[(s+1)%k]<=b[s]+(s+k+1)//k for s in range(k)):allowed.append(r)
    r=rng.choice(allowed);counts[r]+=1;colors.append(r)
   target=max(counts)
   while min(counts)<target:
    r=min((s for s in range(k) if counts[s]<target),key=lambda s:s+k*counts[s])
    counts[r]+=1;colors.append(r)
   x=[None]*len(colors);used=[0]*k
   for rank,r in enumerate(colors):x[r+k*used[r]]=rank;used[r]+=1
   assert None not in x and all(x[i]<x[i+k+1] for i in range(len(x)-k-1))
   _,w=direct(x);assert D*w<=P*len(x);checks['actual_small_certificate_inputs']+=1
 assert hashlib.sha256(certpath.read_bytes()).hexdigest()==source_before
 names=['scratch-root-consecutive-gap-quadratic-congestion.md',
        'scratch_root_consecutive_static_certificates.py',
        'scratch-root-consecutive-static-certificates.json',
        'verify_root_consecutive_gap_quadratic_congestion.py']
 out=dict(all_checks_passed=True,checks=checks,actual_family_rows=rows,
          all_k_lower_and_order_upper_proved=True,sharp_leading_upper_certified_k=list(range(2,8)),
          all_k_sharp_leading_upper_claimed=False,lean_verified=False,
          hashes={n:hashlib.sha256((ROOT/n).read_bytes()).hexdigest() for n in names})
 (ROOT/'scratch-root-consecutive-gap-quadratic-congestion-audit.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
 print(json.dumps({k:v for k,v in out.items() if k!='actual_family_rows'}))
if __name__=='__main__':main()
