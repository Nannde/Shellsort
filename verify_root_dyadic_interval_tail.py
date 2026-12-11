"""Independent ordinary insertion audit for the fixed dyadic-priority tail.

Writes453 audit only. ALL-H proof is the dyadic interval argument and
literal residue embedding, not finite diagnostics. No old verifier run.
"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import permutations
from random import Random
from pathlib import Path
import json
from scratch_root_dyadic_interval_tail import (
    dyadic_priority_offsets,translated_child_cost,isolated_translated_child_input,
    ascending_residue_atom_input,random_prefix_then_dyadic_on_D,
    random_prefix_then_dyadic_on_atom,residue_atom_embed)

ROOT=Path(__file__).resolve().parent
counts=Counter()

def standard(values,word):
    a=list(values);W=C=0;log=[]
    for g in word:
        for i in range(g,len(a)):
            key=a[i];j=i
            while j>=g:
                C+=1
                if a[j-g]<=key:break
                log.append((g,j-g,j,a[j-g],key));a[j]=a[j-g];j-=g;W+=1
            a[j]=key
    return tuple(a),W,C,tuple(log)

def valuation(n):
    s=0
    while n%2==0:n//=2;s+=1
    return s

def reference_word(H):return tuple(sorted(range(H),key=lambda d:(-valuation(d+1),d)))

def D(H):return tuple(range(2*H-1,0,-2))+tuple(range(2*H-2,-1,-2))

def active_offsets(x,H):
    return {j-i for i in range(H) for j in range(i,H) if x[i]>x[H+j]}

def lift(x,k):
    h=len(x)//2
    return tuple(2*h*b+x[i] for b in range(k) for i in range(h))+tuple(2*h*b+x[h+i] for b in range(k) for i in range(h))

def main():
    rng=Random(453);reports=[]
    # Independent priority sorting, and actual embedded translated
    # components for EVERY interval at these H, with all gates paid.
    for H in range(1,29):
        word=reference_word(H);assert word==dyadic_priority_offsets(H)['offsets']
        for start in range(H):
            for K in range(1,H-start+1):
                x=isolated_translated_child_input(H,start,K)
                assert sorted(x)==list(range(2*H))
                assert active_offsets(x,H)==set(range(start,start+K))
                actual,W,C,log=standard(x,tuple(H+d for d in word))
                assert not active_offsets(actual,H)
                cert=translated_child_cost(H,start,K)
                assert W==cert['actualMoves'] and W<=3*K-2 and C==H*(H+1)//2
                a=x;previous_power=None;previous_color=None;initialK=K
                for c in word:
                    active=active_offsets(a,H)
                    out,fee,cc,_=standard(a,(H+c,))
                    if fee:
                        assert active==set(range(min(active),max(active)+1))
                        p=c+1;h=p&-p
                        assert max(active)-c<h and c-min(active)<h and fee<=h
                        if previous_power is not None:
                            assert h<previous_power and h<=abs(c-previous_color)<=initialK-1
                        previous_power=h;previous_color=c
                        counts['literalEffectivePivotPowerAndGeometricFeeChecks']+=1
                    a=out
                    counts['literalTranslatedComponentAllPassCheckpoints']+=1
                assert a==actual
                counts['allTranslatedColorIntervalOrdinaryInputs']+=1
    # Each individual color is independently necessary on this restricted
    # class: one actual D1 gate, all OTHER colors are genuine no-ops.
    for H in range(1,25):
        for c in range(H):
            x=isolated_translated_child_input(H,c,1)
            word=tuple(H+d for d in reversed(range(H)) if d!=c)
            out,W,C,log=standard(x,word)
            assert out==x and W==0 and active_offsets(out,H)=={c}
            counts['ordinaryOmittedColorFixedPointWitnesses']+=1
    # Literal arbitrary prefix then SAME fixed tail, whole acquisition paid.
    # Also check that the source-only word cannot be a general upper.
    for H in range(1,8):
        tail=reference_word(H)
        for k in range(H+1):
            source_sum=atom_sum=prefix_atom=tail_atom=0;number=0
            atom=ascending_residue_atom_input(H,2);xatom=atom['values'];m=atom['participantWidth']
            residuals=Counter()
            for prefix in permutations(range(H),k):
                number+=1
                remain=tuple(c for c in tail if c not in prefix)
                word=tuple(H+c for c in prefix+remain)
                out,w,C,_=standard(D(H),word)
                assert C==H*(H+1)//2 and not active_offsets(out,H)
                current,pfee,_,_=standard(D(H),tuple(H+c for c in prefix))
                active=active_offsets(current,H);K=len(active)
                after,tfee,_,_=standard(current,tuple(H+c for c in remain))
                assert w==pfee+tfee and tfee<=(3*K-2 if K else 0)
                assert tfee==0 if not K else True
                source_sum+=w
                current,pfee,_,_=standard(xatom,tuple(H+c for c in prefix))
                active=active_offsets(current,H)
                R=len(active);residuals[R]+=1
                after,tfee,tc,_=standard(current,tuple(H+c for c in remain))
                assert all(c%2==0 for c in active) and tfee==R*(R+1)//2
                atom_sum+=pfee+tfee;prefix_atom+=pfee;tail_atom+=tfee
                counts['allOrderedPrefixSameInputDyadicTailHistories']+=1
            upper=random_prefix_then_dyadic_on_D(H,k)
            assert F(source_sum,number)<=upper['actualExpectedMovesUpper']
            exact=random_prefix_then_dyadic_on_atom(H,k)
            assert F(atom_sum,number)==exact['actualExpectedTotalMoves']
            assert F(prefix_atom,number)==exact['actualExpectedPrefixMoves']
            assert F(tail_atom,number)==exact['actualExpectedTailMoves']
            assert F(sum(r*n for r,n in residuals.items()),number)==exact['expectedResidualWidth']
            counts['exactRandomPrefixDyadicTailAtomAndSourceBounds']+=1
    for H in (8,9,16,17,32,64,128,256):
        for q in (2,4,6,8):
            atom=ascending_residue_atom_input(H,q);x=atom['values'];m=atom['participantWidth']
            assert sorted(x)==list(range(2*H))
            if m>=2:
                assert any(x[i]>x[i+q] for i in range(2*H-q))
                counts['retainedStrideOrderExplicitlyAbsentChecks']+=1
            word=reference_word(H)
            assert tuple(c for c in word if c in atom['activeOffsets'])==atom['activeOffsets']
            a=x;W=C=0;local=D(m)
            for c in word:
                a,fee,cc,log=standard(a,(H+c,));W+=fee;C+=cc
                if c%q:
                    assert fee==0
                    counts['trueInertOffAtomCompletePasses']+=1
                else:
                    local,lf,lc,ll=standard(local,(m+c//q,))
                    assert lf==fee
                    for u in range(m):
                        assert a[q*u]==H-m+local[u] and a[H+q*u]==H-m+local[m+u]
                    counts['literalSameHistoryAtomAscendingPassTransfers']+=1
                assert all(i%q==0 and (j-H)%q==0 for g,i,j,hi,lo in log)
                counts['wholeDyadicAtomAllPassCheckpoints']+=1
            assert W==m*(m+1)//2==atom['actualMoves'] and C==H*(H+1)//2
            assert not active_offsets(a,H)
            # At any larger N, true older gaps>=2H are held and paid;
            # extra insertion positions cost scans but create no moves.
            N=2*H+H//2+3;padded=x+tuple(range(2*H,N))
            older=tuple(range(N-1,2*H-1,-1))
            entered,pw,pc,_=standard(padded,older)
            assert entered==padded and pw==0
            out,ww,cc,ll=standard(entered,tuple(H+c for c in word))
            assert ww==W and cc==sum(N-H-c for c in word)
            assert out[:2*H]==a
            counts['actualLargerNAndPaidOlderOrdersAtomEmbeddings']+=1
            counts['allSizeResidueWitnessOrdinaryHistories']+=1
        if H in (8,16,32,64,128,256):
            reports.append(dict(H=H,stride=2,atomWidth=(H+1)//2,
                                actualMoves=((H+1)//2)*(((H+1)//2)+1)//2,
                                comparisonsEveryInput=H*(H+1)//2))
    # The source-only guarantee composes on disjoint ordered rank blocks
    # sharing ONE dyadic GLOBAL word. Costs are not separately optimized.
    for h in range(2,9):
        for k in (2,3,5):
            base=D(h);x=lift(base,k);H=h*k
            out,W,C,_=standard(x,tuple(H+c for c in reference_word(H)))
            cert=translated_child_cost(H,0,h)
            assert W==k*cert['actualMoves'] and W<=k*(3*h-2)
            assert not active_offsets(out,H)
            counts['oneGlobalDyadicWordOrderedRankBlockTransfers']+=1
    # Generic all-input atom embedding, independent literal parent/base
    # insertion histories. Every base rank arrangement at m<=3 and
    # EVERY local color order, with genuine parent inert colors retained.
    for m in (1,2,3):
        for q,r in ((2,0),(3,1),(4,3)):
            H=q*m+r
            for base in permutations(range(2*m)):
                parent=residue_atom_embed(H,q,r,base);x=parent['values']
                for localword in permutations(range(m)):
                    inert=[c for c in range(H) if c not in parent['realColorMap']]
                    rng.shuffle(inert)
                    slots=sorted(rng.sample(range(H),m));localiter=iter(localword);inertiter=iter(inert)
                    word=tuple(r+q*next(localiter) if t in slots else next(inertiter) for t in range(H))
                    a=x;b=base;W=V=C=0
                    for c in word:
                        a,w,cc,_=standard(a,(H+c,));W+=w;C+=cc
                        if c in parent['realColorMap']:
                            d=parent['realColorMap'].index(c)
                            b,v,_,_=standard(b,(m+d,));V+=v
                        else:assert w==0
                        for u in range(m):assert a[q*u]==H-m+b[u] and a[H+q*u+r]==H-m+b[m+u]
                        counts['genericResidueAtomSameInputAllPassCheckpoints']+=1
                    assert W==V and C==H*(H+1)//2
                    counts['allSmallBaseInputsAndLocalOrdersGenericAtomTransfers']+=1
            counts['genericAtomGeometryParameterFamilies']+=1
    for _ in range(80):
        m=rng.randrange(2,9);q=rng.randrange(2,7);r=rng.randrange(q);H=q*m+r
        base=tuple(rng.sample(range(2*m),2*m));parent=residue_atom_embed(H,q,r,base)
        word=tuple(rng.randrange(H) for _ in range(2*H+7))
        out,W,C,_=standard(parent['values'],tuple(H+c for c in word))
        localword=tuple(m+(c-r)//q for c in word if c in parent['realColorMap'])
        local,V,_,_=standard(base,localword)
        assert W==V
        for u in range(m):assert out[q*u]==H-m+local[u] and out[H+q*u+r]==H-m+local[m+u]
        assert C==sum(H-c for c in word)
        counts['genericAtomRepeatedAndOmittedColorWords']+=1
    # Exact truncated-minimum chain, independent of binomial closed sums.
    for H in range(1,33):
        m=(H+1)//2;masses={m:F(1)}
        for k in range(H+1):
            cert=random_prefix_then_dyadic_on_atom(H,k)
            mean=sum((r*p for r,p in masses.items()),F(0))
            excess=sum((F(r*(r-1),2)*p for r,p in masses.items()),F(0))
            assert mean==cert['expectedResidualWidth'] and excess==cert['excessOverUniformFullWord']
            counts['independentTruncatedMinimumChainMoments']+=1
            if k==H:break
            nxt=defaultdict(F);den=H-k
            for r,p in masses.items():
                nxt[r]+=p*F(den-r,den)
                for j in range(r):nxt[j]+=p/den
            masses={r:p for r,p in nxt.items() if p}
    for kwargs in (dict(max_passes=0),):
        result=dyadic_priority_offsets(3,**kwargs)
        assert result['status']=='UNKNOWN' and 'offsets' not in result
        counts['unknownWithoutWordOrCost']+=1
    for result in (ascending_residue_atom_input(8,max_entries=1),random_prefix_then_dyadic_on_atom(20,2,max_terms=1)):
        assert result['status']=='UNKNOWN' and 'actualMoves' not in result and 'actualExpectedTotalMoves' not in result
        counts['unknownWithoutWordOrCost']+=1
    for args in ((0,2),(3,3),(3,0)):
        try:ascending_residue_atom_input(*args)
        except ValueError:counts['invalidModelRejections']+=1
        else:raise AssertionError('Bad residue atom model accepted')
    result=dict(section=453,counts=dict(counts),dyadicAtomExamples=reports,
                scope='Fixed dyadic-priority word linear on isolated translated D_K components, quadratic on true residue-atom ordinary inputs. Acquisition+tail exact atom formula; not general matching result, not Lean-verified')
    (ROOT/'scratch-root-dyadic-interval-tail-audit.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(result,ensure_ascii=False))

if __name__=='__main__':main()
