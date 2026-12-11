"""Independent fixed-certificate and original-history checks for coarse tiles.

No registered builder/solver/verifier is imported. Writes only this route's
new audit. Fixed dual proof checks every mathematically enumerated state.
"""
from fractions import Fraction as F
from itertools import product, permutations
from collections import deque
from pathlib import Path
from random import Random
from decimal import Decimal, localcontext
import importlib.util
import json

ROOT=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('new_tile',ROOT/'scratch-route-coarse-tile-sorter.py')
new=importlib.util.module_from_spec(spec);spec.loader.exec_module(new)
cert=json.loads((ROOT/'scratch-route-coarse-tile-certificate.json').read_text(encoding='utf-8'))
rng=Random(20261016511)
counts=dict(complete_states=0,complete_edges=0,literal_marked_edges=0,
            all_original_histories=0,actual_cells=0,actual_passes=0,
            random_original_histories=0,pumped_ordinary_sources=0,
            scalar_words=0,unknown_checks=0)


def held(x,g):
    return all(x[i]<x[i+g] for i in range(len(x)-g))


def insert(x,g,marked=None):
    x=list(x);W=C=B=markedW=0
    for i in range(g,len(x)):
        B+=1;key=x[i];at=i
        while at>=g:
            C+=1
            if x[at-g]<key:break
            x[at]=x[at-g];at-=g;W+=1
            if key==marked:markedW+=1
        x[at]=key
    return tuple(x),W,C,B,markedW


def legal(a):
    return all(a[(r+11)%5]<=a[r]+(r+11)//5 for r in range(5))


def numeric_marker_fee(a,r):
    # A physical ordinary completion, independently sorted by saved-key insertion.
    low={s+5*j for s in range(5) for j in range(a[s])}
    p=r+5*a[r];tau=len(low);N=64
    assert max(low|{p})<N
    x=[None]*N
    for v,i in enumerate(sorted(low)):x[i]=v
    x[p]=tau
    v=tau+1
    for i in range(N):
        if x[i] is None:x[i]=v;v+=1
    assert held(x,5) and held(x,11)
    fee=0
    for g in (4,1):
        x,w,c,b,mw=insert(x,g,tau);fee+=mw
    assert x==tuple(range(N))
    return fee


# Independent Apéry bound: max normalized a<=ceil(44/5)=9. Enumerate
# all 10^5 boxes and apply the PHYSICAL 11-order ideal inequalities.
states=tuple(a for a in product(range(10),repeat=5) if min(a)==0 and legal(a))
claimed=tuple(tuple(a) for a in cert['states'])
assert len(states)==len(claimed)==1365 and set(states)==set(claimed)
index={a:i for i,a in enumerate(claimed)}
H=cert['potential_scaled']
assert len(H)==1365 and min(H)==0 and max(H)==95
expected=[]
for a in states:
    u=index[a]
    for r in range(5):
        raw=tuple(v+int(j==r) for j,v in enumerate(a))
        if not legal(raw):continue
        target=tuple(v-min(raw) for v in raw)
        v=index[target]
        fee=numeric_marker_fee(a,r)
        expected.append((u,v,r,fee))
        assert 11*fee<=31+H[v]-H[u]
        counts['literal_marked_edges']+=1
assert set(expected)==set(tuple(e) for e in cert['edges'])
assert len(expected)==5005
counts['complete_states']=len(states);counts['complete_edges']=len(expected)
edges=tuple(tuple(e) for e in cert['edges'])
cycle=cert['tight_cycle']
assert len(cycle)==55 and sum(edges[e][3] for e in cycle)==155
assert all(edges[cycle[i]][1]==edges[cycle[(i+1)%len(cycle)]][0] for i in range(len(cycle)))


def verify_original(x):
    n=len(x);desc=new.fixed_sorter(n)
    assert desc['status']=='PROVED_ALL_INPUT_FIXED_SORTER'
    cur=tuple(x);W=C=B=0;actualword=[]
    for scale in desc['scales']:
        assert held(cur,5*scale) and held(cur,11*scale)
        cellW=0
        for g in (4*scale,scale):
            if g>=n:continue
            actualword.append(g)
            cur,w,c,b,m=insert(cur,g)
            W+=w;C+=c;B+=b;cellW+=w
            counts['actual_passes']+=1
        assert held(cur,scale) and F(cellW)<=F(31,11)*n
        counts['actual_cells']+=1
    assert tuple(actualword)==desc['word']
    assert cur==tuple(range(n))
    assert W<=desc['moves_upper'] and C<=desc['comparisons_upper']
    assert B==desc['scans'] and W+C+B<=desc['total_upper']
    return W,C,B


for n in range(1,9):
    for x in permutations(range(n)):
        verify_original(x)
        counts['all_original_histories']+=1

for case in range(120):
    n=rng.randrange(9,1500)
    x=list(range(n));rng.shuffle(x)
    verify_original(x)
    counts['random_original_histories']+=1


# Turn the actual tight cycle into ordinary sources using real closed rank paths.
adj=[[] for _ in claimed]
for ei,(u,v,r,w) in enumerate(edges):adj[u].append((v,ei))
zero=index[(0,)*5];hub=edges[cycle[0]][0]
def path(start,end):
    todo=deque([start]);prev={start:None}
    while todo:
        u=todo.popleft()
        if u==end:break
        for v,ei in adj[u]:
            if v not in prev:prev[v]=(u,ei);todo.append(v)
    assert end in prev
    out=[];at=end
    while at!=start:
        u,ei=prev[at];out.append(ei);at=u
    return tuple(reversed(out))
entry,exit=path(zero,hub),path(hub,zero)
bridge_gap=None
pumped=[]
for repeats in (1,2,10,100):
    walk=entry+tuple(cycle)*repeats+exit
    n=len(walk);a=[0]*5;x=[None]*n;fee=0;at=zero
    for rank,ei in enumerate(walk):
        u,v,r,w=edges[ei];assert u==at
        pos=r+5*a[r];a[r]+=1
        assert pos<n and x[pos] is None
        x[pos]=rank;fee+=w;at=v
    assert at==zero and len(set(a))==1 and held(x,5) and held(x,11)
    out=tuple(x);moves=0
    for g in (4,1):out,w,c,b,m=insert(out,g);moves+=w
    assert out==tuple(range(n)) and moves==fee
    gap=F(31*n,11)-moves
    if bridge_gap is None:bridge_gap=gap
    assert gap==bridge_gap
    pumped.append(dict(repeats=repeats,length=n,moves=moves,price_gap=str(gap)))
    counts['pumped_ordinary_sources']+=1


for n in (1,2,4,5,6,11,12,25,64,121,1000,10**6,10**20,1<<100):
    d=new.fixed_sorter(n)
    assert all(1<=g<n for g in d['word'])
    assert len(set(d['word']))==len(d['word'])
    assert d['scans']==sum(n-g for g in d['word'])
    assert d['total_upper']==2*d['moves_upper']+2*d['scans']
    counts['scalar_words']+=1
assert new.fixed_sorter(10**100,max_cells=3)['status']=='UNKNOWN'
assert new.fixed_sorter(10**100,max_cells=3)['word'] is None
counts['unknown_checks']+=1

with localcontext() as context:
    context.prec=50
    cnew=Decimal(53)/(22*Decimal(5).ln()*Decimal(11).ln())
    cold=1/(Decimal(2).ln()*Decimal(5).ln())
    improvement=100*(1-cnew/cold)
    constants=dict(comparisons_leading=str(cnew),binary_pure5_comparisons=str(cold),
                   percent_reduction_relative_to_that_family=str(improvement),
                   total_definition='W+C+Bscan',total_leading=str(2*cnew))
sample=new.fixed_sorter(10**6)
audit=dict(status='PASS',counts=counts,
           all_size_proof='complete fixed all-edge rational certificate plus real '
                          'closed replicas; coarse parents/vacuity induction for every N',
           fixed_certificate=dict(states=1365,edges=5005,price='31/11',
                                  potential_range=[min(H),max(H)],tight_cycle_length=55,
                                  tight_cycle_fee=155),
           pumped_ordinary_sources=pumped,constants=constants,
           million_sample=dict(cells=sample['cells'],passes=sample['passes'],
                               moves_upper=str(sample['moves_upper']),
                               comparisons_upper=str(sample['comparisons_upper']),
                               scans=sample['scans'],total_upper=str(sample['total_upper'])),
           boundary='no new complexity order or unrestricted optimality; no literature-record claim')
(ROOT/'scratch-route-coarse-tile-audit.json').write_text(json.dumps(audit,indent=2)+'\n',encoding='utf-8')
print(json.dumps(audit,indent=2))
