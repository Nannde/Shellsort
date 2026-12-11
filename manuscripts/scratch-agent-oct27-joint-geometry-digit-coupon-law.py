"""One independent-digit original-input law and actual column-local service coding."""
from itertools import product
from importlib.util import spec_from_file_location,module_from_spec
from collections import Counter
from pathlib import Path
from random import Random
import json,math
s=spec_from_file_location('odd','scratch-agent-oct27-joint-geometry-odd-base-orbits.py');odd=module_from_spec(s);s.loader.exec_module(odd)

def inverse(v):
 q=len(v);p=[0]*q
 for i,m in enumerate(v):p[m%q]=i-q*(m//q)
 return p

def affine(v):
 p=inverse(v);q=len(v);K=(q-1).bit_length();C=p[0];w=[p[1<<j]-C for j in range(K)]
 assert all(p[m]==C+sum(w[j] for j in range(K) if m>>j&1) for m in range(q))
 return C,w

def program(K,radix):
 ans=[]
 for j in range(K-1,-1,-1):
  gs=[];g=1<<j
  while g<4*(1<<K):gs.append(g);g*=radix
  ans.extend(gs[::-1] if radix>1 else [1<<j])
 return ans

def check(E,word):
 K=len(E);q=1<<K;weights=[(1<<j)*(2*E[j]+1) for j in range(K)];v=odd.raw_from_coeff(K,0,weights);actions=[[] for _ in E];W=0
 for g in word:
  C,w=affine(v);out,wg=odd.infinite_pass(v,g);C1,w1=affine(out);j=(g&-g).bit_length()-1
  assert j<K and all(w1[k]==w[k] for k in range(K) if k!=j)
  assert (w[j]-w1[j])%(2*g)==0;d=(w[j]-w1[j])//(2*g)
  assert C1-C==g*d and 2*wg>=q*abs(d)
  actions[j].append(d);W+=wg;v=out
 assert affine(v)[1]==[1<<j for j in range(K)]
 for j in range(K):
  recovered=sum((g//(1<<j))*d for g,d in zip([g for g in word if (g&-g)==1<<j],actions[j]))
  assert recovered==E[j]
 code=tuple(d for arr in actions for d in arr)
 return W,code,sum(abs(d) for d in code)

def main():
 R=Random(2710740);stats=Counter();rows=[];finite=[]
 for K in range(1,6):
  ranges=[range(1<<max(0,K-j-1)) for j in range(K)]
  # Real high-to-low one-pass-per-column merge; no hidden odd parents.
  words=[('binary',[1<<j for j in range(K-1,-1,-1)]),('ternary',program(K,3)),('quinary',program(K,5))]
  for label,word in words:
   codes=set();sumW=sumA=0;count=0
   for E in product(*ranges):
    W,code,A=check(E,word);assert code not in codes;codes.add(code);sumW+=W;sumA+=A;count+=1
   entropy=K*(K-1)//2
   assert len(codes)==1<<entropy
   assert entropy<=len(word)*math.log2(3)+sumA/count+1e-10
   assert sumA*(1<<K)<=2*sumW
   stats['complete_parameter_laws']+=1;stats['actual_periodic_histories']+=count;stats['actual_periodic_passes']+=count*len(word)
   rows.append(dict(K=K,word=label,passes=len(word),source_count=count,input_entropy=entropy,mean_actions=sumA/count,mean_moves_per_site=sumW/count/(1<<K)))
 for K in (3,4):
  q=1<<K;D=(K+1)*q;n=64*D*(K*K+1)
  for radix in (1,3,5):
   word=[1<<j for j in range(K-1,-1,-1)] if radix==1 else program(K,radix)
   assert len(word)<=K*K
   for rep in range(2):
    E=[R.randrange(1<<max(0,K-j-1)) for j in range(K)]
    v=odd.raw_from_coeff(K,0,[(1<<j)*(2*E[j]+1) for j in range(K)])
    raw=[v[i%q]+q*(i//q) for i in range(n)];rank={x:i for i,x in enumerate(sorted(raw))};arr=[rank[x] for x in raw]
    W=C=scans=A=equalities=0
    for time,g in enumerate(word,1):
     oldC,w=affine(v);v1,perW=odd.infinite_pass(v,g);newC,w1=affine(v1);j=(g&-g).bit_length()-1;d=(w[j]-w1[j])//(2*g);A+=abs(d)
     actual=0
     for root in range(g,n):
      at=root
      while at>=g:
       C+=1
       if arr[at-g]<arr[at]:break
       arr[at-g],arr[at]=arr[at],arr[at-g];raw[at-g],raw[at]=raw[at],raw[at-g];W+=1;actual+=1;at-=g
     scans+=n-g
     assert actual>=n*abs(d)//4
     margin=4*D*time
     for i in range(margin,n-margin):assert raw[i]==v1[i%q]+q*(i//q)
     equalities+=max(0,n-2*margin);v=v1
    assert arr==list(range(n)) and W>=n*A//4
    finite.append(dict(K=K,n=n,radix=radix,E=E,moves=W,comparisons=C,scans=scans,actions=A,raw_equalities=equalities))
 Path('scratch-agent-oct27-joint-geometry-digit-coupon-law-audit.json').write_text(json.dumps(dict(counts=dict(stats),rows=rows,finite=finite),indent=2),encoding='utf-8')
 print(json.dumps(dict(counts=dict(stats),rows=rows,finite=finite)))
if __name__=='__main__':main()
