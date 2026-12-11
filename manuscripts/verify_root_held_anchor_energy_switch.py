"""Independent verification of new533 finite anchor envelopes and switches."""
from pathlib import Path
from fractions import Fraction as F
from itertools import permutations, product
from math import gcd,lcm
from random import Random
import json
from scratch_root_held_anchor_energy_switch import (
    maximum_sorted_Q,centroid_block_witness,held_anchor_atom_cap,
    retained_frame_word_bound,
)
from scratch_root_nested_atom_rank_transport import universal_atom_caps,uniform_word_bound


def held(x,g):return all(x[i]<x[i+g] for i in range(len(x)-g))
def Q(x):return sum((i-v)**2 for i,v in enumerate(x))


def E(x,d):
    total=0
    for r in range(min(d,len(x))):
        a=x[r::d];ranks={v:j for j,v in enumerate(sorted(a))}
        total+=sum((j-ranks[v])**2 for j,v in enumerate(a))
    return d*total//2


def run(x,word):
    cur=list(x);W=C=B=0;checkpoints=[tuple(x)];costs=[]
    for g in word:
        w=c=b=0
        for outer in range(g,len(cur)):
            b+=1;v=cur[outer];j=outer
            while j>=g:
                c+=1
                if cur[j-g]<v:break
                cur[j]=cur[j-g];j-=g;w+=1
            cur[j]=v
        W+=w;C+=c;B+=b;costs.append((w,c,b));checkpoints.append(tuple(cur))
    return tuple(cur),W,C,B,checkpoints,costs


def closure(n,prefix):
    flags=[True]+[False]*(n-1)
    for v in range(1,n):flags[v]=any(g<=v and flags[v-g] for g in prefix)
    return flags


def cap(n,e,flags):
    best=universal_atom_caps(n,e)['energy']
    for q in range(e,n,e):
        if flags[q]:best=min(best,held_anchor_atom_cap(n,q,e))
    return best


def transition(n,e,f,aa,bb,flags):
    z=lcm(e,f)
    cf=cap(n,f,flags);cz=cap(n,z,flags)
    rf=min(cf,universal_atom_caps(n,f)['energy']-universal_atom_caps(n,z)['energy'])
    return min(bb*cf,max(F(0),bb-aa)*cz+bb*rf)


def main():
    rng=Random(533);out=dict(status='passed')
    inputs=entries=tables=0
    for n in range(1,9):
        maxima=[0]*(n+2)
        for x in permutations(range(n)):
            value=Q(x);inputs+=1
            for m in range(1,n+2):
                if held(x,m):
                    assert value<=maximum_sorted_Q(n,m)
                    maxima[m]=max(maxima[m],value);entries+=1
        for m in range(1,n+2):
            assert maxima[m]==maximum_sorted_Q(n,m)
            tables+=1
    out.update(exhaustiveOrdinaryPermutations=inputs,allAdmissibleAnchorInputs=entries,
               exactAllInputMaximumQTables=tables)
    sources=0
    for n in range(0,101):
        for m in range(1,41):
            src=centroid_block_witness(n,m)
            assert src['status']=='EXACT_ALL_INPUT_ANCHOR_Q_EXTREMIZER'
            assert tuple(sorted(src['input']))==tuple(range(n))
            assert held(src['input'],m) and Q(src['input'])==maximum_sorted_Q(n,m)
            sources+=1
    out['explicitCentroidBlockExtremizers']=sources
    # Enumerate all whole-block orders independently beyond all-input tiny cases.
    block_orders=0
    for n in range(1,13):
        for m in range(1,min(n,7)+1):
            maximum=0
            for order in permutations(range(m)):
                x=[None]*n;key=0
                for r in order:
                    for site in range(r,n,m):x[site]=key;key+=1
                maximum=max(maximum,Q(x));block_orders+=1
            assert maximum==maximum_sorted_Q(n,m)
    out['independentWholeBlockOrders']=block_orders
    conditional=attainers=0
    for n in range(1,8):
        for x in permutations(range(n)):
            for q in range(1,n+2):
                if not held(x,q):continue
                for e in range(1,q+1):
                    if q%e:continue
                    assert E(x,e)<=held_anchor_atom_cap(n,q,e)
                    conditional+=1
        for q in range(1,n+3):
            for e in range(1,q+1):
                if q%e:continue
                x=[None]*n;offset=0
                for r in range(min(n,e)):
                    sites=list(range(r,n,e))
                    local=centroid_block_witness(len(sites),q//e)['input']
                    for site,v in zip(sites,local):x[site]=offset+v
                    offset+=len(sites)
                assert held(x,q) and E(x,e)==held_anchor_atom_cap(n,q,e)
                attainers+=1
    out.update(exactConditionalLocalEnergyChecks=conditional,
               explicitConditionalEnergyAttainers=attainers)

    switch_checks=0
    for n in range(1,7):
        for x in permutations(range(n)):
            vals={e:E(x,e) for e in range(1,n+2)}
            for _ in range(8):
                e=rng.randrange(1,n+2);f=rng.randrange(1,n+2);z=lcm(e,f)
                aa=F(rng.randrange(1,6),rng.randrange(1,8))
                bb=F(rng.randrange(1,6),rng.randrange(1,8))
                ez=vals.get(z,0)
                actual=bb*vals[f]-aa*vals[e]
                assert actual==(bb-aa)*ez+bb*(vals[f]-ez)-aa*(vals[e]-ez)
                flags=[True]+[False]*(n-1)
                assert actual<=transition(n,e,f,aa,bb,flags)
                switch_checks+=1
    out['exactSignedLcmFrameSwitches']=switch_checks

    words=histories=frame_switches=0
    for n in range(2,17):
        for _ in range(22):
            word=tuple(rng.randrange(1,n) for _ in range(rng.randrange(1,7)))
            proof=retained_frame_word_bound(n,word)
            assert proof['status']=='PROVED_RETAINED_FRAME_WORD_BOUND'
            path=proof['frame_path'];words+=1
            value=F(cap(n,path[0],closure(n,())),word[0])
            for t in range(len(word)-1):
                value+=transition(n,path[t],path[t+1],F(1,word[t]),F(1,word[t+1]),closure(n,word[:t+1]))
            assert value==proof['raw_frame_upper']
            for repeat in range(3):
                x=list(range(n));rng.shuffle(x)
                y,W,C,B,states,costs=run(x,word)
                assert W<=proof['moves_upper'] and C<=proof['comparisons_upper']
                assert W+C+B<=proof['total_upper'] and B==proof['scans']
                excess=F(0)
                exact=F(E(states[0],path[0]),word[0])-F(E(states[-1],path[-1]),word[-1])
                for t,(g,e) in enumerate(zip(word,path)):
                    assert g%e==0
                    local=F(E(states[t],e)-E(states[t+1],e),g)-costs[t][0]
                    assert local>=0 and local.denominator==1
                    excess+=local
                    if t+1<len(word):
                        switch=F(E(states[t+1],path[t+1]),word[t+1])-F(E(states[t+1],e),g)
                        assert switch<=transition(n,e,path[t+1],F(1,g),F(1,word[t+1]),closure(n,word[:t+1]))
                        exact+=switch;frame_switches+=1
                assert exact-excess==W
                histories+=1
    empty=retained_frame_word_bound(1,())
    assert empty['moves_upper']==empty['total_upper']==0
    out.update(fixedWordAnalysisCertificates=words,independentActualWordHistories=histories,
               actualPersistentAnchorSwitches=frame_switches)
    # A valid retained frame revives after the running gcd has already become1.
    word=(5,8,4,6,9,1);new=retained_frame_word_bound(12,word)
    old=uniform_word_bound(12,word)
    assert new['frame_path']==(5,8,4,6,1,1)
    assert gcd(12,word[0])==1 and new['frame_path'][1]>1
    assert new['raw_frame_upper']==168 and new['moves_upper']==56<old['moves_upper']==66
    out['strictPersistentAnchorFiniteCertificate']=1
    out['exampleNewMoveUpper']=56;out['examplePreviousNestedMoveUpper']=66
    # The small-N-only single excess-clock candidate was never registered.
    x=(18,0,13,2,6,8,1,9,3,16,4,14,7,21,12,11,23,22,17,5,20,10,19,15)
    y=run(x,(11,))[0];d=4
    H=lambda a:sum(max(0,a[i]-a[j]-1) for i in range(len(a)) for j in range(i+1,len(a)) if (j-i)%d==0)
    birth=F(E(y,d)-E(x,d),d);loss=H(x)-H(y)
    assert birth>loss
    out['rejectedSingleClockCalibration']=dict(localHalfQBirth=int(birth),clockLoss=loss)
    huge=0
    for exponent in (100,1000,10000):
        n=2**exponent+7;m=2**(exponent//2)+3
        value=maximum_sorted_Q(n,m)
        assert 0<=value<=n*(n*n-1)//3 and value%2==0
        assert held_anchor_atom_cap(n,6*m,3)<=universal_atom_caps(n,3)['energy']
        huge+=1
    out['hugeScalarExactEnergyCases']=huge
    unknowns=[centroid_block_witness(100,3,max_size=1),
              retained_frame_word_bound(100,(7,3,1),max_size=5),
              retained_frame_word_bound(100,(7,3,1),max_work=1)]
    assert all(u['status']=='UNKNOWN' and u.get('input') is None and u.get('moves_upper') is None for u in unknowns)
    out['unknownWithoutPartialCertificates']=len(unknowns)
    rejects=0
    for thunk in [lambda:maximum_sorted_Q(-1,3),lambda:maximum_sorted_Q(5,0),
                  lambda:held_anchor_atom_cap(5,3,2),lambda:retained_frame_word_bound(5,(5,))]:
        try:thunk()
        except ValueError:rejects+=1
    assert rejects==4
    out['invalidClaimsRejected']=rejects
    Path('scratch-root-held-anchor-energy-switch-audit.json').write_text(
        json.dumps(out,ensure_ascii=False,indent=2),encoding='utf8')
    print(json.dumps(out,ensure_ascii=False))


if __name__=='__main__':main()
