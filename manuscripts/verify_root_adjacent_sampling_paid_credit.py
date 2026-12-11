"""Literal independent checks of actual credit occupation along complete words."""
from collections import Counter
from itertools import permutations
from pathlib import Path
from fractions import Fraction
import random,json
from scratch_root_adjacent_sampling_paid_credit import (
    acquisition_inventory,literal_pass,inversions,held,whole_word_certificate)
from verify_root_allN_quantile_block import entries,insert


def independent_sampling(x,q):
    N=len(x);p=q+1;I=W=E=slack=0
    chains=[x[r::q] for r in range(q)]
    for r in range(q):
        for s in range(r+1,q):
            d=s-r;A=chains[r];B=chains[s]
            nf=[sum(A[i]>B[i+c] for i in range(min(len(A),max(0,len(B)-c))))
                for c in range(len(B))]
            nr=[0]+[sum(B[i]>A[i+c] for i in range(min(len(B),max(0,len(A)-c))))
                    for c in range(1,len(A))]
            assert all(a>=b for a,b in zip(nf,nf[1:]))
            assert all(a>=b for a,b in zip(nr[1:],nr[2:]))
            Tf=sum(nf[c] for c in range(d,len(nf),p))
            Tr=sum(nr[c] for c in range(p-d,len(nr),p))
            ef=(q-d)*(nf[d] if d<len(nf) else 0)
            er=d*(nr[p-d] if p-d<len(nr) else 0)
            sf=sum(nf)-p*Tf+ef;sr=sum(nr)-p*Tr+er
            assert sf>=0 and sr>=0
            I+=sum(nf)+sum(nr);W+=Tf+Tr;E+=ef+er;slack+=sf+sr
    return I,W,E,slack


def actual_pair_lineage_transport(x,g,q):
    a=list(x);origin={v:i for i,v in enumerate(x)};T=0;seen=set()
    for i in range(g,len(a)):
        j=i
        while j>=g and a[j-g]>a[j]:
            pair=(a[j-g],a[j])
            assert pair not in seen
            seen.add(pair)
            delta=origin[pair[1]]-origin[pair[0]]
            assert delta>0 and delta%g==0
            T+=min(delta//g,q)
            a[j-g],a[j]=a[j],a[j-g];j-=g
    return T


def main():
    a=Counter();rng=random.Random(479)
    for N in range(4,10):
        for q in range(2,min(N-1,6)):
            if N==9 and q>=5:continue
            for x in entries(N,q):
                z=acquisition_inventory(x,q)
                assert independent_sampling(x,q)==(z["I"],z["W"],z["E"],z["samplingSlack"])
                y,W,C,B=literal_pass(x,q+1)
                yy,WW,CC=insert(x,(q+1,))
                assert (y,W,C)==(yy,WW,CC)
                Iy=inversions(y)
                assert z["I"]-Iy==W+2*B
                assert z["E"]<=z["Z"] and Iy<=z["J"]
                assert 2*B==(q*W-z["E"]-Iy+z["samplingSlack"])
                assert actual_pair_lineage_transport(x,q+1,q)==z["T"]
                assert 2*B+Iy==z["T"]+z["samplingSlack"]
                assert 8*B>=4*q*W-3*N*q*(q-1)
                a["all_small_actual_acquisition_credits"]+=1
    for N in range(4,9):
        for x in permutations(range(N)):
            # All source inputs, fixed complete word; an acquired q is real.
            q=2+(N%max(1,N-3))
            if q+1>=N:q=N-2
            word=(q,q+1,1)
            z=whole_word_certificate(x,word)
            assert z["output"]==tuple(range(N))
            a["all_original_complete_word_telescopes"]+=1
    for N in range(6,65):
        for trial in range(12):
            x=list(range(N));rng.shuffle(x)
            q=rng.randrange(2,N-1)
            # Arbitrary orders/repetitions before and after a guaranteed
            # real q,q+1 acquisition; all fees and scans are retained.
            prefix=tuple(rng.randrange(1,N) for _ in range(rng.randrange(5)))
            suffix=tuple(rng.randrange(1,N) for _ in range(rng.randrange(6)))+(1,)
            word=prefix+(q,q+1)+suffix
            z=whole_word_certificate(tuple(x),word)
            assert z["output"]==tuple(range(N))
            a["arbitrary_order_repeat_complete_histories"]+=1
            a["selected_actual_checkpoints"]+=len(z["selected"])
            a["actual_expensive_occupation_discounts"]+=len(z["expensive"])
            a["actual_reserve_clearing_discounts"]+=len(z["clearing"])
    # Expensive actual acquisitions earn a genuinely q-scaled skip credit.
    from scratch_root_anchored_mixed_cyclic_windows import allN_source
    for q in range(2,18):
        N=32*q*q
        x=allN_source(N,q)
        info=acquisition_inventory(x,q)
        y,W,C,B=literal_pass(x,q+1)
        assert W>=Fraction(3,2)*N*(q-1)
        assert B>=Fraction(q,4)*W
        a["growing_expensive_acquisition_credit_examples"]+=1
    for q in range(2,10):
        N=12*q*q
        x=list(allN_source(N,q))
        for r in range(q):x[r::q]=reversed(x[r::q])
        z=whole_word_certificate(tuple(x),(q,q+1,1))
        assert len(z["expensive"])==1
        assert z["expensive"][0]["index"]==1
        assert z["output"]==tuple(range(N))
        assert (2*z["W"]+sum(r["q"]*r["Wactual"] for r in z["expensive"])
                <=2*z["I0"])
        a["paid_original_nonvacuous_expensive_word_discounts"]+=1
    out=dict(scope="same-history adjacent acquisition to actual skip credit and complete-word occupation",
             leanVerified=False,**dict(a))
    Path("scratch-root-adjacent-sampling-paid-credit-audit.json").write_text(
        json.dumps(out,indent=2),encoding="utf-8")
    print(json.dumps(out),flush=True)


if __name__=="__main__":main()
