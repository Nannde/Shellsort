"""Independent literal checks of rank-kernel sampling and endpoint atom flux."""
from itertools import permutations
from collections import Counter
from pathlib import Path
from math import gcd
import json,random
from scratch_root_rank_residue_sampling_transport import (
    rectangle_kernel,validate_kernel,stock,sampling,swap_change,pass_trace,whole_word,
    rectangle_stock_capacity)
from verify_root_allN_quantile_block import entries,insert


def kernels(N):
    one=[[int(b<a) for a in range(N)] for b in range(N)]
    span=[[max(a-b,0) for a in range(N)] for b in range(N)]
    rect=rectangle_kernel(N,max(0,N//3-1),min(N-1,2*N//3))
    return (one,span,rect)


def independent_sample_diagonals(x,q,g,K):
    d=gcd(q,g);Q=q//d;G=g//d;I=W=E=0
    for phase in range(d):
        y=x[phase::d]
        for r in range(Q):
            for s in range(r+1,Q):
                A=y[r::Q];B=y[s::Q]
                for orient,start in ((0,0),(1,1)):
                    length=len(B) if orient==0 else len(A)
                    vals=[];targets=[]
                    for c in range(start,length):
                        X,Y=(A,B[c:]) if orient==0 else (B,A[c:])
                        val=sum(K[b][a] for a,b in zip(X,Y) if a>b)
                        vals.append(val)
                        dist=c*Q+(s-r if orient==0 else r-s)
                        if dist>0 and dist%G==0:targets.append(c-start)
                    assert all(a>=b for a,b in zip(vals,vals[1:]))
                    I+=sum(vals);W+=sum(vals[k] for k in targets)
                    if targets:
                        k=targets[0]
                        E+=(G-k-1)*vals[k]
                        assert sum(vals)-G*sum(vals[k] for k in targets)+(G-targets[0]-1)*vals[targets[0]]>=0
    return I,W,E


def main():
    A=Counter();rng=random.Random(480)
    for N in range(3,8):
        Ks=kernels(N)
        for K in Ks:validate_kernel(K,N)
        for q in range(1,N):
            for x in entries(N,q):
                for g in range(1,N):
                    d=gcd(q,g)
                    for K in Ks:
                        z=sampling(x,q,g,d,K)
                        I,W,E=independent_sample_diagonals(x,q,g,K)
                        assert I==stock(x,d,K)
                        assert W==z["W"] and I-(g//d)*W+E==z["R"]
                        t=pass_trace(x,g,(d,),K)
                        assert t["V"][d]+stock(t["output"],d,K)==z["T"]+z["R"]
                        assert t["Wf"]==W
                        A["all_small_rank_weighted_sampling"]+=1
    for N in range(2,8):
        for x in permutations(range(N)):
            for i in range(N):
                for j in range(i+1,N):
                    if x[i]<x[j]:continue
                    # Kernels and divisors all share this same actual swap.
                    y=list(x);y[i],y[j]=y[j],y[i]
                    for K in kernels(N):
                        for d in range(1,N):
                            z=swap_change(x,i,j,d,K)
                            assert stock(y,d,K)-stock(x,d,K)==z["delta"]
                            if (j-i)%d==0:
                                assert z["delta"]==-K[x[j]][x[i]]-z["V"]
                            A["rank_endpoint_residue_flux_identities"]+=1
    for N in range(4,29):
        for trial in range(8):
            x=list(range(N));rng.shuffle(x)
            word=tuple(rng.randrange(1,N) for _ in range(5))+(1,)
            atoms=tuple(range(1,min(N,6)))
            u=rng.randrange(N-1);v=rng.randrange(u+1,N)
            K1=rectangle_kernel(N,u,v)
            K2=[[max(a-b,0) for a in range(N)] for b in range(N)]
            K=[[K1[b][a]+K2[b][a] for a in range(N)] for b in range(N)]
            trace=whole_word(tuple(x),word,atoms,K)
            t1=whole_word(tuple(x),word,atoms,K1)
            t2=whole_word(tuple(x),word,atoms,K2)
            assert trace["output"]==tuple(range(N))
            for d in atoms:
                l=trace["ledgers"][d];l1=t1["ledgers"][d];l2=t2["ledgers"][d]
                assert l["W"]+l["T"]+l["R"]==l["rhs"]
                for key in ("W","T","R","initial","final","flux","reserve","otherV","rhs"):
                    assert l[key]==l1[key]+l2[key]
                A["same_history_rank_kernel_mixture_ledgers"]+=1
    # Cut-kernel stock drop is the known binary mass drop, with all middle
    # atom sites counted, not only middle numeric values.
    for N in range(4,19):
        for trial in range(20):
            x=list(range(N));rng.shuffle(x);g=rng.randrange(1,N)
            d=rng.choice([a for a in range(1,g+1) if g%a==0])
            cut=rng.randrange(N-1);K=rectangle_kernel(N,cut,cut+1)
            z=pass_trace(x,g,(d,),K)
            assert z["V"][d]==(g//d-1)*z["Wf"]
            A["exact_binary_cut_calibrations"]+=1
    for N in range(4,40):
        for trial in range(12):
            x=list(range(N));rng.shuffle(x)
            prefix=tuple(rng.randrange(1,N) for _ in range(4))
            y,_,_=insert(x,prefix)
            u=rng.randrange(N-1);v=rng.randrange(u+1,N)
            for d in range(1,min(N,8)):
                cap=rectangle_stock_capacity(y,d,prefix,u,v)
                assert cap["actual"]<=cap["capacity"]
                assert all(r["capacity"]<=r["low"]*r["high"] for r in cap["rows"])
                A["actual_joint_semigroup_rank_residue_capacities"]+=1
    bad=[[0]*4 for _ in range(4)];bad[1][2]=1
    try:validate_kernel(bad,4)
    except ValueError:A["nonupset_kernel_rejected"]+=1
    else:raise AssertionError("invalid kernel")
    out=dict(scope="rank-interval upset weighted divisor sampling, actual endpoint flux and common history",
             leanVerified=False,**dict(A))
    Path("scratch-root-rank-residue-sampling-transport-audit.json").write_text(
        json.dumps(out,indent=2),encoding="utf-8")
    print(json.dumps(out),flush=True)


if __name__=="__main__":main()
