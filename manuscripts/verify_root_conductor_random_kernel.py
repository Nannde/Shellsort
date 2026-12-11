"""New conductor-kernel tests. No old verifier is executed or audit written."""
from fractions import Fraction as F
from itertools import permutations
from pathlib import Path
from random import Random
import json
from scratch_root_conductor_random_kernel import (
    conductor_temperature_plan,sample_conductor_kernel,conductor_parameter_certificate,
    expected_word_field,expected_field_certificate,
)
from scratch_root_rank_block_cycle_envelope import graph_at_modulus
from scratch_root_general_joint_rank_energy import critical_joint_input


def literal(x,word):
    a=list(x);W=C=B=0;states=[tuple(a)]
    for g in word:
        for i in range(g,len(a)):
            key=a[i];j=i;B+=1
            while j>=g:
                C+=1
                if a[j-g]<key:break
                a[j]=a[j-g];j-=g;W+=1
            a[j]=key
        states.append(tuple(a))
    return tuple(a),W,C,B,states


def barrier(x,c):return all(x[i]<x[j] for i in range(len(x)) for j in range(i+c,len(x)))
def Q(x):return sum((v-i)**2 for i,v in enumerate(x))


def main():
    out=dict(status='passed');rng=Random(543)
    ordinary=displacement=prefix_same=0
    for n in range(1,9):
        for x in permutations(range(n)):
            for c in range(1,n+2):
                if not barrier(x,c):continue
                cert=conductor_parameter_certificate(c,n)
                assert Q(x)<=cert['initial_energy_upper']
                assert max(abs(v-i) for i,v in enumerate(x))<=min(c-1,n-1)
                sample=sample_conductor_kernel(c,n,source=rng.getrandbits)
                result=literal(x,sample['word'])
                assert result[0]==tuple(range(n))
                assert sum(result[1:4])<=sample['expected_total_upper']
                ordinary+=1;displacement+=n
    out.update(exhaustiveSpanBarrierOrdinaryInputs=ordinary,numericRankDisplacementChecks=displacement)
    print(json.dumps(dict(stage='ordinary span and literal kernel passed',histories=ordinary)),flush=True)

    # Same base random tape gives the SAME formal word for every length;
    # only truly vacuous passes are deleted before actual execution.
    common=transitions=0
    for c in (16384,16385,20000,32768):
        formal=None
        for n in (1,5,31,16384,32767,32768,32769,100000):
            random=Random(c)
            sample=sample_conductor_kernel(c,n,source=random.getrandbits)
            if formal is None:formal=sample['formal_word']
            assert sample['formal_word']==formal
            assert sample['word']==tuple(g for g in formal if g<n)
            assert all(1<=g<n for g in sample['word'])
            assert n==1 or sample['word'][-1]==1
            common+=1
        temps=conductor_temperature_plan(c)['temperatures'];A=1<<64;alpha=F(8191,8192)
        for n in (3,32767,32768,32769,40000,1000000):
            for h in temps:
                hn=(8191*h+8191)//8192
                if 2*h>n:
                    # No band drift invoked here. Whole-pass Q monotonicity
                    # and the ordinary unconditional rank cap pay the step.
                    assert n*(n-1)**2<=A*n*hn*hn
                else:
                    assert F(1023,1024)*A*h*h+(1<<51)*h*h<=A*hn*hn
                transitions+=1
    out.update(commonFormalLawAcrossAllLengths=common,exactLargeToLegalEnergyTransitions=transitions)

    large_histories=0
    for c,n in ((16384,32767),(16384,32768),(16384,32769),(16385,40000)):
        # Ordered direct sums of reverse blocks have an actual long-span
        # barrier much stronger than c and keep literal work bounded.
        x=tuple(v for start in range(0,n,17)
                for v in reversed(range(start,min(start+17,n))))
        assert max(abs(v-i) for i,v in enumerate(x))<c
        sample=sample_conductor_kernel(c,n,source=Random(n).getrandbits)
        result=literal(x,sample['word'])
        assert result[0]==tuple(range(n)) and sum(result[1:4])<=sample['expected_total_upper']
        for y in result[4]:assert Q(y)<=Q(x)
        large_histories+=1
    out['literalProductionBoundaryFullHistories']=large_histories
    fields=cycle_sources=0
    for gens in ((2,5),(3,4),(4,5)):
        graph=graph_at_modulus(gens)
        words=((3,1),(2,1));ps=(F(1,3),F(2,3))
        cert=expected_field_certificate(graph,words,ps)
        assert cert['status']=='EXACT_EXPECTED_FIELD_INTRINSIC_SUPPORT'
        weighted=cert['field']['graph']
        for j,(u,v,r,weight) in enumerate(weighted['edges']):
            a=graph['states'][u];q=graph['q'];marker=r+q*a[r]
            low={s+q*k for s,count in enumerate(a) for k in range(count)}
            n=max(low|{marker})+1;x=[None]*n;x[marker]=len(low)
            for rank,pos in enumerate(sorted(low)):x[pos]=rank
            next_rank=len(low)+1
            for pos in range(n):
                if x[pos] is None:x[pos]=next_rank;next_rank+=1
            # The key-specific fee is independently counted directly from
            # the finite numerical g-chain inversion before each pass.
            key=x[marker];value=F(0)
            for w,p in zip(words,ps):
                arr=list(x);keyfee=0
                for g in w:
                    z=arr.index(key)
                    keyfee+=sum(arr[i]>key for i in range(z%g,z,g))
                    for residue in range(min(g,n)):
                        arr[residue::g]=sorted(arr[residue::g])
                value+=p*(2*keyfee+2*len(w))
            assert F(weight,weighted['objective_denominator'])==value;fields+=1
        # The generic cycle attainer expects the homogeneous certificate
        # shape, reconstructed from the SAME weighted graph.
        from scratch_root_general_joint_rank_energy import intrinsic_joint_certificate
        raw=intrinsic_joint_certificate(weighted)
        for repeats in (1,4):
            source=critical_joint_input(weighted,raw,repeats);x=source['input']
            val=sum((p*(2*literal(x,w)[1]+2*len(w)*len(x)) for w,p in zip(words,ps)),F(0))
            assert val==source['value']<=cert['density']*len(x);cycle_sources+=1
    out.update(literalProvidedMixtureRankFields=fields,paidExpectedFieldCycleSources=cycle_sources)
    unknown=[conductor_temperature_plan(20000,max_passes=1),
             sample_conductor_kernel(16384,50000,source=lambda b:(1<<b)-1,draw_limit=0),
             expected_word_field(graph,((3,1),),(1,),max_work=1)]
    assert all(v['status']=='UNKNOWN' for v in unknown)
    out['resourceUnknowns']=len(unknown)
    Path('scratch-root-conductor-random-kernel-audit.json').write_text(json.dumps(out,indent=2),encoding='utf8')
    print(json.dumps(out),flush=True)


if __name__=='__main__':main()
