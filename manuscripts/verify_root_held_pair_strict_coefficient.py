"""NEW461 verifier; writes NEW certificate/audit, freeze after registration.

All-node marked Bellman certificate + independent full numeric-array DAG.
Exact allsize copy/lift claims use analytic invariants, not sample inference.
"""
from pathlib import Path
from fractions import Fraction as F
from itertools import permutations
from random import Random
from collections import Counter
from tempfile import TemporaryDirectory
import json,subprocess
from scratch_root_held_pair_strict_coefficient import (
    BASE16,BASE_MEAN,COEFFICIENT,EPSILON,same_color_blocks,
    strict_coefficient_benchmark,arbitrary_macro_to_held_pair,marked_profile_certificate)
from scratch_root_coupled_greedy_matching_rank_credit import expected_rank_credit

ROOT=Path(__file__).resolve().parent;counts=Counter()
cert=marked_profile_certificate(BASE16)
assert cert['status']=='exact_fixed_input_marked_certificate'and F(cert['mean'])==BASE_MEAN>16
H=16;scale=cert['scale'];nodes={(low,z):v for low,z,v in cert['nodes']}
assert len(nodes)==len(cert['nodes'])
def mass(low,up,H):
    m=(1<<H)-1
    return 2*H-(low&m).bit_count()-(up&m).bit_count()+(low>>H).bit_count()+(up>>H).bit_count()
for (low,z),v in nodes.items():
    up=low|1<<z;assert not(low>>z&1)
    assert not((low>>H)&~(low&((1<<H)-1)))
    assert not((up>>H)&~(up&((1<<H)-1)))
    total=active=0
    for d in range(H):
        # Literal per-gate checker, not the certificate builder's bit formula.
        lo2=low;up2=up;credit=0
        for i in range(H-d):
            j=H+i+d
            s=bool(lo2>>j&1)and not(lo2>>i&1)
            t=bool(up2>>j&1)and not(up2>>i&1)
            credit+=int(s and not t)
            if s:lo2^=1<<i|1<<j
            if t:up2^=1<<i|1<<j
        if lo2==low and up2==up:continue
        assert mass(lo2,up2,H)<mass(low,up,H)
        mark=lo2^up2;assert mark and not(mark&(mark-1))and not(lo2&~up2)
        child=(lo2,mark.bit_length()-1);assert child in nodes and credit<=1
        total+=credit*scale+nodes[child];active+=1
        counts['literalAllNodeMarkedTransitions']+=1
    assert v*active==total if active else v==0
    counts['allNodeMarkedBellmanEquations']+=1
low=0;rootSum=0;separateStates=0
for rank,(rLow,z,v)in enumerate(cert['rankRoots']):
    assert rLow==low and BASE16[z]==rank and nodes[low,z]==v
    r=expected_rank_credit(H,low,z,max_states=100000,timeout_seconds=20)
    assert r['status']=='exact'and F(r['expectedLargerRankCredit'])==F(v,scale)
    separateStates+=r['memoStates'];rootSum+=v;low|=1<<z;counts['independentFrozen392RankRoots']+=1
assert F(rootSum,scale)==BASE_MEAN
counts['independentFrozen392States']=separateStates

# Independent C++ ordinary-array DAG with no LOW/marked/ideal representation.
with TemporaryDirectory(prefix='shellsort461-')as temp:
    inp=Path(temp)/'profile.txt';inp.write_text('16 '+' '.join(map(str,BASE16))+'\n')
    p=subprocess.run([str(ROOT/'scratch-root-held-pair-numeric-profile-reference.exe'),str(inp)],capture_output=True,text=True,timeout=50)
    assert p.returncode==0,p.stderr
    numeric=json.loads(p.stdout);assert numeric['status']=='exact_actual_profile'
    assert F(numeric['numerator'],numeric['denominator'])==BASE_MEAN
    assert numeric['states']==1872630 and numeric['transitions']==2515654
counts['independentWholeNumericStates']=numeric['states'];counts['independentWholeNumericTransitions']=numeric['transitions']

def actual_pass(x,g):
    a=list(x);W=C=0
    for i in range(g,len(a)):
        key=a[i];j=i
        while j>=g:
            C+=1
            if a[j-g]<=key:break
            a[j]=a[j-g];j-=g;W+=1
        a[j]=key
    return tuple(a),W,C
def word(x,H,offsets):
    a=x;W=C=0
    for d in offsets:
        a,w,c=actual_pass(a,H+d);W+=w;C+=c
    return a,W,C

rng=Random(461)
# Real whole-history stitching, long chains/padding, all older orders/payments.
for H in (16,17,31,32,47,48,64):
    for extra in (0,1,17,2*H+3):
        N=2*H+extra;s=same_color_blocks(H,N);x=s['input'];k=H//16
        assert all(x[i]<x[i+H]for i in range(N-H))
        a=x
        for g in range(N-1,2*H-1,-1):
            a,w,c=actual_pass(a,g);assert a==x and w==0 and c==N-g
            counts['actuallyExecutedOlderZeroPasses']+=1;counts['paidOlderComparisons']+=c
        before=same_color_blocks(H,N,first_H_preimage=True)['input']
        a,w,c=actual_pass(before,H);assert a==x and w==H and c==N-H
        counts['paidActualFirstHPrefixes']+=1
        for trial in range(10):
            offsets=list(range(H));rng.shuffle(offsets)
            if trial==0:offsets+=offsets[:4] # repetition/zero retained gates also literal
            parent=x;base=BASE16;pw=bw=pc=0
            for d in offsets:
                parent,w,c=actual_pass(parent,H+d);pw+=w;pc+=c
                if d<16:base,u,_=actual_pass(base,16+d);bw+=u
                assert pw==k*bw and c==N-H-d
                assert all(parent[i]<parent[i+H]for i in range(N-H))
                counts['sameHistoryParentBasePrefixChecks']+=1
            assert pc==sum(N-H-d for d in offsets)
            counts['actualStitchedFullWords']+=1
        b=strict_coefficient_benchmark(H,N)
        assert b['constructedHeldMean']==k*BASE_MEAN and b['constructedPaidFirstHMean']==H+k*BASE_MEAN
        assert k*BASE_MEAN>=b['heldAsymptoticLower']
        counts['allsizeBenchmarkFormulaCases']+=1

# Arbitrary macro -> actual held-H lift, literal same parent word restriction.
for m in range(1,7):
    for case in range(18):
        raw=list(range(2*m));rng.shuffle(raw);base=tuple(raw)
        lift=arbitrary_macro_to_held_pair(base);H=2*m;parent=lift['input']
        a,w,c=actual_pass(parent,H);assert a==parent and w==0 and c==H
        offsets=list(range(H));rng.shuffle(offsets)
        if case%3==0:offsets+=offsets[:3]
        pw=bw=0;b=base;p=parent
        for d in offsets:
            p,w,c=actual_pass(p,H+d);pw+=w
            if d%2:b,u,_=actual_pass(b,m+d//2);bw+=u
            assert pw==bw
            for i in range(m):assert p[2*i]==m+b[i]and p[H+2*i+1]==m+b[m+i]
            counts['arbitraryMacroLiftActualPrefixes']+=1
        counts['arbitraryMacroLiftOrdinaryInputs']+=1

# Exact all-word law on small unrelated bases, not an extrapolated asymptotic.
for base in ((1,0),(3,1,2,0),(5,2,4,0,3,1)):
    m=len(base)//2;lift=arbitrary_macro_to_held_pair(base);H=2*m;total=0
    for offsets in permutations(range(H)):
        projected=tuple(d//2 for d in offsets if d%2)
        assert word(lift['input'],H,offsets)[1]==word(base,m,projected)[1]
        counts['liftAllParentFullWords']+=1
for H in range(1,1001):
    b=strict_coefficient_benchmark(H);assert b['coefficient']==1+EPSILON
    assert b['constructedHeldMean']==H//16*BASE_MEAN
    if H%16==0:assert b['constructedHeldMean']>H
    counts['scalarAllsizeCoefficientChecks']+=1
for order in (tuple(range(16)),tuple(range(15,-1,-1))):
    _,w,c=word(BASE16,16,order);assert c==136
    if order[0]==15:assert w==12<16
    counts['deterministicWordCalibrationChecks']+=1
assert same_color_blocks(16,max_sites=1)['status']=='UNKNOWN'
assert arbitrary_macro_to_held_pair((1,0),max_sites=1)['status']=='UNKNOWN'
assert marked_profile_certificate(BASE16,max_states=0)['status']=='UNKNOWN'
counts['unknownNoValueChecks']=3
cert['independentNumericReport']=numeric
Path('scratch-root-held-pair-strict-coefficient-certificate.json').write_text(json.dumps(cert,indent=2),encoding='utf-8')
audit=dict(section=461,counts=dict(counts),baseMean=str(BASE_MEAN),coefficient=str(COEFFICIENT),epsilon=str(EPSILON),
           strictHeldBound='A_H >= (1+epsilon)H - BASE_MEAN; A_16k >= (1+epsilon)16k',
           strictPaidFirstHBound='>= (2+epsilon)H - BASE_MEAN',
           linearGate='OPEN',notLeanVerified=True,
           scope='Specific random WORD-law benchmark, not every deterministic schedule lower; FULL random macro moves linear gate unchanged')
Path('scratch-root-held-pair-strict-coefficient-audit.json').write_text(json.dumps(audit,indent=2),encoding='utf-8')
print(json.dumps(audit))
