"""NEW462 verifier: writes new lab/audit. Freeze after registration.

No old mutating drivers. Literal ordinary arrays independently check
source class, all-prefix risk, actual chosen word, scans and paid history.
"""
from pathlib import Path
from fractions import Fraction as F
from itertools import permutations
from math import factorial
from collections import Counter
from random import Random
import json
from scratch_root_arithmetic_atom_rational_controller import (
    arithmetic_atoms,arithmetic_D_input,source_cost,rational_common_atom_word)
from scratch_root_held_pair_strict_coefficient import BASE_MEAN

counts=Counter();rng=Random(462)
def numeric_pass(x,g):
    a=list(x);W=C=0
    for i in range(g,len(a)):
        key=a[i];j=i
        while j>=g:
            C+=1
            if a[j-g]<=key:break
            a[j]=a[j-g];j-=g;W+=1
        a[j]=key
    return tuple(a),W,C
def D(m):return tuple(range(2*m-1,0,-2))+tuple(range(2*m-2,-1,-2))
def unpack(r):return F(int(r['numeratorHex'],16),int(r['denominatorHex'],16))
def active_data(x,H,q):
    active=[]
    for c in range(H):
        fee=sum(x[i]>x[H+i+c]for i in range(H-c))
        if fee:active.append((c,fee))
    K=len(active)
    if not K:return 0,0
    s=active[0][0]
    assert active==[(s+q*d,K-d)for d in range(K)]
    return s,K

# Integer full-word distributions, independent from rational controller tables.
distributions=[Counter({0:1})]
for K in range(1,33):
    row=Counter()
    for d in range(K):
        J=max(K-2*d-1,2*d-K,0);mult=factorial(K-1)//factorial(J)
        for w,ways in distributions[J].items():row[w+K-d]+=mult*ways
    assert sum(row.values())==factorial(K)
    distributions.append(row);counts['integerSourceDistributionRecurrences']+=1
for K in range(1,8):
    actual=Counter()
    for word in permutations(range(K)):
        a=D(K);W=0
        for d in word:a,w,_=numeric_pass(a,K+d);W+=w
        actual[W]+=1;counts['literalSourceAllWords']+=1
    assert actual==distributions[K]
evals={}
def mgf(m,K):
    if(m,K)not in evals:
        z=F(2*m+1,2*m)
        evals[m,K]=sum((ways*z**w for w,ways in distributions[K].items()),F(0))/factorial(K)
        assert evals[m,K]<=8
        counts['independentExactDistributionMgfValues']+=1
    return evals[m,K]
for m in range(1,33):
    for K in range(m+1):mgf(m,K)
# Rational elementary bounds used by the ALL-t analytic exponential proof.
assert F(33,20)<F(5,3)and F(67,16)>4 and F(5,3)+F(1,4)<2
assert F(87,32)**2<8;counts['rationalExponentialChordEndpoints']=4

reports=[]
for H in (*range(1,17),24):
    report=rational_common_atom_word(H)
    assert report['status']=='certified_common_atom_word'
    word=tuple(report['offsets']);assert sorted(word)==list(range(H))
    # Independent geometry enumeration, singleton canonicalization.
    atoms=[(a,1,1)for a in range(H)]
    for a in range(H):
        for q in range(1,H):
            m=2
            while a+q*(m-1)<H:atoms.append((a,q,m));m+=1
    assert len(atoms)==len(set(atoms))==report['atomCount']
    expected=H+sum(H-q*t for q in range(1,H)for t in range(1,(H-1)//q+1))
    assert len(atoms)==expected
    costs={(r['start'],r['stride'],r['width']):r['moves']for r in report['atomCosts']}
    assert set(costs)==set(atoms)
    initial=sum((mgf(m,m)for a,q,m in atoms),F(0))
    assert unpack(report['initialRisk'])==initial<=8*len(atoms)
    # Independent actual numeric states, inferred residual active-color geometry.
    state={atom:[arithmetic_D_input(H,*atom)['input'],0]for atom in atoms}
    previous=initial;remaining=set(range(H))
    for step,c in enumerate(word):
        totalBefore=F(0);deltas={j:F(0)for j in remaining}
        for atom,(x,paid)in state.items():
            a,q,m=atom;z=F(2*m+1,2*m);s,K=active_data(x,H,q)
            mult=z**paid;price=mult*mgf(m,K);totalBefore+=price
            for d in range(K):
                j=s+q*d;assert j in remaining
                nxt,w,cmp=numeric_pass(x,H+j);assert w==K-d and cmp==H-j
                J=max(K-2*d-1,2*d-K,0)
                if H<=8:assert active_data(nxt,H,q)[1]==J
                deltas[j]+=mult*(z**w*mgf(m,J)-mgf(m,K))
                counts['independentAllCandidateNumericRiskEdges']+=1
            nxt,w,cmp=numeric_pass(x,H+c);assert cmp==H-c
            state[atom]=[nxt,paid+w]
            direct=source_cost(H,a,q,m,word[:step+1])
            assert direct['actualMoves']==paid+w
            assert active_data(nxt,H,q)[1]==direct['residualWidth']
            counts['literalAllAtomChosenWordPrefixes']+=1
        assert totalBefore==previous and sum(deltas.values(),F(0))==0
        chosen=min(remaining,key=lambda j:(deltas[j],j));assert c==chosen and deltas[c]<=0
        after=totalBefore+deltas[c]
        assert unpack(report['trace'][step]['before'])==previous
        assert unpack(report['trace'][step]['after'])==after
        previous=after;remaining.remove(c);counts['independentGreedyRiskChoiceCertificates']+=1
    final=F(0)
    for atom,(x,paid)in state.items():
        a,q,m=atom;assert paid==costs[atom]and active_data(x,H,q)[1]==0
        r=F(2*m+1,2*m)**paid
        assert r<=initial<=8*len(atoms);final+=r
        counts['literalAllAtomFinalRiskCaps']+=1
    assert final==unpack(report['finalRisk'])==previous<=initial
    counts['completeConstructedWords']+=1
    reports.append(report)

# General-start AP embedding includes extra available u>v gates, truly inert.
for H in (6,10,16,24):
    atoms=arithmetic_atoms(H)['atoms'];word=reports[H-1 if H<=16 else -1]['offsets']
    for atom in rng.sample(list(atoms),min(20,len(atoms))):
        a,q,m=atom;shift=H-1-a-q*(m-1);N=5*H+3
        src=arithmetic_D_input(H,a,q,m,translation=shift,N=N)['input']
        if a>0:assert all(src[i]<src[i+H]for i in range(N-H))
        x=src
        for g in range(N-1,2*H-1,-1):
            nxt,w,c=numeric_pass(x,g);assert nxt==x and w==0 and c==N-g
            counts['genuineOlderZeroPasses']+=1;counts['paidOlderComparisons']+=c
        W=C=0
        for d in word:x,w,c=numeric_pass(x,H+d);W+=w;C+=c
        assert W==source_cost(H,a,q,m,word)['actualMoves']
        assert C==H*N-H*(3*H-1)//2
        counts['translatedLongChainPaidHistories']+=1

# Compatible components share ONE global word, not independent words.
H=24;units=[arithmetic_D_input(12,1,2,5)['input'],arithmetic_D_input(12,2,3,4)['input']]
x=tuple(list(units[0][:12])+[24+v for v in units[1][:12]]+list(units[0][12:])+[24+v for v in units[1][12:]])
local=units[:];parent=x;total=0;localPaid=[0,0]
for d in reports[-1]['offsets']:
    parent,w,c=numeric_pass(parent,H+d);total+=w
    for j in range(2):local[j],u,_=numeric_pass(local[j],12+d);localPaid[j]+=u
    assert total==sum(localPaid);counts['sharedWordCompatibleComponentPrefixes']+=1

# Every singleton is indispensable if this full family is to be closed.
for H in range(1,17):
    for c in range(H):
        x=arithmetic_D_input(H,c,1,1)['input'];a=x
        for d in range(H):
            if d==c:continue
            a,w,_=numeric_pass(a,H+d);assert a==x and w==0
        assert x[0]>x[H+c];counts['omittedSingletonRealFixedPoints']+=1
assert BASE_MEAN>16 # proves this D-component class does NOT contain every input.
counts['strictDomainCounterexampleChecks']=1
for H in range(1,401):
    M=H+sum(H*((H-1)//q)-q*((H-1)//q)*(((H-1)//q)+1)//2 for q in range(1,H))
    harmonic=sum((F(1,j)for j in range(1,H)),F(0))
    assert M<=H+H*(H-1)*harmonic
    counts['arithmeticFamilyCountBounds']+=1
for r in (arithmetic_atoms(10,max_atoms=1),rational_common_atom_word(8,max_updates=0),rational_common_atom_word(8,timeout_seconds=1e-12),arithmetic_D_input(4,0,1,2,max_sites=1)):
    assert r['status']=='UNKNOWN'and not any(k in r for k in('offsets','atomCosts','initialRisk','input'))
counts['unknownWithoutWordRiskOrInputChecks']=4
Path('scratch-root-arithmetic-atom-rational-controller-lab.json').write_text(json.dumps(dict(section=462,reports=reports),indent=2),encoding='utf-8')
audit=dict(section=462,counts=dict(counts),provedScope='ALL isolated nonnegative-start arithmetic D_m atoms, ONE deterministic input-independent FULL band word, W<=3m ln(8 M_H); compatible disjoint components sum honestly',
           notProved='Arbitrary numeric divisor atoms, all-input macro bound, efficient scans or final optimal Shellsort schedule',
           allsizeMethod='Uniform normalized exponential bound + exact rational conditional expectations over polynomial family',notLeanVerified=True)
Path('scratch-root-arithmetic-atom-rational-controller-audit.json').write_text(json.dumps(audit,indent=2),encoding='utf-8')
print(json.dumps(audit))
