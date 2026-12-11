from pathlib import Path
import hashlib,json,random
ROOT=Path(__file__).resolve().parent
def inv(x):return sum(x[i]>x[j] for i in range(len(x)) for j in range(i+1,len(x)))
def run_pass(x,q):
 y=list(x);W=C=0
 for i in range(q,len(y)):
  v=y[i];j=i
  while j>=q:
   C+=1
   if y[j-q]<=v:break
   y[j]=y[j-q];j-=q;W+=1
  y[j]=v
 return y,W,C
def input_from_admissible_colors(k,steps,rng):
 a=[0]*k;colors=[]
 for _ in range(steps):
  allowed=[]
  for r in range(k):
   b=a.copy();b[r]+=1
   if all(b[(s+1)%k]<=b[s]+(s+k+1)//k for s in range(k)):allowed.append(r)
  r=rng.choice(allowed);a[r]+=1;colors.append(r)
 top=max(a)
 while min(a)<top:
  r=min((s for s in range(k) if a[s]<top),key=lambda s:s+k*a[s])
  a[r]+=1;colors.append(r)
 x=[None]*len(colors);a=[0]*k
 for rank,r in enumerate(colors):x[r+k*a[r]]=rank;a[r]+=1
 return x
def main():
 rng=random.Random(20261011);counts=dict(swap_identities=0,actual_suffixes=0,chronological_passes=0)
 for _ in range(1200):
  n=rng.randrange(3,45);x=list(range(n));rng.shuffle(x)
  i=rng.randrange(n-1);j=rng.randrange(i+1,n)
  if x[i]<x[j]:x[i],x[j]=x[j],x[i]
  A,B=x[i],x[j];old=inv(x);x[i],x[j]=x[j],x[i]
  assert old-inv(x)==1+2*sum(B<x[t]<A for t in range(i+1,j))
  counts['swap_identities']+=1
 for k in range(2,10):
  for _ in range(35):
   x=input_from_admissible_colors(k,rng.randrange(15,90),rng);n=len(x);initial=inv(x)
   assert all(x[i]<x[i+k] for i in range(n-k))
   assert all(x[i]<x[i+k+1] for i in range(n-k-1))
   assert 6*initial<=n*(k*k-1)
   W=C=scan=0;y=x
   word=[rng.randrange(1,n+8) for _ in range(12)]+[1]
   for q in word:
    old=inv(y);y,w,c=run_pass(y,q);new=inv(y)
    assert old-new>=w
    W+=w;C+=c;scan+=max(0,n-q)
    assert W<=initial-new and C<=initial+scan
    counts['chronological_passes']+=1
   assert y==list(range(n));counts['actual_suffixes']+=1
 names=['scratch-root-consecutive-entry-suffix-budget.md','verify_root_consecutive_entry_suffix_budget.py']
 out=dict(all_checks_passed=True,checks=counts,comparison_scan_sum_retained=True,
          prefix_construction_claimed=False,lean_verified=False,
          hashes={n:hashlib.sha256((ROOT/n).read_bytes()).hexdigest() for n in names})
 (ROOT/'scratch-root-consecutive-entry-suffix-budget-audit.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
 print(json.dumps(out))
if __name__=='__main__':main()
