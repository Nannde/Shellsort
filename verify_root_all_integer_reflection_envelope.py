"""New independent diagnostics; frozen verifiers/audits are not rerun."""
from itertools import permutations
from pathlib import Path
from random import Random
import json
from scratch_root_all_integer_reflection_envelope import (
    full_connector,single_reflection_state,reference_state,block_choices,library_envelope)
from scratch_root_parameter_free_resonance_connector import (
    literal_pass,literal_word,band_inversions,rank_distance,inversion_count,
    library_envelope as old_envelope)


def independent_pass(x,g):
    out=list(x);W=0
    for r in range(min(g,len(x))):
        values=x[r::g]
        W+=sum(values[i]>values[j] for i in range(len(values)) for j in range(i+1,len(values)))
        out[r::g]=sorted(values)
    return tuple(out),W


def independent_reference(blocks,N):
    left=[];right=[]
    for b,(q,t,kind) in enumerate(blocks):
        if kind=='E':
            left.extend((b,-r,u) for u in range(t) for r in range(q))
            right.extend((b,-r,u) for u in range(t,2*t) for r in range(q))
        else:
            assert t==1
            left.extend((b,-r,1) for r in range(q))
            right.extend((b,-r,0) for r in range(q))
    keys=left+right;labels={k:r for r,k in enumerate(sorted(keys))}
    return tuple(labels[k] for k in keys)+tuple(range(len(keys),N))


def all_portfolios(H):
    if H==0:
        yield ();return
    for n in range(1,H+1):
        for choice in block_choices(n):
            for rest in all_portfolios(H-n):yield (choice,)+rest


def main():
    rng=Random(50720261016)
    count=dict(singleIntegerSources=0,singleCheckpointSlots=0,independentPasses=0,
               childInversionGraphs=0,heterogeneousSources=0,mixedParitySources=0,
               allMacroOrders=0,macroSuffixPasses=0,exactLibraryMinima=0,
               dpBellmanSteps=0,dpReferenceChanges=0,chargedWholeWords=0,
               exhaustiveOriginalInputs=0,oldLibraryDominations=0,
               paidArbitraryPrefixes=0,terminalRefunds=0,
               allStageOldLibraryDominations=0,longChainSourcePasses=0,
               genuinelyOlderNoopPasses=0)
    for q in range(1,181):
        for kind in ('E','D'):
            for H in (q,2*q+1):
                state=single_reflection_state(q,kind,H,0)['state'];word=full_connector(H)
                W=0
                for j,g in enumerate(word,1):
                    a=g-H;nextstate,w,c,b=literal_pass(state,q+a)
                    assert (nextstate,w)==independent_pass(state,q+a)
                    spec=single_reflection_state(q,kind,H,j)
                    assert nextstate==spec['state'] and W+w==spec['paid']
                    assert spec['paid']+spec['remaining']==(q//2 if kind=='E' else (q+1)//2)
                    assert c==b==max(q-a,0)
                    count['singleCheckpointSlots']+=2*q
                    count['independentPasses']+=1
                    state=nextstate;W+=w
                    if q<=40:
                        s=spec['child_start'];k=spec['child_size']
                        for i in range(q):
                            for r in range(i,q):
                                want=(s<=i<=r<s+k and (i<r or kind=='D'))
                                assert (state[i]>state[q+r])==want
                        count['childInversionGraphs']+=1
                assert band_inversions(state,q)==0
                assert W==(q//2 if kind=='E' else (q+1)//2)
                count['singleIntegerSources']+=1
    portfolios=[((3,1,'E'),(5,1,'D'),(4,2,'E'),(1,1,'D')),
                ((7,1,'E'),(2,3,'E'),(11,1,'D')),
                ((1,1,'D'),),((1,3,'E'),)]
    for _ in range(180):
        blocks=[]
        for _ in range(rng.randrange(1,6)):
            if rng.randrange(3):blocks.append((rng.randrange(1,20),1,rng.choice(('E','D'))))
            else:blocks.append((1<<rng.randrange(5),rng.randrange(1,5),'E'))
        portfolios.append(tuple(blocks))
    for blocks in portfolios:
        H=sum(q*t for q,t,k in blocks)
        for tail in (0,1,H//3):
            N=2*H+tail;init=reference_state(blocks,N=N)
            x=init['reference'];assert x==independent_reference(blocks,N)
            total=0
            for stage,g in enumerate(full_connector(H),1):
                after,w,c,b=literal_pass(x,g)
                assert (after,w)==independent_pass(x,g)
                exact=reference_state(blocks,N=N,stage=stage)
                assert after==exact['reference']
                total+=w;assert total==exact['paid']
                assert total+exact['remaining']==init['remaining']
                assert c==b==N-g
                count['independentPasses']+=1;x=after
            assert total==init['remaining']
            assert total<=sum((q*t+1)//2 for q,t,k in blocks)
            for g in range(H,2*H):
                assert all(x[i]<x[i+g] for i in range(N-g))
                count['allMacroOrders']+=1
            suffix=tuple(rng.randrange(H,2*H) for _ in range(12))+(H,H)
            post=literal_word(x,suffix)
            assert post['output']==x and post['W']==0 and post['C']==post['B']
            count['macroSuffixPasses']+=len(suffix)
            count['heterogeneousSources']+=len(blocks)>1
            count['mixedParitySources']+=len({q%2 for q,t,k in blocks})>1
    for H in range(1,7):
        N=2*H+(H%2);word=full_connector(H);allrefs=[]
        for blocks in all_portfolios(H):
            state=independent_reference(blocks,N);states=[state];fees=[]
            for g in word:
                state,w=independent_pass(state,g);states.append(state);fees.append(w)
            allrefs.append((states,fees))
        for _ in range(7):
            x=list(range(N));rng.shuffle(x);x=tuple(x)
            for stage in range(len(word)+1):
                for a,b in ((1,1),(1,0),(2,1)):
                    target=min(a*rank_distance(x,states[stage])+b*sum(fees[stage:])
                               for states,fees in allrefs)
                    dp=library_envelope(x,H,a,b,stage)
                    assert dp['value']==target
                    assert dp['transitions']<=4*H*H
                    count['exactLibraryMinima']+=1
    # All original inputs for small N: one common fixed word, no input-law reset.
    for H in range(1,4):
        N=2*H;word=full_connector(H)+(H,2*H-1,H)
        for x in permutations(range(N)):
            before=library_envelope(x,H)
            out=literal_word(x,word)
            end=library_envelope(out['output'],H,stage=len(full_connector(H)))
            assert out['W']+end['value']<=before['value']
            count['exhaustiveOriginalInputs']+=1
    for H in range(2,15):
        N=2*H+(H%3);word=full_connector(H)
        for _ in range(10):
            x=list(range(N));rng.shuffle(x);x=tuple(x)
            initial=[library_envelope(x,H,a,b)['value'] for a,b in ((1,1),(1,0),(2,1))]
            for a,b in ((1,1),(1,0),(2,1)):
                assert library_envelope(x,H,a,b)['value']<=old_envelope(x,H,a,b)['value']
                count['oldLibraryDominations']+=1
            W=C=B=0
            for stage,g in enumerate(word):
                for a,v in ((1,1),(1,0),(2,1)):
                    oldstage=min(stage,len(word)-1)
                    assert library_envelope(x,H,a,v,stage)['value']<=old_envelope(x,H,a,v,oldstage)['value']
                    count['allStageOldLibraryDominations']+=1
                y,w,c,b=literal_pass(x,g)
                old=[library_envelope(x,H,a,v,stage) for a,v in ((1,1),(1,0),(2,1))]
                new=[library_envelope(y,H,a,v,stage+1) for a,v in ((1,1),(1,0),(2,1))]
                assert w+new[0]['value']<=old[0]['value']
                assert c+new[1]['value']<=b+old[1]['value']
                assert w+c+b+new[2]['value']<=2*b+old[2]['value']
                count['dpReferenceChanges']+=old[0]['blocks']!=new[0]['blocks']
                count['dpBellmanSteps']+=1
                x=y;W+=w;C+=c;B+=b
            end=library_envelope(x,H,1,0,len(word))['value']
            for a,v in ((1,1),(1,0),(2,1)):
                assert library_envelope(x,H,a,v,len(word))['value']<=old_envelope(x,H,a,v,len(word)-1)['value']
                count['allStageOldLibraryDominations']+=1
            assert W+end<=initial[0] and C+end<=B+initial[1]
            assert W+C+B+2*end<=initial[2]+2*B
            count['terminalRefunds']+=end>0
            for g in (H,2*H-1,H):
                before=library_envelope(x,H,stage=len(word));y,w,c,b=literal_pass(x,g)
                after=library_envelope(y,H,stage=len(word))
                assert w+after['value']<=before['value']
                count['dpBellmanSteps']+=1;x=y
    fixtures=[]
    for _ in range(160):
        blocks=rng.choice(portfolios);H=sum(q*t for q,t,k in blocks)
        N=2*H+rng.randrange(H+1);ref=reference_state(blocks,N=N)['reference']
        x=list(ref)
        for _ in range(rng.randrange(1,2*N)):
            a=rng.randrange(N-1);i=x.index(a);j=x.index(a+1);x[i],x[j]=x[j],x[i]
        x=tuple(x);prefix=tuple(rng.randrange(1,N) for _ in range(5))
        paid=literal_word(x,prefix);entry=paid['output']
        suffix=tuple(rng.randrange(H,2*H) for _ in range(20))
        word=full_connector(H)+suffix
        out=literal_word(entry,word);base=literal_word(ref,word)
        d=rank_distance(entry,ref);de=rank_distance(out['output'],base['output'])
        assert abs(out['W']-base['W'])+de<=d
        assert abs(out['C']-base['C'])+de<=d
        whole=literal_word(x,prefix+word)
        assert whole['W']==paid['W']+out['W'] and whole['C']==paid['C']+out['C']
        count['chargedWholeWords']+=1;count['paidArbitraryPrefixes']+=1
    # Analytic gap between old and expanded initial potentials on E_(2^m-1).
    for m in range(2,8):
        H=(1<<m)-1;x=independent_reference(((H,1,'E'),),2*H)
        old=old_envelope(x,H)['value'];new=library_envelope(x,H)['value']
        assert new==H//2 and 128*old>=9*H*H
        assert inversion_count(x)==3*H*(H-1)//2
        fixtures.append(dict(H=H,oldPotential=old,newPotential=new,
                             actualMoves=literal_word(x,full_connector(H))['W']))
    for blocks in portfolios[:12]:
        H=sum(q*t for q,t,k in blocks);N=7*H+11
        ref=reference_state(blocks,N=N)
        old=tuple(range(N-1,2*H-1,-1));paid=literal_word(ref['reference'],old)
        assert paid['W']==0 and paid['C']==paid['B']>0
        count['genuinelyOlderNoopPasses']+=len(old)
        act=literal_word(ref['reference'],old+full_connector(H))
        assert act['W']==ref['remaining'] and act['C']==act['B']
        count['longChainSourcePasses']+=len(full_connector(H))
        assert band_inversions(act['output'],H)==0
    # Genuine boundary: no claim for arbitrary non-dyadic multirow sources.
    q=6;t=3;H=q*t
    bad=tuple(2*t*(q-1-r)+u for u in range(2*t) for r in range(q))
    badout=literal_word(bad,full_connector(H))
    assert band_inversions(badout['output'],H)>0
    rejected=0
    try:reference_state(((6,3,'E'),))
    except ValueError:rejected+=1
    assert rejected==1 and count['dpReferenceChanges']>0
    data=dict(status='passed',**count,oddIntegerStrictImprovements=fixtures,
              nonDyadicMultirowRejections=rejected,
              nonDyadicMultirowResidual=band_inversions(badout['output'],H),
              scope='positive all-integer single-row extension and exact orbit envelope; goal open')
    Path('scratch-root-all-integer-reflection-envelope-audit.json').write_text(
        json.dumps(data,ensure_ascii=False,indent=2),encoding='utf8')
    print(json.dumps(data,ensure_ascii=False))


if __name__=='__main__':main()
