from pathlib import Path
import importlib.util,random,json,itertools
s=importlib.util.spec_from_file_location('m',Path(__file__).with_name('scratch-route-word-selection-two-state-contraction.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
rng=random.Random(20261018);out={'exact_two_state_matrices':0,'actual_rank_intervals':0,'frontier_value_quantiles':0}
def state(q):
 z=[0]*q
 for _ in range(q+1):z[rng.randrange(q)]+=1
 a=[0]
 for r in range(1,q):a.append(a[-1]+1-z[r])
 k=min(a);return tuple(x-k for x in a)
for q in range(2,17):
 for it in range(100):
  a,b=state(q),state(q);c=q*(q-1);g=rng.randrange(max(1,c//2),c+q+1)
  d=m.contraction(a,b,g);aa=sorted(d['before'],reverse=True);bb=sorted(d['after'],reverse=True)
  assert all(sum(aa[:k])>=sum(bb[:k]) for k in range(1,q+1));out['exact_two_state_matrices']+=1
for n in range(2,8):
 for x in itertools.permutations(range(n)):
  for q in range(2,n+1):
   if not all(x[i]<x[i+q] for i in range(n-q)):continue
   for g in range(1,n):
    if not all(x[i]<x[i+h] for h in (2*g,3*g) for i in range(n-h)):continue
    y=list(x)
    for i in range(g,n):
     j=i
     while j>=g and y[j-g]>y[j]:y[j-g],y[j]=y[j],y[j-g];j-=g
    for lo in range(n):
     for hi in range(lo+1,n+1):
      d=tuple(sum(lo<=x[i]<hi for i in range(r,n,q)) for r in range(q));dp=tuple(sum(lo<=y[i]<hi for i in range(r,n,q)) for r in range(q))
      aa=sorted(d,reverse=True);bb=sorted(dp,reverse=True)
      assert all(sum(aa[:k])>=sum(bb[:k]) for k in range(1,q+1));out['actual_rank_intervals']+=1
    # True rank-separated q-frontiers, ordered by the actual key values.
    X=lambda i:x[i%n]+(i//n)*n;Y=lambda i:y[i%n]+(i//n)*n
    for rank in range(n):
     def values(A):
      vals=[]
      for r in range(q):
       i=r
       while A(i)<rank:i+=q
       while A(i-q)>=rank:i-=q
       vals.append(A(i))
      return sorted(vals)
     aa,bb=values(X),values(Y);assert all(v<=u for u,v in zip(aa,bb));out['frontier_value_quantiles']+=1
out['status']='PASS';Path(__file__).with_name('scratch-route-word-selection-two-state-contraction-audit.json').write_text(json.dumps(out,indent=2));print(json.dumps(out))
