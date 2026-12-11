"""Independent atom sampling, actual lineage and signed rank-residue flux audit."""
from itertools import permutations
from collections import Counter
from pathlib import Path
from math import gcd
import random,json
from scratch_root_divisor_atom_sampling_transport import (
    atom_inversions,sampling,swap_flux,pass_trace,whole_word,time_weighted_identity)
from verify_root_allN_quantile_block import entries,insert


def independent_sampling(x,q,g):
    d=gcd(q,g);Q=q//d;G=g//d;I=W=E=0
    for phase in range(d):
        v=x[phase::d];chains=[v[r::Q] for r in range(Q)]
        for r in range(Q):
            for s in range(r+1,Q):
                A=chains[r];B=chains[s]
                nf=[sum(A[i]>B[i+c] for i in range(min(len(A),max(0,len(B)-c))))
                    for c in range(len(B))]
                nr=[0]+[sum(B[i]>A[i+c] for i in range(min(len(B),max(0,len(A)-c))))
                        for c in range(1,len(A))]
                I+=sum(nf)+sum(nr)
                if G==1:
                    W+=sum(nf)+sum(nr)
                    continue
                # Enumerate target inversions and FIRST sampled diagonals
                # in physical local coordinates, independently of the formula.
                for direction,series,offset in ((0,nf,0),(1,nr,1)):
                    active=[]
                    for c in range(offset,len(series)):
                        distance=c*Q+(s-r if direction==0 else r-s)
                        if distance>0 and distance%G==0:
                            active.append(c)
                    W+=sum(series[c] for c in active)
                    if active:
                        c0=active[0]
                        error=(G-(c0-offset+1))*series[c0]
                        assert error>=0
                        assert sum(series[offset:])-G*sum(series[c] for c in active)+error>=0
                        E+=error
    return I,W,E


def pair_lineage(x,g,Q,G):
    a=list(x);origin={v:i for i,v in enumerate(a)};T=0;seen=set()
    for i in range(g,len(a)):
        j=i
        while j>=g and a[j-g]>a[j]:
            pair=(a[j-g],a[j]);assert pair not in seen;seen.add(pair)
            lag=(origin[pair[1]]-origin[pair[0]])//g
            assert lag>0
            T+=min(G-1,(lag*G+Q-1)//Q-1)
            a[j-g],a[j]=a[j],a[j-g];j-=g
    return T


def main():
    A=Counter();rng=random.Random(4791)
    for N in range(3,9):
        for q in range(1,N):
            if N==8 and q>5:continue
            for x in entries(N,q):
                for g in range(1,N):
                    s=sampling(x,q,g)
                    I,W,E=independent_sampling(x,q,g)
                    assert I==s["I"] and W==s["W"]
                    assert I-s["G"]*W+E==s["R"]
                    assert pair_lineage(x,g,s["Q"],s["G"])==s["T"]
                    y,w,c,B,F=pass_trace(x,g,(s["d"],))
                    yy,ww,cc=insert(x,(g,))
                    assert (y,w,c)==(yy,ww,cc)
                    assert 2*B[s["d"]]+atom_inversions(y,s["d"])==s["T"]+s["R"]
                    A["all_small_gcd_sampling_lineages"]+=1
    for N in range(2,8):
        for x in permutations(range(N)):
            for d in range(1,N):
                for i in range(N):
                    for j in range(i+1,N):
                        if x[i]<x[j]:continue
                        f=swap_flux(x,i,j,d);y=list(x);y[i],y[j]=y[j],y[i]
                        assert atom_inversions(y,d)-atom_inversions(x,d)==f["delta"]
                        A["all_small_rank_residue_swap_fluxes"]+=1
    for N in range(4,45):
        for trial in range(12):
            x=list(range(N));rng.shuffle(x)
            q=rng.randrange(1,N);g=rng.randrange(1,N)
            word=tuple(rng.randrange(1,N) for _ in range(rng.randrange(4)))
            word+=(q,g)+tuple(rng.randrange(1,N) for _ in range(3))+(1,)
            atoms=range(1,min(N,8))
            z=whole_word(tuple(x),word,atoms)
            assert z["output"]==tuple(range(N))
            for d,l in z["ledgers"].items():
                assert l["Winternal"]+l["T"]+l["R"]==l["rhs"]
                A["simultaneous_atom_whole_word_ledgers"]+=1
            # One weighted sum of simultaneous true histories, not separate
            # atom maxima. The divisor coverage is explicitly measured.
            weights={d:rng.randrange(1,5) for d in atoms}
            L=sum(weights[d]*(l["Winternal"]+l["T"]+l["R"])
                  for d,l in z["ledgers"].items())
            R=sum(weights[d]*l["rhs"] for d,l in z["ledgers"].items())
            assert L==R
            A["same_input_weighted_atom_sums"]+=1
            varying=[{d:(rng.randrange(1,5) if d==1 else rng.randrange(5))
                      for d in atoms} for _ in range(len(word)+1)]
            t=time_weighted_identity(z,varying)
            assert t["covered"]
            assert t["paid"]+t["T"]+t["R"]==t["rhs"]
            assert z["W"]+t["T"]+t["R"]<=t["rhs"]
            A["actual_time_weighted_repricing_identities"]+=1
    # Signed cross-atom injections really can be positive; clipping them
    # or treating every non-internal pass as dissipative would be invalid.
    positive=negative=0
    for N in range(4,10):
        for _ in range(150):
            x=list(range(N));rng.shuffle(x)
            i,j=sorted(rng.sample(range(N),2))
            if x[i]<x[j]:x[i],x[j]=x[j],x[i]
            for d in range(2,N):
                f=swap_flux(x,i,j,d)
                if not f["internal"]:
                    positive+=f["delta"]>0;negative+=f["delta"]<0
    assert positive and negative
    A["positive_external_fluxes_observed"]=positive
    A["negative_external_fluxes_observed"]=negative
    out=dict(scope="all gcd divisor atoms, capped actual pair lag and signed whole-history injection",
             leanVerified=False,**dict(A))
    Path("scratch-root-divisor-atom-sampling-transport-audit.json").write_text(
        json.dumps(out,indent=2),encoding="utf-8")
    print(json.dumps(out),flush=True)


if __name__=="__main__":main()
