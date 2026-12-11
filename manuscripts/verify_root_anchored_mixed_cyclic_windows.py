"""Independent all-N literal checks; no registered audit is overwritten."""
from itertools import permutations
from collections import Counter
from fractions import Fraction
from pathlib import Path
import random,json
from scratch_root_anchored_mixed_cyclic_windows import (
    certificate,energy,baseline,allN_maximum,allN_source,source_records,
    source_comparisons,first_pass_ceiling,allN_block_penalty)
from scratch_root_allN_quantile_block import (
    block_input,next_gap_optimum,quantile_orders)
from verify_root_allN_quantile_block import entries,insert


def main():
    A=Counter();rng=random.Random(478)
    for p in range(2,8):
        for front in permutations(range(p-1)):
            z=front+(p-1,)
            for v in range(p):
                for a in range(p):
                    c=certificate(z,v,a)
                    assert c["excess"]==energy(z,v,a)-baseline(v,a)>=0
                    assert all(t>=0 for t in c["removal_fees"])
                    A["complete_small_anchored_certificates"]+=1
    for q in range(2,8):
        orders=list(permutations(range(q)))
        # Includes incomplete last rows and each chain-length residue.
        for N in range(q+2,q*(q+3)+1):
            if q==7 and N%3:continue
            M=allN_maximum(N,q)
            for o in orders:
                x=block_input(N,q,o);W=insert(x,(q+1,))[1]
                c=allN_block_penalty(o,N)
                assert M-W==c["penalty"]>=0
                A["complete_block_order_penalties"]+=1
    for q in range(2,12):
        for N in range(q+2,13*q+1):
            opt=next_gap_optimum(N,q,q+1)
            assert opt["status"]=="EXACT"
            assert opt["value"]==allN_maximum(N,q)
            x=allN_source(N,q)
            assert sorted(x)==list(range(N))
            assert all(x[i]<x[i+q] for i in range(N-q))
            y,W,C=insert(x,(q+1,))
            assert W==opt["value"] and C==source_comparisons(N,q)
            # Independently count actual target-chain prefix minima.
            R=sum(all(x[i]<x[j] for j in range(s,i,q+1))
                  for s in range(q+1) for i in range(s,N,q+1))
            assert R==source_records(N,q)
            original=list(x)
            for r in range(q):original[r::q]=reversed(original[r::q])
            restored,W0,C0=insert(original,(q,))
            assert restored==x and W0==C0==first_pass_ceiling(N,q)
            _,W1,C1=insert(original,(q,q+1))
            assert W1==W0+W and C1==C0+C
            assert C1<=W1+N-q-1
            A["independent_allN_subset_optima"]+=1
            A["same_original_paid_histories"]+=1
            A["literal_source_records"]+=1
    for N in range(4,10):
        for q in range(2,min(N-1,6)):
            if N==9 and q>=5:continue
            for x in entries(N,q):
                M=allN_maximum(N,q);W=insert(x,(q+1,))[1]
                terms=quantile_orders(x,q)
                average=sum(t*insert(block_input(N,q,o),(q+1,))[1] for t,o in terms)
                penalty=sum(t*allN_block_penalty(o,N)["penalty"] for t,o in terms)
                assert M-W==average-W+penalty and average-W>=0
                A["complete_small_actual_joint_stability"]+=1
    for trial in range(500):
        p=rng.randrange(3,40);v=rng.randrange(p);a=rng.randrange(p)
        front=list(range(p-1));rng.shuffle(front);z=front+[p-1]
        c=certificate(z,v,a)
        assert c["excess"]>=0
        A["larger_anchored_certificates"]+=1
        q=rng.randrange(2,55);N=rng.randrange(q+2,120*q)
        x=allN_source(N,q);y,W,C=insert(x,(q+1,))
        assert W==allN_maximum(N,q) and C==source_comparisons(N,q)
        A["larger_literal_source_checks"]+=1
    # Prefix and target are genuinely paid on unrestricted originals.
    for N in range(4,8):
        inputs=list(permutations(range(N)))
        for q in range(2,N-1):
            target=first_pass_ceiling(N,q)+allN_maximum(N,q)
            assert max(insert(x,(q,q+1))[1] for x in inputs)==target
            A["complete_unrestricted_two_pass_optima"]+=1
    try:certificate([2,0,1],1,1)
    except ValueError:A["nonmaximum_anchor_rejected"]+=1
    else:raise AssertionError("anchor premise missing")
    out=dict(scope="all N adjacent gaps, mixed-window exact shared defect and paid original",
             leanVerified=False,**dict(A))
    Path("scratch-root-anchored-mixed-cyclic-windows-audit.json").write_text(
        json.dumps(out,ensure_ascii=False,indent=2),encoding="utf-8")
    print(json.dumps(out),flush=True)


if __name__=="__main__":main()
