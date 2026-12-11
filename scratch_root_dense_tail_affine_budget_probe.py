"""Unregistered whole-tail affine probe with an independently calibrated map."""
import json,random,sys
from math import gcd
from pathlib import Path
import numpy as np


def period_pass(v,g):
    q=len(v);v=np.asarray(v,dtype=np.int64)
    K=q//gcd(q,g);r=np.arange(q,dtype=np.int64)[:,None]
    j=np.arange(K,dtype=np.int64)[None,:]
    s=(r+g*j)%q
    numerator=v[:,None]-v[s]-g*j
    crossings=-np.floor_divide(-numerator,g*K)
    displacement=np.sum(crossings,axis=1)
    positions=np.arange(q)+g*displacement
    assert len(set((positions%q).tolist()))==q
    result=np.empty(q,dtype=np.int64)
    result[positions%q]=v-g*displacement
    assert int(result.sum())==int(v.sum())
    fee=int(np.maximum(crossings,0).sum())
    return result,fee


def tail(v):
    out=np.array(v,dtype=np.int64);fees=[]
    for g in range(len(v)-1,0,-1):
        out,w=period_pass(out,g);fees.append(w)
    assert not out.any()
    return sum(fees),fees


def counts_from_slack(s):
    q=len(s);a=[0]*q
    for r in range(q-1):a[r+1]=a[r]+1-s[r]
    assert a[-1]+2-s[-1]==a[0]
    low=min(a);return [x-low for x in a]


def raw_from_slack(s):
    a=counts_from_slack(s);q=len(s)
    return [sum(a)-q*v for v in a]


def random_slack(q,rng):
    bars=sorted(rng.sample(range(2*q),q-1))
    z=[-1]+bars+[2*q]
    s=[z[i+1]-z[i]-1 for i in range(q)]
    assert sum(s)==q+1
    return s


def main():
    rng=random.Random(4812)
    # Calibrate against the frozen independently proved period witness.
    ref=json.loads(Path("scratch-root-arity256-cycle-witness.json").read_text())
    w,fees=tail(ref["initialAffineWindow"])
    assert w==ref["cycleMoves"] and fees==ref["stagePeriodMoves"]
    print("independent arity256 period calibration passed",flush=True)
    results=[]
    for q in map(int,sys.argv[1:]):
        best=-1;bs=None;bf=None
        for trial in range(24):
            slack=random_slack(q,rng)
            w,fees=tail(raw_from_slack(slack))
            if w>best:best=w;bs=slack[:];bf=fees
        current=bs[:];value=best
        for t in range(500):
            nonzero=[i for i,v in enumerate(current) if v]
            i=rng.choice(nonzero);j=rng.randrange(q)
            new=current[:];new[i]-=1;new[j]+=1
            w,fees=tail(raw_from_slack(new))
            if w>=value or rng.random()<.005:
                current=new;value=w
            if w>best:best=w;bs=new[:];bf=fees
        result=dict(q=q,period_fee=best,density=best/q,
                    density_over_q=best/(q*q),slack=bs,stage_fees=bf,
                    scope="one actual affine periodic source; lower witness only")
        print(json.dumps(result),flush=True);results.append(result)
    Path("scratch-root-dense-tail-affine-budget-probe.json").write_text(
        json.dumps(results,indent=2),encoding="utf-8")


if __name__=="__main__":main()
