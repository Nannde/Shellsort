"""Independent exact two-sorted merger reductions; no frozen-file writes."""
from pathlib import Path
from itertools import combinations, permutations
from fractions import Fraction
import hashlib,json,math,random

ROOT=Path(__file__).resolve().parent
STABLE=[
 '00-model-and-conventions.md','15-inversion-energy-and-comparisons.md',
 'scratch-agent-mixed-router-sorted-source-upper-61.md',
 'references/papers/poonen-1993-worst-case-shellsort.pdf',
 'scratch-agent-actual-support-spectral-61.md',
 'verify_agent_actual_support_spectral_61.py',
 'scratch-agent-actual-support-spectral-audit-61.json',
 'scratch-agent-rank-transport-spectral-61.md',
 'verify_agent_rank_transport_spectral_61.py',
 'scratch-agent-rank-transport-spectral-audit-61.json']
VOLATILE=['scratch-chebyshev-prime-weighted-critical-refresh.md','README.md',
 '40-proved-results-and-prior-art-ledger.md']

def hashes(paths):return {p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in paths}

def hsorted(x,h):return all(x[i]<x[i+h] for i in range(len(x)-h))

def pass_loop(x,h):
 y=x.copy();w=c=0;n=len(y)
 for i in range(h,n):
  value=y[i];j=i
  while j>=h:
   c+=1
   if y[j-h]<=value:break
   y[j]=y[j-h];j-=h;w+=1
  y[j]=value
 return y,w,c

def record_count(x,h):
 total=0
 for r in range(min(h,len(x))):
  current=len(x)+1
  for value in x[r::h]:
   if value<current:current=value;total+=1
 return total

def orbit(x,word):
 y=x.copy();w=c=0
 for h in word:
  y,wi,ci=pass_loop(y,h);w+=wi;c+=ci
 return y,w,c

def two_sorted(n):
 for even_ranks in combinations(range(n),(n+1)//2):
  even=set(even_ranks);odd=[r for r in range(n) if r not in even]
  x=[0]*n;x[::2]=even_ranks;x[1::2]=odd
  yield x

def reduced_odd_words(n):
 odd=list(range(3,n,2))
 for length in range(len(odd)+1):
  for prefix in permutations(odd,length):yield prefix+(1,)

def exact_minima():
 rows=[];word_inputs=0
 for n in [2,4,6,8,10]:
  inputs=list(two_sorted(n));bestw=bestc=None;wword=cword=None;word_count=0
  for word in reduced_odd_words(n):
   word_count+=1;maximumw=maximumc=0
   for x in inputs:
    z,w,c=orbit(x,word)
    assert z==list(range(n))
    maximumw=max(maximumw,w);maximumc=max(maximumc,c);word_inputs+=1
   if bestw is None or maximumw<bestw:bestw=maximumw;wword=word
   if bestc is None or maximumc<bestc:bestc=maximumc;cword=word
  assert bestw>=n//2
  rows.append(dict(N=n,two_sorted_inputs=len(inputs),all_reduced_odd_words=word_count,
                   beta_moves=bestw,beta_comparisons=bestc,
                   one_move_optimal_word=wword,one_comparison_optimal_word=cword))
 for left in rows:
  for right in rows:
   if right['N']%left['N']==0 and right['N']>=left['N']:
    k=right['N']//left['N']
    assert right['beta_moves']>=k*left['beta_moves']
    assert right['beta_comparisons']>=k*left['beta_comparisons']
 return rows,word_inputs

def block_checks():
 rng=random.Random(61271);passes=states=overhead_checks=0
 for l in [2,4,6,8,10]:
  inputs=list(two_sorted(l))
  if len(inputs)>80:inputs=rng.sample(inputs,80)
  for z0 in inputs:
   for k in [2,3,4]:
    n=k*l
    # Include a repeated local pass, even passes, and nonlocal inert passes.
    word=[n-1,l+1,max(1,l-1),2,max(1,l//2),max(1,l-1),1]
    global_x=[t*l+a for t in range(k) for a in z0]
    local_x=z0.copy();gw=gc=lw=lc=0;boundary=nonlocal_c=0
    for h in word:
     before=local_x.copy();global_before=global_x.copy()
     global_x,wi,ci=pass_loop(global_x,h);gw+=wi;gc+=ci
     assert ci==wi+n-record_count(global_before,h)
     if h<l:
      local_x,wl,cl=pass_loop(local_x,h);lw+=wl;lc+=cl
      records=record_count(before,h)
      assert record_count(global_before,h)==records
      assert cl==wl+l-records
      assert wi==k*wl
      assert ci==k*cl+(k-1)*records
      boundary+=(k-1)*records;overhead_checks+=1
     else:
      assert wi==0 and ci==max(0,n-h)
      nonlocal_c+=max(0,n-h)
     assert global_x==[t*l+a for t in range(k) for a in local_x]
     assert hsorted(global_x,2)
     assert gw==k*lw and gc==k*lc+boundary+nonlocal_c
     passes+=1
    assert global_x==list(range(n));states+=1
 return dict(actual_block_orbits=states,complete_block_passes=passes,
             exact_local_record_overhead_cases=overhead_checks)

def scaling_checks():
 rng=random.Random(61272);cases=0
 for l in range(2,22):
  for trial in range(30):
   x=list(range(2*l));rng.shuffle(x)
   word=[rng.randrange(1,l) for _ in range(4)]+[1]
   gx=x.copy();even=x[::2];odd=x[1::2]
   # pass_loop is invariant under increasing key relabeling: keep actual keys.
   for h in word:
    gx,gw,gc=pass_loop(gx,2*h)
    even,ew,ec=pass_loop(even,h);odd,ow,oc=pass_loop(odd,h)
    interleaved=[a for pair in zip(even,odd) for a in pair]
    assert gx==interleaved and gw==ew+ow and gc==ec+oc
    cases+=1
   assert hsorted(gx,2)
 return cases

def powers_three(n):
 gaps=[];h=1
 while h<n:gaps.append(h);h*=3
 return list(reversed(gaps))

def recursion_words(m):
 words=[[]]
 for k in range(1,m+1):words.append([2*h for h in words[-1]]+powers_three(1<<k))
 return words

def recursive_checks():
 rng=random.Random(61273);cases=merges=0;worst={}
 for m in range(1,7):
  n=1<<m;words=recursion_words(m)
  samples=permutations(range(n)) if n<=8 else [rng.sample(range(n),n) for _ in range(120)]
  maximumw=maximumc=0
  for raw in samples:
   x=list(raw)
   def run(node,level):
    nonlocal merges
    if level==0:return node.copy(),0,0
    ev,ew,ec=run(node[::2],level-1);od,ow,oc=run(node[1::2],level-1)
    y=[a for pair in zip(ev,od) for a in pair]
    assert hsorted(y,2)
    w,c=ew+ow,ec+oc
    for h in powers_three(len(node)):
     assert hsorted(y,2*h) and hsorted(y,3*h)
     y,wi,ci=pass_loop(y,h)
     assert wi<=len(node)//2 and ci<=len(node)//2+len(node)-h
     assert hsorted(y,2)
     w+=wi;c+=ci;merges+=1
    assert y==sorted(node)
    return y,w,c
   z,w,c=run(x,m);literal,lw,lc=orbit(x,words[m])
   assert z==literal==list(range(n)) and w==lw and c==lc
   upperw=sum((1<<(m-k))*((1<<k)//2)*len(powers_three(1<<k)) for k in range(1,m+1))
   upperc=sum((1<<(m-k))*sum((1<<k)//2+(1<<k)-h for h in powers_three(1<<k)) for k in range(1,m+1))
   assert w<=upperw and c<=upperc
   maximumw=max(maximumw,w);maximumc=max(maximumc,c);cases+=1
  worst[n]=dict(actual_sampled_max_moves=maximumw,actual_sampled_max_comparisons=maximumc,
                fixed_recursive_word=words[m],exhaustive_all_inputs=n<=8)
 return dict(actual_recursive_inputs=cases,actual_merge_passes=merges,rows=worst)

def merger_upper_checks():
 inputs=passes=0;rows=[]
 for n in [2,4,6,8,10,12,14]:
  word=powers_three(n);maxw=maxc=0
  for x in two_sorted(n):
   y=x.copy();w=c=0
   for h in word:
    assert hsorted(y,2*h) and hsorted(y,3*h)
    y,wi,ci=pass_loop(y,h)
    assert hsorted(y,2) and wi<=n//2 and ci<=n//2+n-h
    w+=wi;c+=ci;passes+=1
   assert y==list(range(n));inputs+=1
   maxw=max(maxw,w);maxc=max(maxc,c)
  rows.append(dict(N=n,word=word,all_two_sorted_inputs=math.comb(n,n//2),
                   worst_moves=maxw,worst_comparisons=maxc))
 return dict(all_two_sorted_inputs=inputs,complete_matching_passes=passes,rows=rows)

def binary_odd_upper_checks():
 inputs=passes=0;rows=[]
 for n in [2,3,4,6,8,10,12,14,16]:
  gaps=[];j=1
  while (1<<j)+1<n:gaps.append((1<<j)+1);j+=1
  word=list(reversed(gaps))+[1];maxw=maxc=0
  assert len(word)<=math.ceil(math.log2(n))
  for x in two_sorted(n):
   y=x.copy();w=c=0;previous=None
   for h in word:
    assert hsorted(y,2)
    if previous is not None:
     assert previous<=3*h and hsorted(y,previous)
    else:assert n<=3 or h>=n/2
    # Check the actual input inversion graph really is a matching.
    invpairs=[(i,i+t*h) for i in range(n) for t in range(1,(n-1-i)//h+1)
              if y[i]>y[i+t*h]]
    assert all(j-i==h for i,j in invpairs)
    endpoints=[i for pair in invpairs for i in pair]
    assert len(endpoints)==len(set(endpoints))
    y,wi,ci=pass_loop(y,h)
    assert wi==len(invpairs) and wi<=n//2 and ci<=n//2+n-h
    w+=wi;c+=ci;previous=h;passes+=1
   assert y==list(range(n));inputs+=1
   maxw=max(maxw,w);maxc=max(maxc,c)
  rows.append(dict(N=n,word=word,all_two_sorted_inputs=math.comb(n,(n+1)//2),
                   worst_moves=maxw,worst_comparisons=maxc))
 return dict(all_two_sorted_inputs=inputs,complete_matching_passes=passes,rows=rows)

def main():
 before=hashes(STABLE);volatile=hashes(VOLATILE)
 minima,pairs=exact_minima()
 data=dict(scope='Fixed standard insertion words; rigorous comparison reduction, no asymptotic move-only claim.',
           exact_small_beta=minima,exhaustive_word_input_pairs=pairs,
           exact_block_embedding=block_checks(),exact_scaled_pass_cost_cases=scaling_checks(),
           actual_recursive_parity=recursive_checks(),existing_pure_three_merger=merger_upper_checks(),
           retained_semigroup_binary_odd_merger=binary_odd_upper_checks())
 assert before==hashes(STABLE) and volatile==hashes(VOLATILE)
 data['frozen_dependencies_sha256']=before
 data['all_frozen_dependencies_unchanged']=True
 data['manuscript_and_indexes_readonly_within_run']=True
 data['new_note_sha256']=hashlib.sha256((ROOT/'scratch-agent-two-sorted-merge-reduction-61.md').read_bytes()).hexdigest()
 data['new_verifier_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
 (ROOT/'scratch-agent-two-sorted-merge-reduction-audit-61.json').write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8')
 print(json.dumps({k:v for k,v in data.items() if k!='frozen_dependencies_sha256'},indent=2))

if __name__=='__main__':main()
