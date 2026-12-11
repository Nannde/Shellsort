"""NEW driver; writes NEW459 audit only. Do not rerun once registered.

Exact algebra plus independent ordinary numeric full-word checks.
"""
from fractions import Fraction as F
from itertools import permutations
from math import factorial
from pathlib import Path
from random import Random
from collections import Counter
from functools import lru_cache
import json
from scratch_root_held_pair_quadratic_budget import (
    pair_ideal_states,eligible_markers,held_pair_quadratic_budget,held_pair_envelope_floor)
from scratch_root_quadratic_mask_budget_obstruction import translated_source

counts=Counter()

def numeric_pass(x,g):
    a=list(x);W=C=0;alpha=[0]*len(a)
    for i in range(g,len(a)):
        key=a[i];j=i
        while j>=g:
            C+=1
            if a[j-g]<=key:break
            alpha[a[j-g]]+=1;a[j]=a[j-g];j-=g;W+=1
        a[j]=key
    return tuple(a),W,C,alpha

def fullword(x,word):
    a=x;W=C=0;alpha=[0]*len(x);H=len(x)//2
    for d in word:
        a,w,c,row=numeric_pass(a,H+d);W+=w;C+=c
        alpha=[u+v for u,v in zip(alpha,row)]
        assert all(a[i]<a[H+i] for i in range(H))
        counts['literalHeldHNumericPasses']+=1
    assert C==H*(H+1)//2 and sum(alpha)==W
    return W,alpha

def ordinary_inputs(H):
    # Independent literal permutations; no graph enumeration backend.
    for x in permutations(range(2*H)):
        if all(x[i]<x[H+i] for i in range(H)):yield x

# Generic ideal-only nonnegative signed quadratic fields; cube negativity allowed.
rng=Random(459)
for H in range(1,7):
    N=2*H
    for case in range(45):
        b={(i,j):F(rng.randrange(-9,10),rng.randrange(1,5)) for i in range(N) for j in range(i+1,N)}
        c=F(rng.randrange(-4,5));a=[F(0)]*N
        for z in range(N):
            terms=[]
            for _,low in pair_ideal_states(H):
                if z not in tuple(eligible_markers(H,low)):continue
                terms.append(sum((v for (i,j),v in b.items() if(i==z and low>>j&1)or(j==z and low>>i&1)),F(0)))
            a[z]=-c-min(terms)+rng.randrange(3)
        info=held_pair_quadratic_budget(c,a,b)
        assert info['status']=='nonnegative_ideal_drifts_only'
        counts['signedQuadraticIdealFields']+=1
        counts['nonnegativeIdealEdgeChecks']+=2*H*3**(H-1)
        if H<=4 and case<3:
            sums=[F(0)]*N;total=F(0)
            def drift(low,z):
                return c+a[z]+sum((v for(i,j),v in b.items()if(i==z and low>>j&1)or(j==z and low>>i&1)),F(0))
            def trace(path,weight):
                low=0;cost=F(0)
                for z in path:
                    assert z in tuple(eligible_markers(H,low))
                    v=drift(low,z);cost+=v;sums[z]+=weight*v;low|=1<<z
                assert cost==info['totalEndpointBudget'];counts['completeMixtureRankPaths']+=1
            for order in permutations(range(H)):
                trace(tuple(z for i in order for z in (i,H+i)),F(1,2*factorial(H)))
            for L in permutations(range(H)):
                for R in permutations(range(H)):
                    trace(L+tuple(H+i for i in R),F(1,2*factorial(H)**2))
            assert sums==info['mixtureMeans'];counts['mixtureMeanIdentities']+=N

# Actual fixed-input WORD fee tables, rank ideals and SAME-input sum.
fee_tables={};finite_max={}
for H in range(1,5):
    table={};maximum=F(0)
    for x in ordinary_inputs(H):
        sums=[0]*(2*H);total=0
        a,w,c,_=numeric_pass(x,H);assert a==x and w==0 and c==H
        for word in permutations(range(H)):
            w,alpha=fullword(x,word);total+=w;sums=[u+v for u,v in zip(sums,alpha)]
            counts['ordinaryFullWords']+=1
        mean=F(total,factorial(H));maximum=max(maximum,mean)
        low=0;positions=sorted(range(2*H),key=x.__getitem__)
        for rank,z in enumerate(positions):
            assert z in tuple(eligible_markers(H,low))
            fee=F(sums[rank],factorial(H));key=(low,z)
            if key in table:assert table[key]==fee
            table[key]=fee;low|=1<<z
            counts['ordinaryRankFeeAndCompletionChecks']+=1
        counts['ordinaryHeldHInputs']+=1
    assert len(table)==2*H*3**(H-1)
    fee_tables[H]=table;finite_max[H]=str(maximum)
    counts['completeIdealFeeCells']+=len(table)

# Harmonic sources are ACTUAL held-H fixed points, all translations/reflections.
for m in range(1,9):
    for H in (m*m+1,m*m+3,2*m*m+3):
        for k in range(H-m*m):
            for reflect in (False,True):
                src=translated_source(H,m,k,reflect=reflect);x=src['input']
                assert all(x[i]<x[H+i] for i in range(H))
                a,w,c,_=numeric_pass(x,H);assert a==x and w==0 and c==H
                z=src['markerPosition'];rank=x[z];low=sum(1<<i for i,v in enumerate(x)if v<rank)
                assert z in tuple(eligible_markers(H,low))
                counts['translatedReflectedHeldHOrdinarySources']+=1
                if m<=2 and k==0:
                    colors=tuple(range(1,m*m+1));s=0
                    for order in permutations(colors):
                        a=x;alpha=0
                        for d in order:
                            a,_,_,row=numeric_pass(a,H+d);alpha+=row[rank]
                        s+=alpha;counts['harmonicActiveWordChecks']+=1
                    harmonic=sum((F(1,j)for j in range(1,m+1)),F(0))
                    assert F(s,factorial(m*m))==(harmonic-1 if reflect else harmonic+1)/2
        floor=held_pair_envelope_floor(H,m)
        assert floor['quadraticEndpointBudgetLower']==floor['sumMarginalEnvelopesLower']/4
        counts['allsizeHarmonicEnvelopeFormulaChecks']+=1

# Small supplied policy: legal SAME-GRAPH relabeling, not a real input orbit.
cert=json.loads(Path('scratch-root-held-pair-graph-policy-certificate.json').read_text())
H=cert['H'];nodes={n['mask']:n for n in cert['nodes']}
edges=[(i,H+i+d,d)for d in range(H)for i in range(H-d)]
def mask(x):return sum(1<<e for e,(i,j,_)in enumerate(edges)if x[i]>x[j])
def step(x,d):
    a,w,c,_=numeric_pass(x,H+d);assert c==H-d;return a,w
for m,node in nodes.items():
    x=tuple(node['source']);assert sorted(x)==list(range(2*H))
    assert all(x[i]<x[H+i]for i in range(H)) and mask(x)==m
    terms=[]
    for d in range(H):
        a,w=step(x,d);child=mask(a);assert child==node['children'][d] and child&~m==0
        if w:
            assert child<m and child!=m
            terms.append(w+(F(nodes[child]['value'])if child else 0))
        else:assert child==m
        counts['graphPolicyActualNumericTransitions']+=1
    assert F(node['value'])==sum(terms,F(0))/len(terms)
    counts['exactRelabelPolicyNodes']+=1
@lru_cache(None)
def actual(x):
    branches=[(a,w)for d in range(H)for a,w in[step(x,d)]if w]
    return sum((w+actual(a)for a,w in branches),F(0))/len(branches)if branches else F(0)
root=tuple(nodes[cert['root']]['source']);assert actual(root)==F(49,10)
assert F(nodes[cert['root']]['value'])==F(121,24)>H-1
# Independent ALL literal full words on this ONE input.
s=sum(fullword(root,order)[0]for order in permutations(range(H)))
assert F(s,factorial(H))==actual(root);counts['policyRootOrdinaryFullWords']=factorial(H)
assert actual.cache_info().currsize>0

assert held_pair_quadratic_budget(0,[0]*6,{},max_pairs=2)['status']=='UNKNOWN'
assert held_pair_quadratic_budget(0,[0]*6,{},max_cells=1)['status']=='UNKNOWN'
counts['resourceLimitUnknownChecks']=2
out=dict(section=459,counts=dict(counts),finiteHeldHActualMaxima=finite_max,
         graphPolicyLower='121/24',sameRootActualMean='49/10',
         principalTheorem='Nonnegative fixed quadratic ideal drift: sum_z max q_z <=4 paid endpoint budget; held-H harmonic fee witnesses force Omega(H log H) certificate budget',
         limits='No actual superlinear move lower; no proof that all held-H input FULL-word mean <=H-1 or O(H); no final schedule/asymptotic matching',notLeanVerified=True)
Path('scratch-root-held-pair-quadratic-budget-audit.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps(out))
