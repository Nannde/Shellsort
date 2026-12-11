"""Independent checks of the all-L cyclic proof, literal fees, and paid prefixes."""
from itertools import permutations
from math import comb
from pathlib import Path
from collections import Counter
import json,random
from scratch_root_adjacent_gap_all_heights import (
    cyclic_energy,cyclic_certificate,block_penalty,
    move_maximum,source,source_records,source_comparisons)
from scratch_root_allN_quantile_block import block_input,next_gap_optimum,quantile_orders
from verify_root_allN_quantile_block import entries,insert


def F(p,z):
    return sum(max(z-b*p,0) for b in range(max(0,z//p)+1))


def main():
    a=Counter();rng=random.Random(477)
    for p in range(2,8):
        for z in permutations(range(p)):
            for v in range(p+1):
                c=cyclic_certificate(z,v)
                assert cyclic_energy(z,v)-v*(v-1)*(v+1)//6==c["excess"]
                assert all(t>=0 for t in c["removals"])
                a["all_small_cyclic_certificates"]+=1
    # All block orders, all residue classes of chain length modulo q+1.
    for q in range(2,8):
        for L in range(2,2*(q+1)+3):
            N=q*L;g=q+1;M=move_maximum(q,L)
            for o in permutations(range(q)):
                b=block_input(N,q,o)
                _,w,c=insert(b,(g,))
                cert=block_penalty(o,L)
                assert M-w==cert["penalty"]>=0
                a["all_block_penalty_identities"]+=1
            z=next_gap_optimum(N,q,g)
            assert z["status"]=="EXACT" and z["value"]==M
            a["independent_subset_dp_maxima"]+=1
    for q in range(2,38):
        for L in range(2,80):
            p=q+1;N=q*L;g=p;x=source(q,L)
            y,w,c=insert(x,(g,))
            M=sum((q-d)*F(p,L-d) for d in range(1,q))
            assert w==M==move_maximum(q,L)
            records=sum(1 for s in range(min(g,N)) for i in range(s,N,g)
                        if all(x[i]<x[j] for j in range(s,i,g)))
            assert records==source_records(q,L)
            assert c==source_comparisons(q,L)==M+N-records
            if L in (2,q,q+1,2*q+1):
                original=list(x)
                for r in range(q):original[r::q]=reversed(original[r::q])
                restored,w0,c0=insert(original,(q,))
                assert restored==x and w0==c0==q*comb(L,2)
                _,W,C=insert(original,(q,g))
                assert W==w0+M and C==c0+c
                a["same_original_paid_histories"]+=1
            a["literal_source_move_and_record_checks"]+=1
    # All-entry rounding stability: SAME height orders, no independent maxima.
    for N in range(6,10):
        for q in range(2,N//2+1):
            if N%q:continue
            L=N//q;M=move_maximum(q,L);g=q+1
            for x in entries(N,q):
                W=insert(x,(g,))[1];terms=quantile_orders(x,q)
                roundW=sum(t*insert(block_input(N,q,o),(g,))[1] for t,o in terms)
                penalty=sum(t*block_penalty(o,L)["penalty"] for t,o in terms)
                assert M-W==(roundW-W)+penalty and roundW-W>=0
                a["all_entry_stability_identities"]+=1
    for trial in range(500):
        p=rng.randrange(3,40);v=rng.randrange(p+1);z=list(range(p));rng.shuffle(z)
        c=cyclic_certificate(z,v)
        assert c["excess"]==cyclic_energy(z,v)-v*(v-1)*(v+1)//6
        a["larger_cyclic_certificates"]+=1
    # Old congruence-specific §429 is a strict special case.
    for q in range(2,200):
        for m in (1,2,5,19):
            for eps in (0,1):
                L=m*(q+1)-eps
                assert 12*move_maximum(q,L)==q*(q-1)*m*((q+1)*(3*m+1)-6*eps)
                a["old_congruence_formula_recovered"]+=1
    out=dict(scope="all q and all L adjacent-gap acquisition moves; actual records and first-two-pass attainers",
             leanVerified=False,**dict(a))
    Path("scratch-root-adjacent-gap-all-heights-audit.json").write_text(
        json.dumps(out,indent=2),encoding="utf-8")
    print(json.dumps(out),flush=True)


if __name__=="__main__":main()
