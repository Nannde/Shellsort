"""Independent ordinary-insertion and explicit structured-dual audit.

No frozen verifier drivers. Reuses287's all-arity theorem, tests the NEW
gauge/Abel/pullback bridge and numeric edges, not an asymptotic inference.
Writes only434 audit.
"""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import lcm
from pathlib import Path
from random import Random
import json

from scratch_root_binary_abel_rank_gauge import (
    binary_abel_action,marked_endpoint_fees,binary_inversion_area,
    consecutive_cubic_smaller_dual)
from scratch_root_paid_rank_retraction import build_paid_rank_retraction
from scratch_root_anchored_rank_transfer import certify_cycle_price

ROOT=Path(__file__).resolve().parent


def insertion(x,word):
    a=list(x);N=len(a);small=[0]*N;large=[0]*N;W=C=0
    for g in word:
        for i in range(g,N):
            key=a[i];j=i
            while j>=g:
                C+=1
                if a[j-g]<=key:break
                high=a[j-g]
                if key<N and high<N:
                    small[key]+=1;large[high]+=1
                a[j]=high;j-=g;W+=1
            a[j]=key
    return tuple(a),W,C,small,large


def input_for(B,z,N):
    a=[None]*N
    for key,i in enumerate(sorted(B)):a[i]=key
    marker=len(B);a[z]=marker;key=marker+1
    for i in range(N):
        if a[i] is None:a[i]=key;key+=1
    return tuple(a),marker


def binary_literal(B,N,word):
    a=[int(i not in B) for i in range(N)];W=0;masses=[sum(B)];outs=[frozenset(B)]
    for g in word:
        for i in range(g,N):
            key=a[i];j=i
            while j>=g and a[j-g]>key:
                a[j]=a[j-g];j-=g;W+=1
            a[j]=key
        out=frozenset(i for i,v in enumerate(a) if v==0)
        masses.append(sum(out));outs.append(out)
    return W,masses,outs


def low(a):
    q=len(a)
    return frozenset(r+q*j for r in range(q) for j in range(a[r]))


def main():
    counts=Counter();rng=Random(434);structured=[]
    # All masks, marker choices and words through length2 at small sizes,
    # plus longer unrelated/repeated/vacuous fixed words.
    for N in range(1,8):
        words=[w for length in range(3) for w in product(range(1,N+2),repeat=length)]
        words.extend([(N+2,1,2,1),(3,2,1),(2,1,2),(N,1,N,1)])
        for mask in range(1<<N):
            B=frozenset(i for i in range(N) if mask>>i&1)
            for word in words:
                action=binary_abel_action(B,word)
                W,masses,outs=binary_literal(B,N,word)
                assert action['action']==W and action['mass']==masses and action['outputs']==outs
                counts['completeLiteralBinaryAbelHistories']+=1
                for z in range(N):
                    if z in B:continue
                    fees=marked_endpoint_fees(B,z,word)
                    plus=binary_abel_action(B|{z},word)
                    assert fees['smaller']-fees['larger']==plus['action']-action['action']
                    a,key=input_for(B,z,N)
                    y,_,_,small,large=insertion(a,word)
                    assert small[key]==fees['smaller'] and large[key]==fees['larger']
                    assert y.index(key)==fees['outputMarker']
                    counts['completeNumericMarkedGaugeIdentities']+=1
    # Generic actual permutations, same rank path, rank label preserved.
    for _ in range(250):
        N=rng.randrange(2,70);x=list(range(N));rng.shuffle(x)
        word=tuple(rng.randrange(1,N+7) for _ in range(rng.randrange(0,16)))
        y,W,C,sm,lg=insertion(x,word);B=set();total_delta=0
        for key in range(N):
            z=x.index(key);before=binary_abel_action(B,word)['action']
            after=binary_abel_action(B|{z},word)['action']
            assert sm[key]-lg[key]==after-before
            total_delta+=after-before;B.add(z)
            counts['actualPermutationRankGaugeChecks']+=1
        assert total_delta==0 and sum(sm)==sum(lg)==W
        counts['completePermutationBothEndpointTelescopeHistories']+=1
        # Binary pullback composition and LOW-prefix translations.
        cut=rng.randrange(N+1);B=frozenset(x.index(key) for key in range(cut))
        g=rng.randrange(1,N+5);suffix=word
        first=binary_abel_action(B,(g,));tail=binary_abel_action(first['output'],suffix)
        full=binary_abel_action(B,(g,)+suffix)
        assert full['action']==first['action']+tail['action']
        prefix=rng.randrange(0,10)
        translated=frozenset(range(prefix))|frozenset(i+prefix for i in B)
        assert binary_abel_action(translated,(g,)+suffix)['action']==full['action']
        counts['binaryActionActualPullbackAndPrefixInvariance']+=1
    for h in range(1,101):
        B=frozenset(range(h,2*h))
        fast=binary_abel_action(B,(h,1));slow=binary_abel_action(B,(1,))
        assert fast['output']==slow['output']==frozenset(range(h))
        assert fast['action']==h and slow['action']==h*h
        counts['sameEndpointsDifferentTemporalActionFamilies']+=1
    # Explicit287 cubic, no fitted target potentials. Different oldmodulus
    # q and anchor k=q-1 must retain the same physical ideal.
    for q in range(3,7):
        k=q-1;rr=build_paid_rank_retraction((q,q+1),k,(1,))
        target=rr['target'];source=rr['source'];Hsm=[];Hlg=[];A=[]
        lam=Fraction(k*k-1,6)
        for a in target['states']:
            B=low(a);dual=consecutive_cubic_smaller_dual(B,k)
            Hsm.append(dual['potential']);Hlg.append(dual['largerPotential']);A.append(dual['action'])
            assert dual['action']==binary_abel_action(B,(1,))['action']
            # Registered spatial invariance is tested at every physical
            # offset, not only full multiples of the target anchor.
            for shift in range(0,k+2):
                shifted=frozenset(range(shift))|frozenset(i+shift for i in B)
                dd=consecutive_cubic_smaller_dual(shifted,k)
                assert dd['potential']==dual['potential']
                counts['differentModulusCubicDualPrefixInvariances']+=1
        Ds=[];Dl=[]
        for u,v,r,gsm in target['edges']:
            a=target['states'][u];B=low(a);z=r+q*a[r]
            glg=marked_endpoint_fees(B,z,(1,))['larger']
            ds=lam+Hsm[v]-Hsm[u]-gsm
            dl=lam+Hlg[v]-Hlg[u]-glg
            assert ds==dl>=0
            Ds.append(ds);Dl.append(dl)
            counts['explicitAllArityCubicTargetEdgeDeficits']+=1
        sourceJ=[binary_abel_action(low(a),(k,))['action'] for a in source['states']]
        Rsm=[];Rlg=[]
        for ei,(u,v,r,_) in enumerate(source['edges']):
            a=source['states'][u];B=low(a);z=r+q*a[r]
            endpoint=marked_endpoint_fees(B,z,(k,));f=rr['edgeMap'][ei]
            rs=endpoint['smaller']-Ds[f];rl=endpoint['larger']-Dl[f]
            assert rs-rl==sourceJ[v]-sourceJ[u]
            assert binary_abel_action(B,(k,1))['action']==sourceJ[u]+A[rr['vertexMap'][u]]
            Rsm.append(rs);Rlg.append(rl)
            counts['inheritedDeficitAndResidualGaugeTransportEdges']+=1
        scale=1
        for val in Rsm+Rlg:scale=lcm(scale,val.denominator)
        def price(vals):
            graph=dict(source)
            graph['edges']=[(u,v,r,int(scale*w)) for (u,v,r,_),w in zip(source['edges'],vals)]
            cert=certify_cycle_price(graph)
            assert cert['status']=='exact'
            return Fraction(cert['mean'])/scale,cert
        es,cert=price(Rsm);el,_=price(Rlg)
        direct=certify_cycle_price(rr['full'])
        assert es==el and lam+es==Fraction(direct['mean'])
        counts['structuredDualBothConventionsExactResidualPrices']+=1
        structured.append(dict(q=q,targetAnchor=k,oldModulus=q,targetPrice=str(lam),
                               signedResidualPrice=str(es),fullPrice=direct['mean'],
                               residualScale=scale,residualCertificate=cert))
    assert [z['signedResidualPrice'] for z in structured]==['1/2','1/6','-1/6','-5/6']
    # Strong target constraints make the coarse explicit target price
    # nonoptimal; negative signed eta is required, not an error or clipped.
    for args in [((-1,),()),((0,),(-2,))]:
        try:binary_abel_action(*args)
        except ValueError:counts['invalidBinaryModelsRejected']+=1
        else:raise AssertionError('invalid binary model')
    audit=dict(section=434,leanVerified=False,
               scope='Exact binary Abel gauge and all-arity structured dual transport; no uniform global occupation bound',
               reusedAllParameterTheorem='287 explicit cubic larger-endpoint dual',
               counts=dict(counts),structuredDualCalibrations=structured)
    (ROOT/'scratch-root-binary-abel-gauge-structured-dual-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(dict(section=434,counts=dict(counts)),ensure_ascii=False))


if __name__=='__main__':main()
