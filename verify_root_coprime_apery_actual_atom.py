"""New466 independent literal verifier. Writes only its NEW audit.

No old registered verifier/constructor imported. Freeze after registration.
"""
from pathlib import Path
from fractions import Fraction as F
from math import gcd
from random import Random
from collections import Counter
import json
from scratch_root_coprime_apery_actual_atom import coprime_hole_data,coprime_actual_atom_source,coprime_prefix_escape_source

count=Counter();rng=Random(466)

def insertion(x,g):
    a=list(x);W=C=0
    for i in range(g,len(a)):
        v=a[i];j=i
        while j>=g:
            C+=1
            if a[j-g]<v:break
            a[j]=a[j-g];j-=g;W+=1
        a[j]=v
    return tuple(a),W,C

def held(x,g):return all(x[i]<x[i+g]for i in range(max(0,len(x)-g)))

def reachable(p,r,limit):
    a=[False]*(limit+1);a[0]=True
    for i in range(1,limit+1):a[i]=(i>=p and a[i-p])or(i>=r and a[i-r])
    return a

# Independent positive-sum DP and literal raw-key inversions, all phases.
for p in range(2,15):
    for r in range(p+1,32):
        if gcd(p,r)!=1:continue
        c=(p-1)*(r-1);admit=reachable(p,r,2*p*r)
        holes=tuple(i for i in range(1,len(admit))if not admit[i])
        inv=pow(r,-1,p)
        for g in range(1,min(c,2*p)+1):
            d=coprime_hole_data(p,r,g)
            assert d['holes']==holes
            assert d['targetHoles']==tuple(h for h in holes if h%g==0)
            assert d['conductor']==c and d['genus']==c//2
            count['independentSemigroupAndTargetDensityCases']+=1
        # Every physical distance, including the held conductor tail.
        for h in range(1,2*p*r):
            observed=0
            for phase in range(p):
                i=phase;j=phase+h
                a=i-(r-1)*((i*inv)%p);b=j-(r-1)*((j*inv)%p)
                observed+=a>b
                assert a!=b
                assert ((a>b)==(h in holes and (phase*inv)%p<p-(h*inv)%p))
                count['literalAffineDistancePhaseTests']+=1
            expected=0 if admit[h]else p-(h*inv)%p
            assert observed==expected
        for phase in range(p):
            raw=tuple(i-(r-1)*((i*inv)%p)for i in range(phase,phase+3*p*r))
            assert len(set(raw))==len(raw)and held(raw,p)and held(raw,r)
            count['literalDistinctAndHeldAffineWindows']+=1

# Arithmetic lower bounds include large coprime parameters, exact rationals.
for p in range(2,71):
    for r in range(p+1,p+24):
        if gcd(p,r)!=1:continue
        for g in sorted({1,max(1,p//8),max(1,p//2),p-1,p,p+1}):
            d=coprime_hole_data(p,r,g)
            rho=d['affineDensity'];G=d['quotientGenus']
            assert rho<=G
            if g==1:assert rho>=F(G,6)
            if 2*g<=p and 8*g<=r:assert rho>=F(p*r,16*g)>=F(G,16)
            count['exactRationalAllParameterLowerChecks']+=1

# Complete ordinary arrays, arbitrary residue mismatch, odd lengths/tails.
for p in range(2,10):
    for r in range(p+1,p+9):
        if gcd(p,r)!=1:continue
        for g in sorted({1,2,max(1,p//2),p-1,p+1}):
            if reachable(p,r,g)[g]:continue
            H=2*p*r+(p+r)%4;N=2*H+(p+g)%7
            other=tuple(a for a in range(1,H)if a!=g and reachable(p,r,a)[a])
            # Admission is checked against DP, not the oracle's inverse formula.
            xdata=coprime_actual_atom_source(N,H,p,r,g,other_small_gaps=other)
            assert xdata['status']=='exact_coprime_actual_atom_source'
            x=xdata['input'];assert sorted(x)==list(range(N))
            assert held(x,p)and held(x,r)and all(held(x,a)for a in other)
            assert all(held(x,a)for a in range(H,N))
            y,W,C=insertion(x,g);assert W==xdata['exactTargetMoves']
            assert W<=xdata['safeConditionalMoveUpper']
            assert W>=xdata['actualMoveLower']
            count['literalFullOrdinarySourcesAndFirstPasses']+=1
            # All p phases, independent literal inversion-pair count.
            inv=pow(r,-1,p);phaseFees=[]
            for phase in range(p):
                raw=tuple(i+phase-(r-1)*(((i+phase)*inv)%p)for i in range(H))
                fee=sum(raw[i]>raw[j]for i in range(H)for j in range(i+g,H,g))
                phaseFees.append(fee)
                count['independentAllPhaseFiniteInversionCounts']+=1
            assert tuple(phaseFees)==xdata['phaseFees']
            assert F(sum(phaseFees),p)==xdata['phaseAverageFee']
            # Actual word depends only on gap set, with genuine zero-move scans.
            chosen=list(other[::max(1,len(other)//5)])+[H,N-1]
            word=chosen+[g,g]+chosen[:3];rng.shuffle(word)
            a=x;totalW=totalC=0;seen=False
            for h in word:
                a,w,cc=insertion(a,h);totalW+=w;totalC+=cc
                if h==g and not seen:assert w==W;seen=True
                else:assert w==0 and cc==N-h
                count['actualArbitraryInterleavedWholeWordPasses']+=1
            assert totalW==W
            assert totalC==C+(word.count(g)-1)*(N-g)+sum(N-h for h in word if h!=g)
            if g==1:assert a==tuple(range(N))
            else:
                a,extra,cc=insertion(a,1)
                assert a==tuple(range(N))and totalW+extra>=xdata['actualMoveLower']
                count['ActualPaidSortingSuffixExtensions']+=1
            count['sameSourceWholeWordIsolations']+=1

# Gcd-robust support:465 cannot isolate ANY target, this source still pays1.
for p,r in((5,7),(8,9),(11,13),(17,19),(23,29)):
    H=2*p*r+1;N=3*H+5
    d=coprime_actual_atom_source(N,H,p,r,1,other_small_gaps=(p,r,p+r))
    assert d['status']=='exact_coprime_actual_atom_source'
    support=(1,p,r)
    for target in support:
        others=[a for a in support if a!=target]
        assert target%gcd(*others)==0
    word=(N-1,p,1,r,H,1,p+r,p)
    a=d['input'];W=C=0
    for g in word:a,u,v=insertion(a,g);W+=u;C+=v
    assert a==tuple(range(N))and W==d['exactTargetMoves']>=F(N*(p-1)*(r-1),48)
    count['gcdRobustCompleteSortingWordWitnesses']+=1

# Do NOT promote this particular source to a universal genus attainer.
for p in range(3,50):
    r=p+1;g=p*r-p-r;d=coprime_hole_data(p,r,g)
    assert d['targetHoles']==(g,)and d['affineDensity']==F(1,p)
    count['highHoleNonuniformWeightBoundaryCases']+=1

# Genuine prefix before first external gap, arbitrary ACTIVE later passes.
for p,r in((3,5),(5,7),(8,9),(11,13),(17,19)):
    for g in(1,2,p-1):
        if reachable(p,r,g)[g]:continue
        N=8*p*r+3
        for repeat in range(3):
            prefix=[p,r,p+r,2*p,2*r];rng.shuffle(prefix)
            suffix=[rng.randrange(1,N)for _ in range(5)]+[2,3,1]
            word=tuple(prefix+[g]+suffix)
            d=coprime_prefix_escape_source(N,p,r,word)
            assert d['status']=='actual_first_escape_whole_word_lower'and d['escapeIndex']==len(prefix)
            a=d['input'];W=C=0
            for j,h in enumerate(word):
                a,u,v=insertion(a,h);W+=u;C+=v
                if j<len(prefix):assert u==0 and v==N-h
                if j==len(prefix):assert u==d['exactTargetMoves']
                count['actualFirstEscapeWholeHistoryPasses']+=1
            assert a==tuple(range(N))and W>=d['wholeWordMoveLower']and C>=d['wholeWordComparisonLower']
            if 2*g<=p and 8*g<=r:assert W>=F(N*p*r,64*g)
            count['actualFirstEscapeArbitrarySuffixSortingWords']+=1

for kwargs in(dict(max_sites=1),dict(max_holes=1),dict(max_work=1)):
    d=coprime_actual_atom_source(300,150,5,7,1,**kwargs)
    assert d['status']=='UNKNOWN'and not any(k in d for k in('input','exactTargetMoves','actualMoveLower'))
    count['honestUnknownWithoutCostOrSource']+=1
d=coprime_actual_atom_source(300,150,5,7,1,other_small_gaps=(2,))
assert d['status']=='NO_SEMIGROUP_CERTIFICATE'
d=coprime_actual_atom_source(300,150,5,7,5)
assert d['status']=='NO_SEMIGROUP_CERTIFICATE'
count['honestCertificateAbsences']=2
d=coprime_actual_atom_source(60,30,5,7,1)
assert d['status']=='UNKNOWN'and 'input'not in d
count['honestUnknownWithoutCostOrSource']+=1
assert coprime_prefix_escape_source(100,5,7,(5,7,12))['status']=='NO_ESCAPE_CERTIFICATE'
assert coprime_prefix_escape_source(100,5,7,(5,7,1))['status']=='UNKNOWN'
count['prefixCertificateAbsenceAndMarginChecks']=2

result=dict(section=466,counts=dict(count),status='all_checks_passed',
            proofBoundary='Analytic affine/Apéry counting gives all-size proof; samples do not prove global optimum. Arbitrary other small semigroup-external gaps block this certificate. New not Lean verified.')
Path('scratch-root-coprime-apery-actual-atom-audit.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(result,ensure_ascii=False))
