"""Literal finite diagnostics for the all-size 506 connector theorem.

No frozen verifier is run or modified. Analytic quantifiers live in the
note; samples do not prove an unrestricted Shellsort complexity bound.
"""
from itertools import permutations
from pathlib import Path
from random import Random
import json
from scratch_root_parameter_free_resonance_connector import (
    connector,reference,literal_pass,literal_word,rank_distance,
    band_inversions,source_certificate,robust_certificate,library_envelope)
from scratch_root_ordinary_divisor_energy_bridge import pass_literal as older_literal


def held(x,g):return all(x[i]<x[i+g] for i in range(len(x)-g))


def separate_reference(blocks,N):
    """Assign ranks by independently sorting (block,-residue,row) keys."""
    L=[];R=[]
    for b,(q,t) in enumerate(blocks):
        L.extend((b,-r,u) for u in range(t) for r in range(q))
        R.extend((b,-r,u) for u in range(t,2*t) for r in range(q))
    keys=L+R;lookup={k:r for r,k in enumerate(sorted(keys))}
    return tuple(lookup[k] for k in keys)+tuple(range(len(keys),N))


def independent_distance(x,y):
    relabel=[None]*len(x)
    for a,b in zip(x,y):relabel[a]=b
    return sum(relabel[i]>relabel[j] for i in range(len(x)) for j in range(i+1,len(x)))


def independent_pass(x,g):
    y=list(x);W=0
    for r in range(min(g,len(x))):
        chain=list(x[r::g])
        W+=sum(chain[i]>chain[j] for i in range(len(chain)) for j in range(i+1,len(chain)))
        y[r::g]=sorted(chain)
    return tuple(y),W


def all_portfolios(H):
    if H==0:
        yield ();return
    for n in range(1,H+1):
        q=1
        while n%q==0:
            for rest in all_portfolios(H-n):yield ((q,n//q),)+rest
            q*=2


def main():
    rng=Random(50620261016)
    counts=dict(sourcePortfolios=0,heterogeneousPortfolios=0,fullBandOrders=0,
                ordinaryPassCrosschecks=0,sourceSuffixPasses=0,
                noisyWholeWords=0,contractiveStateChecks=0,
                distanceCrosschecks=0,actualPaidPrefixes=0,oldNonvacuousPasses=0,
                chargedMetricContractions=0,exhaustiveLibraryMinima=0,
                bellmanSteps=0,referenceReoptimizations=0,terminalBudgetRefunds=0,
                prefixBellmanSteps=0,completeRefundLedgers=0)
    portfolios=[((1,1),),((1,3),(1,2))]
    for a in range(1,7):
        for t in range(1,6):portfolios.append(((1<<a,t),))
    for _ in range(140):
        portfolios.append(tuple((1<<rng.randrange(5),rng.randrange(1,4))
                                for _ in range(rng.randrange(2,6))))
    for blocks in portfolios:
        H=sum(q*t for q,t in blocks)
        for tail in (0,1,H//3):
            N=2*H+tail;y,H=reference(blocks,N)
            assert y==separate_reference(blocks,N)
            spec=source_certificate(blocks,N);current=y;W=C=B=0
            rows=[]
            for g in connector(H):
                z,w,c,b=literal_pass(current,g)
                assert (z,w,c,b)==older_literal(current,g)
                assert (z,w)==independent_pass(current,g)
                counts['ordinaryPassCrosschecks']+=1
                # Precisely the blocks q=2*a can be active at this layer.
                a=g-H
                expect=sum(t*(q//2) for q,t in blocks if q==2*a)
                assert w==expect
                assert c==b==N-g
                current=z;W+=w;C+=c;B+=b;rows.append((g,w))
            assert W==spec['moves'] and C==B==spec['scans']
            for g in range(H,2*H):
                assert held(current,g);counts['fullBandOrders']+=1
            assert band_inversions(current,H)==0
            suffix=[rng.randrange(H,2*H) for _ in range(15)]+[H,2*H-1,H]
            zz=literal_word(current,suffix)
            assert zz['output']==current and zz['W']==0 and zz['C']==zz['B']
            counts['sourceSuffixPasses']+=len(suffix)
            counts['sourcePortfolios']+=1
            counts['heterogeneousPortfolios']+=len({q for q,t in blocks})>1

    fixtures=[]
    # Enumerate entire INPUT sets, not only specially generated noise paths.
    small=[(((1,1),),2),(((2,1),),4),(((4,1),),8),
           (((2,1),(1,1)),6),(((2,1),),7)]
    for blocks,N in small:
        y,H=reference(blocks,N);hg=[g for g in range(1,N) if held(y,g)]
        prefix=tuple(hg[-2:]);suffix=(H,2*H-1,H)
        word=prefix+connector(H)+suffix
        base=literal_word(y,word)
        for x in permutations(range(N)):
            D=rank_distance(x,y)
            assert D==independent_distance(x,y);counts['distanceCrosschecks']+=1
            actual=literal_word(x,word)
            assert abs(actual['W']-base['W'])<=D
            assert abs(actual['C']-base['C'])<=D
            assert actual['W']<=base['W']+D
            assert actual['C']<=actual['B']+D
            assert rank_distance(actual['output'],base['output'])<=D
            endD=rank_distance(actual['output'],base['output'])
            assert abs(actual['W']-base['W'])+endD<=D
            assert abs(actual['C']-base['C'])+endD<=D
            counts['chargedMetricContractions']+=2
            assert band_inversions(actual['output'],H)<=D
            counts['noisyWholeWords']+=1
    for case in range(220):
        blocks=tuple((1<<rng.randrange(1,5),rng.randrange(1,4))
                     for _ in range(rng.randrange(1,5)))
        H=sum(q*t for q,t in blocks);N=2*H+rng.randrange(H+2)
        y,H=reference(blocks,N);x=list(y)
        for _ in range(rng.randrange(1,4*N)):
            r=rng.randrange(N-1);a=x.index(r);b=x.index(r+1)
            x[a],x[b]=x[b],x[a]
        x=tuple(x);hg=[g for g in range(1,N) if held(y,g)]
        prefix=tuple(rng.choices(hg,k=6)) if hg else ()
        suffix=tuple(rng.randrange(H,2*H) for _ in range(rng.randrange(1,61)))
        cert=robust_certificate(x,blocks,prefix,suffix)
        actual=literal_word(x,cert['word']);base=literal_word(y,cert['word'])
        assert actual['W']<=cert['W_upper']
        assert actual['C']<=cert['C_upper']
        assert actual['W']+actual['C']+actual['B']<=cert['TOTAL_upper']
        endD=rank_distance(actual['output'],base['output'])
        assert abs(actual['W']-base['W'])+endD<=cert['distance']
        assert abs(actual['C']-base['C'])+endD<=cert['distance']
        counts['chargedMetricContractions']+=2
        assert band_inversions(actual['output'],H)<=cert['residual_band_upper']
        D=rank_distance(x,y);a=x;b=y
        for g in cert['word']:
            a,*_=literal_pass(a,g);b,*_=literal_pass(b,g)
            assert rank_distance(a,b)<=D;counts['contractiveStateChecks']+=1
        if actual['W']>base['W'] and literal_word(x,prefix)['W']>0 and len(fixtures)<3:
            fixtures.append(dict(blocks=blocks,N=N,distance=D,
                                 actualMoves=actual['W'],referenceMoves=base['W'],
                                 paidPrefixMoves=literal_word(x,prefix)['W'],
                                 suffixLength=len(suffix)))
        counts['noisyWholeWords']+=1
        # A completely arbitrary paid original prefix; do NOT assume it fixes y.
        P=tuple(rng.randrange(1,N) for _ in range(5))
        paid=literal_word(x,P);entry=paid['output']
        rest=literal_word(entry,connector(H)+suffix)
        De=rank_distance(entry,y)
        assert rest['W']<=base['W']+De
        assert rest['C']<=rest['B']+De
        allword=literal_word(x,P+connector(H)+suffix)
        assert allword['W']==paid['W']+rest['W']
        assert allword['C']==paid['C']+rest['C']
        counts['actualPaidPrefixes']+=1
    for blocks in [((2,2),(8,2)),((16,1),(4,3)),((1,3),(4,4))]:
        H=sum(q*t for q,t in blocks);N=4*H+7;y,H=reference(blocks,N)
        old=tuple(range(N-1,2*H-1,-1));pre=literal_word(y,old)
        assert pre['W']==0 and pre['output']==y and pre['C']==pre['B']>0
        counts['oldNonvacuousPasses']+=len(old)
        allword=literal_word(y,old+connector(H))
        assert allword['W']==source_certificate(blocks,N)['moves']
        assert allword['C']==allword['B']
    blocks=((8,3),(2,4),(1,3),(4,2));spec=source_certificate(blocks)
    fixture=literal_word(spec['input'],spec['word'])
    assert spec['H']==43 and fixture['W']==20 and fixture['C']==195
    assert fixtures,'noise tests must include nonzero PAID prefix and strict extra whole-word moves'
    # Independent exhaustive minimization: every partition/divisor portfolio.
    for H in range(1,7):
        N=2*H+(H%2);sources=[];U=connector(H)
        for portfolio in all_portfolios(H):
            a,_=reference(portfolio,N);fees=[];states=[a]
            for g in U:
                a,w,_,_=older_literal(a,g);states.append(a);fees.append(w)
            sources.append((portfolio,states,fees))
        for _ in range(8):
            x=list(range(N));rng.shuffle(x);x=tuple(x)
            for stage in range(len(U)+1):
                for alpha,beta in ((1,1),(1,0),(2,1)):
                    exact=min(alpha*independent_distance(x,states[stage])+
                              beta*sum(fees[stage:]) for _,states,fees in sources)
                    dp=library_envelope(x,H,alpha,beta,stage)
                    assert dp['value']==exact
                    assert dp['transitions']<=2*H*H
                    counts['exhaustiveLibraryMinima']+=1
    # Same actual orbit, optimally changed reference at every checkpoint.
    for H in range(2,13):
        N=2*H+(H%3);U=connector(H)
        for _ in range(14):
            x=list(range(N));rng.shuffle(x);x=tuple(x)
            initial=[library_envelope(x,H,a,b)['value'] for a,b in ((1,1),(1,0),(2,1))]
            z,w,c,b=older_literal(x,H)
            after=[library_envelope(z,H,a,v)['value'] for a,v in ((1,1),(1,0),(2,1))]
            assert w+after[0]<=initial[0]
            assert c+after[1]<=b+initial[1]
            assert w+c+b+after[2]<=2*b+initial[2]
            accW,accC,accB=w,c,b;x=z;counts['prefixBellmanSteps']+=1
            for stage,g in enumerate(U):
                y,w,c,b=older_literal(x,g)
                pm=library_envelope(x,H,1,1,stage)
                nm=library_envelope(y,H,1,1,stage+1)
                pc=library_envelope(x,H,1,0,stage)
                nc=library_envelope(y,H,1,0,stage+1)
                pt=library_envelope(x,H,2,1,stage)
                nt=library_envelope(y,H,2,1,stage+1)
                assert w+nm['value']<=pm['value']
                assert c+nc['value']<=b+pc['value']
                assert w+c+b+nt['value']<=2*b+pt['value']
                counts['bellmanSteps']+=1
                counts['referenceReoptimizations']+=pm['blocks']!=nm['blocks']
                accW+=w;accC+=c;accB+=b
                x=y
            end=library_envelope(x,H,1,1,len(U))
            counts['terminalBudgetRefunds']+=end['value']>0
            # A repeated arbitrary macro suffix, with the SAME terminal library.
            for g in (H,2*H-1,H+rng.randrange(H)):
                y,w,c,b=older_literal(x,g)
                before=library_envelope(x,H,1,1,len(U))
                after=library_envelope(y,H,1,1,len(U))
                assert w+after['value']<=before['value']
                assert c+after['value']<=b+before['value']
                accW+=w;accC+=c;accB+=b
                counts['bellmanSteps']+=1;x=y
            end=library_envelope(x,H,1,0,len(U))['value']
            assert accW+end<=initial[0]
            assert accC+end<=accB+initial[1]
            assert accW+accC+accB+2*end<=initial[2]+2*accB
            counts['completeRefundLedgers']+=1
    assert counts['referenceReoptimizations'] and counts['terminalBudgetRefunds']
    for _ in range(800):
        N=rng.randrange(2,15);x=list(range(N));y=list(range(N))
        rng.shuffle(x);rng.shuffle(y)
        Q=tuple(rng.randrange(1,N+4) for _ in range(rng.randrange(1,12)))
        a=literal_word(x,Q);b=literal_word(y,Q)
        D=independent_distance(x,y);endD=independent_distance(a['output'],b['output'])
        assert abs(a['W']-b['W'])+endD<=D
        assert abs(a['C']-b['C'])+endD<=D
        counts['chargedMetricContractions']+=2
    sharp=[]
    for power in range(1,7):
        H=1<<power;x,_=reference(((H,1),))
        cert=library_envelope(x,H)
        assert cert['value']==H//2
        assert independent_distance(x,tuple(range(2*H)))==3*H*(H-1)//2
        sharp.append(dict(H=H,potential=H//2,inversions=3*H*(H-1)//2))
    assert library_envelope(spec['input'],43)['value']==20
    assert library_envelope(spec['input'],43)['value']<independent_distance(spec['input'],tuple(range(86)))
    rejected=0
    try:robust_certificate(spec['input'],blocks,prefix=(1,))
    except ValueError:rejected+=1
    assert rejected==1
    out=dict(status='passed',**counts,referenceFixedPrefixRejections=rejected,
             heterogeneousExactFixture=dict(H=43,N=86,moves=20,comparisons=195,
                                            rows=fixture['rows']),noiseFixtures=fixtures,
             sharpPowerTwoFamily=sharp,
             scope='positive dyadic source-class and distance certificate, not final matching')
    Path('scratch-root-parameter-free-resonance-connector-audit.json').write_text(
        json.dumps(out,ensure_ascii=False,indent=2),encoding='utf8')
    print(json.dumps(out,ensure_ascii=False))


if __name__=='__main__':main()
