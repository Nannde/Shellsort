"""Independent raw finite locality and original-schedule transfer audit.

No frozen verifier drivers. Real smaller-key charges are compared to
cycle charges only inside the proved conductor margin; finite boundary
outputs are never identified with infinite restrictions for free.
Writes only441audit.
"""
from collections import Counter
from fractions import Fraction
from itertools import permutations
from math import comb
from pathlib import Path
from random import Random
import json

from scratch_root_anchored_rank_transfer import build_anchored_rank_transfer,certify_cycle_price
from scratch_root_rank_cycle_spatial_period import cycle_spatial_source,periodic_complete_pass
from scratch_root_period_independent_spectral_transfer import (
    finite_to_spectral_certificate,restrict_word_to_cofinite_holes)
from scratch_root_canonical_cofinite_suffix_optimizer import canonical_suffix_optimum

ROOT=Path(__file__).resolve().parent


def run(x,word):
    a=list(x);W=C=0;fees=Counter();stages=[]
    for g in word:
        w=0
        for i in range(g,len(a)):
            key=a[i];j=i
            while j>=g:
                C+=1
                if a[j-g]<key:break
                a[j]=a[j-g];j-=g;W+=1;w+=1;fees[key]+=1
            a[j]=key
        stages.append((tuple(a),w))
    return tuple(a),W,C,fees,stages


def held(x,gens):
    return all(x[i]<x[i+g] for g in gens for i in range(len(x)-g))


def value(window,i):
    p=len(window);a,r=divmod(i,p)
    return window[r]+p*a


def conductor(gens):
    S={0};r=0;n=1;q=min(gens)
    while r<q:
        if any(n-g in S for g in gens):S.add(n);r+=1
        else:r=0
        n+=1
    return n-q


def main():
    counts=Counter();rng=Random(441);rows=[]
    cases=[((2,3),(1,)),((3,4),(2,1)),((4,5),(3,2,1)),
           ((4,5),(7,6,3,1)),((4,5),(6,3,1)),((3,5,7),(4,2,1)),
           ((4,6,9),(5,3,2,1)),((5,6),(4,3,2,1))]
    for gens,word in cases:
        graph=build_anchored_rank_transfer(gens,word)
        cert=certify_cycle_price(graph);assert cert['status']=='exact'
        c=conductor(gens);t=len(word);margin=4*c*(t+1)
        adj={u:[] for u in range(len(graph['states']))};lookup={}
        for ei,(u,v,r,w) in enumerate(graph['edges']):adj[u].append(ei);lookup[(u,r)]=ei
        walks=[cert['cycleEdges']]
        # Vary source period by a much longer NONcritical closed walk.
        # The core margin must stay conductor/word based in every case.
        for reps in (1,3):
            u=0;raw=[0]*graph['q'];walk=[]
            for _ in range(37*reps):
                ei=rng.choice(adj[u]);walk.append(ei)
                u=graph['edges'][ei][1];raw[graph['edges'][ei][2]]+=1
            q=graph['q'];top=max(raw)
            for site in sorted(r+q*j for r in range(q) for j in range(raw[r],top)):
                ei=lookup[(u,site%q)];walk.append(ei);u=graph['edges'][ei][1]
            assert u==0;walks.append(walk)
        for walk in walks:
            src=cycle_spatial_source(graph,walk);window=src['window'];p=len(window)
            A0=sum(src['originalStartCounts']);lam=Fraction(src['cycleFee'],p)
            assert max(abs(window[i]-i) for i in range(p))<=c-1
            # Check the affine index/rank identity directly with all
            # possible inverse partners, which have span<c.
            for i in range(p):
                right=sum(value(window,j)<window[i] for j in range(i+1,i+c))
                left=sum(value(window,j)>window[i] for j in range(i-c+1,i))
                assert window[i]-i==right-left
                counts['periodIndependentAffineIndexEnvelopeChecks']+=1
            keyfees=[graph['edges'][ei][3] for ei in walk]
            for n in (2*margin+1,2*margin+17,4*margin+3):
                core=n-2*margin;sumcore=0;totals=[]
                for phase in range(p):
                    # Raw value shift maintains the SAME i±c envelope.
                    raw=tuple(value(window,i+phase)-phase for i in range(n))
                    out,W,C,fees,stages=run(raw,word)
                    assert held(raw,gens)
                    assert all(abs(raw[i]-i)<=c for i in range(n))
                    contribution=0
                    for i in range(margin,n-margin):
                        k=(raw[i]+phase-A0)%p
                        expected=keyfees[k]
                        assert fees[raw[i]]==expected
                        contribution+=fees[raw[i]]
                        counts['literalWholeWordProtectedOriginalKeyFees']+=1
                    assert contribution<=W
                    sumcore+=contribution;totals.append(W)
                    periodic=window
                    for j,((finite,w),g) in enumerate(zip(stages,word),1):
                        periodic,_=periodic_complete_pass(periodic,g)
                        B=4*c*j
                        assert all(abs(finite[i]-i)<=c for i in range(n))
                        for i in range(B,n-B):
                            assert finite[i]==value(periodic,i+phase)-phase
                            counts['literalConductorProtectedCheckpointSites']+=1
                    counts['actualFinitePhaseWordHistories']+=1
                assert Fraction(sumcore,p)==core*lam
                assert max(totals)>=core*lam
                transfer=finite_to_spectral_certificate(c,n,t,max(totals))
                assert transfer['status']=='conditional_certificate'
                # max(totals) is a lower bound on the ALL-input budget,
                # not silently promoted to a proved caller budget.
                assert transfer['movePriceUpper']>=lam
                counts['exactPhaseAverageCoreDensityIdentities']+=1
            rows.append(dict(generators=gens,word=word,conductor=c,
                             sourcePeriod=p,primitivePeriod=src['primitivePeriod'],
                             margin=margin,density=str(lam)))
    # ORIGINAL finite optimization, independently exhaustive at small N.
    # Canonical normal form justified by retention: ordered distinct
    # subsets of2..N-1 followed by1 covers every original schedule optimum.
    global_opt=[]
    for N in range(2,7):
        inputs=list(permutations(range(N)));other=tuple(range(2,N))
        words=[pi+(1,) for k in range(len(other)+1) for pi in permutations(other,k)]
        bestW=bestC=None
        for word in words:
            maxW=maxC=0
            for x in inputs:
                y,W,C,_,_=run(x,word)
                assert y==tuple(range(N))
                maxW=max(maxW,W);maxC=max(maxC,C)
                counts['independentOriginalInputScheduleHistories']+=1
            if bestW is None or maxW<bestW:bestW=maxW;wW=word
            if bestC is None or maxC<bestC:bestC=maxC;wC=word
            counts['completeOriginalCanonicalSortingWords']+=1
        global_opt.append(dict(N=N,worstMoves=bestW,worstComparisons=bestC,
                               moveWord=wW,comparisonWord=wC))
        # Restrict actual ORIGINAL optimum to retained classes at THIS
        # size; deletion is pointwise inert only in that smaller class.
        for gens in ((2,3),(3,4),(4,5)):
            for word in (wW,wC):
                restricted=restrict_word_to_cofinite_holes(gens,word)
                for x in inputs:
                    if not held(x,gens):continue
                    y,W,C,_,_=run(x,word)
                    z,w,c,_,_=run(x,restricted['word'])
                    assert y==z and W==w
                    assert C==c+sum(max(0,N-g) for g in restricted['deleted'])
                    counts['sameInputOriginalToRetainedCanonicalDeletions']+=1
    # Forward original-size comparison bound checked on ALL original
    # inputs for EVERY fixed-image canonical word, not just its optimizer.
    for q in (2,3,4):
        opt=canonical_suffix_optimum((q,q+1));assert opt['status']=='exact'
        gopt=next(row for row in global_opt if row['N']==q)
        assert Fraction(gopt['worstMoves'],q)<=Fraction(opt['minimumMovePrice'])
        assert Fraction(gopt['worstComparisons'],q)<=Fraction(opt['minimumComparisonPrice'])
        for row in opt['rows']:
            rho=Fraction(row['movePrice']);word=tuple(g for g in row['word'] if g<q)
            for x in permutations(range(q)):
                y,W,C,_,_=run(x,word)
                assert y==tuple(range(q)) and W<=q*rho
                assert C<=q*(rho+len(row['word']))
                counts['allOriginalSizeForwardSpectralWordBounds']+=1
    # Exact reverse move certificate size and comparison short-word
    # arithmetic, including enormous q without enumerating any rank graph.
    for q in list(range(2,301))+[10**3,10**6,10**12]:
        c=q*(q-1);n=16*c*c;holecount=c//2
        assert n>=16*c*(holecount+1)
        out=finite_to_spectral_certificate(c,n,holecount,n*(n-1)//2)
        assert out['status']=='conditional_certificate' and out['coreLength']>=n//2
        counts['allParameterReverseWindowAndPassCountChecks']+=1
    for c,n,t in ((2,32,2),(6,100,2),(12,480,4)):
        out=finite_to_spectral_certificate(c,n,t,1000)
        assert out['status']=='UNKNOWN' and 'movePriceUpper' not in out
        counts['insufficientCoreReturnsUnknown']+=1
    audit=dict(section=441,leanVerified=False,
               scope='Period-independent finite certificate transfer and polynomial-scale equivalence; no finite tests claimed to prove unknown all-input budgets',
               reusedTheorems=['301 actual finite envelope locality','430/431 cofinite spectral minimax','439 periodic critical completeness','432 global block lower bridge'],
               counts=dict(counts),sourceLocalityExamples=rows,independentSmallGlobalOptima=global_opt)
    (ROOT/'scratch-root-period-independent-global-spectral-transfer-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(dict(section=441,counts=dict(counts)),ensure_ascii=False))


if __name__=='__main__':main()
