from pathlib import Path
import random,hashlib,json
ROOT=Path(__file__).resolve().parent
def step(x,q):
 y=list(x);w=c=0
 for i in range(q,len(y)):
  v=y[i];j=i
  while j>=q:
   c+=1
   if y[j-q]<=v:break
   y[j]=y[j-q];j-=q;w+=1
  y[j]=v
 return y,w,c
def main():
 rng=random.Random(20261011);cases=passes=0
 for K in range(3,26):
  for b in (K-1,K+1):
   k=min(K,b);N=3*k*k+1;n0=k*(N//k)
   x=[k*a-(k-1)*r for a in range(n0//k) for r in range(k)]
   hi=max(x);x.extend(hi+j+1 for j in range(N-n0))
   assert len(x)==N
   assert all(x[i]<x[i+K] for i in range(N-K))
   assert all(x[i]<x[i+b] for i in range(N-b))
   word=[b*rng.randrange(1,N//b+3) for _ in range(9)]+[b,1,2,1]
   y=x;totalW=totalC=0;seenOne=False
   for q in word:
    z,w,c=step(y,q);passes+=1
    if not seenOne and q!=1:assert z==x and w==0
    if q==1:seenOne=True
    totalW+=w;totalC+=c;y=z
   assert y==sorted(x) and 16*totalW>=N*(k*k-1)
   assert totalC>=totalW;cases+=1
 names=['scratch-root-single-column-arity-obstruction.md',
        'verify_root_single_column_arity_obstruction.py']
 result=dict(all_checks_passed=True,fixed_actual_sources=cases,actual_passes=passes,
             unrestricted_schedules_excluded=False,lean_verified=False,
             hashes={n:hashlib.sha256((ROOT/n).read_bytes()).hexdigest() for n in names})
 (ROOT/'scratch-root-single-column-arity-obstruction-audit.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
 print(json.dumps(result))
if __name__=='__main__':main()
