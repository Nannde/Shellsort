"""Independent ordinary-insertion audit of rank maps and signed payments.

Imports only NEW safe retraction code and430safe cycle certifier. Every
edge is repriced on numeric permutations; no prior verifier drivers.
Writes only433 audit and verifies the actual paths, not just means.
"""
from collections import Counter
from fractions import Fraction
from itertools import permutations
from pathlib import Path
from random import Random
import json

from scratch_root_paid_rank_retraction import (
    build_paid_rank_retraction,certify_paid_credit_transport)
from scratch_root_anchored_rank_transfer import certify_cycle_price

ROOT=Path(__file__).resolve().parent


def insertion(x,word):
    a=list(x);W=C=0;charge=[0]*len(a);stages=[]
    for g in word:
        w=c=0
        for i in range(g,len(a)):
            key=a[i];j=i
            while j>=g:
                C+=1;c+=1
                if a[j-g]<key:break
                a[j]=a[j-g];j-=g;W+=1;w+=1;charge[key]+=1
            a[j]=key
        stages.append((tuple(a),w,c))
    return tuple(a),W,C,charge,stages


def held(x,gens):
    return all(x[i]<x[i+g] for g in gens for i in range(len(x)-g))


def numeric_edge(a,r,word,shift=0):
    q=len(a);a=tuple(v+shift for v in a);N=q*(max(a)+1)
    B=sorted(s+q*k for s in range(q) for k in range(a[s]));z=r+q*a[r]
    x=[None]*N
    for key,i in enumerate(B):x[i]=key
    marker=len(B);x[z]=marker;key=marker+1
    for i in range(N):
        if x[i] is None:x[i]=key;key+=1
    out,W,C,charges,stages=insertion(x,word)
    return charges[marker],out.index(marker),stages,tuple(x)


def random_entry(N,gens,rng):
    todo=set(range(N));done=set();x=[None]*N
    for key in range(N):
        choices=[i for i in todo if all(i-g<0 or i-g in done for g in gens)]
        i=rng.choice(choices);x[i]=key;todo.remove(i);done.add(i)
    return tuple(x)


def normalize_counts(B,q):
    a=tuple(sum(i%q==r for i in B) for r in range(q));c=min(a)
    return tuple(v-c for v in a),c


def binary_sort_by_numeric(B,q,g):
    # Obtain the low ideal from a REAL numeric complete gap pass, not
    # the implementation's binary counting helper.
    N=q*(max((i//q for i in B),default=0)+2)
    lows=sorted(B);highs=sorted(set(range(N))-set(B));x=[None]*N
    for key,i in enumerate(lows+highs):x[i]=key
    y=insertion(x,(g,))[0]
    return {i for i,v in enumerate(y) if v<len(B)}


def main():
    counts=Counter();rng=Random(433);results=[]
    cases=[((3,4),2,(1,)),((3,4),5,(2,1)),((4,5),6,(3,1)),
           ((4,5),3,(2,1)),((4,5),11,(3,1)),((4,5),3,(6,1)),
           ((4,5),1,()),((4,5),4,(3,1)),((4,5),7,(6,3,1)),
           ((3,5,7),2,(4,1)),((4,6,9),5,(3,2,1)),
           ((4,5),2,(3,2,1)),((4,5),6,(6,3,1)),((1,),3,(1,))]
    for gens,gap,word in cases:
        r=build_paid_rank_retraction(gens,gap,word)
        assert r['status']=='exact'
        c=certify_paid_credit_transport(r);assert c['status']=='exact'
        source=r['source'];target=r['target'];q=source['q']
        si={a:u for u,a in enumerate(source['states'])}
        ti={a:u for u,a in enumerate(target['states'])}
        lookup={(u,z):ei for ei,(u,v,z,w) in enumerate(source['edges'])}
        price=Fraction(c['fullPrice']);eta=Fraction(c['paidIncrement'])
        lam=Fraction(c['targetPrice']);den=c['combinedDenominator'];num=c['combinedNumerator']
        P=c['combinedPotentialScaled'];tc=c['targetCertificate'];d=tc['denominator'];p=tc['numerator']
        H=tc['potentialScaled']
        numeric_full=[];numeric_target=[];numeric_acq=[]
        for u,v,z,w in target['edges']:
            fee,_,_,x=numeric_edge(target['states'][u],z,word)
            assert held(x,gens+(gap,)) and fee==w
            numeric_target.append((u,v,z,fee))
            counts['independentTargetNumericWholeWordEdges']+=1
        for ei,(u,v,z,_) in enumerate(source['edges']):
            a=source['states'][u];f=r['edgeMap'][ei]
            uu,vv,s,gq=numeric_target[f]
            w,mark,st,x=numeric_edge(a,z,(gap,)+word)
            acq,postmark,gst,_=numeric_edge(a,z,(gap,))
            assert held(x,gens)
            y=gst[0][0];assert held(y,gens+(gap,))
            B={i for i,key in enumerate(y) if key<sum(a)}
            bn,off=normalize_counts(B,q)
            assert ti[bn]==r['vertexMap'][u] and off==r['commonPrefixOffset'][u]
            assert postmark%q==s and uu==r['vertexMap'][u] and vv==r['vertexMap'][v]
            assert acq==r['acquisitionMoveFees'][ei]
            assert w==acq+gq==r['full']['edges'][ei][3]
            D=c['targetDeficitsScaled'][f]
            assert D==p+H[vv]-H[uu]-d*gq>=0
            R=d*acq-D
            assert R==c['signedCreditEdges'][ei][3]
            assert d*w==p+H[vv]-H[uu]+R
            assert den*w<=num+P[v]-P[u]
            numeric_full.append((u,v,z,w));numeric_acq.append((u,v,z,acq))
            counts['independentSourceNumericPaidPullbackEdges']+=1
            for shift in (1,3):
                ww,zz,_,_=numeric_edge(a,z,(gap,)+word,shift)
                assert ww==w
                wa,za,_,_=numeric_edge(a,z,(gap,),shift)
                assert wa==acq and za==postmark+q*shift
                counts['numericTranslationAndMarkedPositionChecks']+=1
        # Direct cycle prices on independently remeasured edges, not the
        # algebraic transformed price alone.
        fg=dict(source);fg['edges']=numeric_full
        fc=certify_cycle_price(fg)
        ag=dict(source);ag['edges']=numeric_acq
        ac=certify_cycle_price(ag)
        assert price==Fraction(fc['mean'])==lam+eta
        assert 0<=eta<=Fraction(ac['mean'])
        counts['independentFullWordPriceAndIncrementBounds']+=1
        # Signed residual has negative edges: reprice its tight cycle
        # directly and confirm all-edge combined dual attainability.
        cyc=c['signedCreditCertificate']['cycleEdges']
        signed=sum(c['signedCreditEdges'][ei][3] for ei in cyc)
        assert Fraction(signed,d*len(cyc))==eta
        assert Fraction(sum(numeric_full[ei][3] for ei in cyc),len(cyc))==price
        counts['signedCycleCombinedDualAttainments']+=1
        # Change target gauge and raise its feasible price. The exact
        # full price must stay fixed even when the signed mean is negative.
        J=[u%5 for u in range(len(target['states']))]
        alt=[]
        for ei,(u,v,z,_) in enumerate(source['edges']):
            f=r['edgeMap'][ei];uu,vv,ss,w=numeric_target[f]
            newD=c['targetDeficitsScaled'][f]+4+J[vv]-J[uu]
            assert newD>=0
            alt.append((u,v,z,d*r['acquisitionMoveFees'][ei]-newD))
        agauge=dict(source);agauge['edges']=alt
        cgauge=certify_cycle_price(agauge)
        assert Fraction(p+4,d)+Fraction(cgauge['mean'])/d==price
        counts['feasibleGaugeAndPriceInvarianceChecks']+=1
        # Actual finite input path is mapped to the ACTUAL g-sorted output
        # path rank by rank, with no independent image reset.
        inputs=[]
        if min(gens)>=3:
            N=8
            inputs.extend(x for x in permutations(range(N)) if held(x,gens))
        for N in (9,14,25,40):
            inputs.extend(random_entry(N,gens,rng) for _ in range(8))
        for x in inputs:
            N=len(x);y=insertion(x,(gap,))[0]
            out,W,C,charges,_=insertion(x,(gap,)+word)
            rankpos=[x.index(t) for t in range(N)]
            outpos=[y.index(t) for t in range(N)]
            sumR=0;sumW=0;B=set();Bnew=set()
            start=r['vertexMap'][source['start']]
            for key in range(N):
                a,common=normalize_counts(B,q);u=si[a];color=rankpos[key]%q
                ei=lookup[(u,color)];vm=r['vertexMap'][u]
                b,common_new=normalize_counts(Bnew,q)
                assert ti[b]==vm
                assert common_new==common+r['commonPrefixOffset'][u]
                te=target['edges'][r['edgeMap'][ei]]
                assert outpos[key]%q==te[2]
                assert charges[key]==numeric_full[ei][3]
                sumR+=c['signedCreditEdges'][ei][3];sumW+=charges[key]
                B.add(rankpos[key]);Bnew.add(outpos[key])
                counts['actualRankPathImageAndPaidFeeChecks']+=1
            end_a,_=normalize_counts(B,q);end=r['vertexMap'][si[end_a]]
            assert d*W==p*N+H[end]-H[start]+sumR
            assert sumW==W and Fraction(W)<=price*q*((N+q-1)//q)
            assert C<=W+(len(word)+1)*N
            counts['actualFiniteSignedTelescopeHistories']+=1
        # Composition including common offsets, checked by numeric binary
        # sorting twice rather than by assuming semigroup image equality.
        second=word[0] if word else 1
        for a in source['states']:
            B={z+q*k for z in range(q) for k in range(a[z])}
            Bg=binary_sort_by_numeric(B,q,gap)
            bn,off=normalize_counts(Bg,q)
            Bn={z+q*k for z in range(q) for k in range(bn[z])}
            Bgh=binary_sort_by_numeric(Bg,q,second)
            Bnh=binary_sort_by_numeric(Bn,q,second)
            nn,cc=normalize_counts(Bnh,q);nn2,cc2=normalize_counts(Bgh,q)
            assert nn==nn2 and cc2==cc+off
            counts['numericTwoPassMapAndOffsetCompositions']+=1
        results.append(dict(generators=gens,gap=gap,word=word,sourceStates=len(source['states']),
                            targetStates=len(target['states']),acquisitionPrice=ac['mean'],
                            certificate=c))
    sample=next(z for z in results if z['generators']==(4,5) and z['gap']==6 and z['word']==(3,1))
    z=sample['certificate']
    assert (z['targetPrice'],z['paidIncrement'],z['fullPrice'])==('6/5','1/20','5/4')
    zero=next(z for z in results if z['generators']==(4,5) and z['gap']==11)
    assert zero['acquisitionPrice']=='1/4' and zero['certificate']['paidIncrement']=='0'
    reverse=next(z for z in results if z['generators']==(4,5) and z['gap']==3 and z['word']==(6,1))
    assert reverse['certificate']['fullPrice']=='3/2'
    chain_rules=[]
    for word in ((6,3,1),(3,6,1),(6,3,2,1),(11,3,1),(4,6,3,1,1)):
        gens=(4,5);increments=[];previous=None
        for j,gap in enumerate(word):
            rr=build_paid_rank_retraction(gens,gap,word[j+1:])
            cc=certify_paid_credit_transport(rr)
            full=Fraction(cc['fullPrice']);target_price=Fraction(cc['targetPrice'])
            if previous is not None:assert full==previous
            else:initial=full
            increments.append(Fraction(cc['paidIncrement']))
            previous=target_price;gens=tuple(sorted(set(gens+(gap,))))
        assert previous==0 and sum(increments)==initial
        chain_rules.append(dict(word=word,fullPrice=str(initial),increments=[str(v) for v in increments]))
        counts['wholeWordBackwardPaidCreditChainRules']+=1
    for kwargs in ({'max_states':1},{'max_window':1},{'max_work':1}):
        z=build_paid_rank_retraction((4,5),6,(3,1),**kwargs)
        assert z['status']=='UNKNOWN' and 'fullPrice' not in z
        counts['honestRetractionResourceLimits']+=1
    z=certify_paid_credit_transport(build_paid_rank_retraction((4,5),6,(3,1)),max_cycle_work=1)
    assert z['status']=='UNKNOWN' and 'fullPrice' not in z
    counts['honestRetractionResourceLimits']+=1
    audit=dict(section=433,leanVerified=False,
               scope='Actual same-path gap retraction and acquisition-minus-target-deficit credit; no global asymptotic budget',
               counts=dict(counts),cases=results,chainRules=chain_rules)
    (ROOT/'scratch-root-paid-rank-retraction-credit-transport-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(dict(section=433,counts=dict(counts)),ensure_ascii=False))


if __name__=='__main__':main()
