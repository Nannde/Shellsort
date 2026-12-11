"""Pricing an intentionally incomplete independent-lag tail relaxation.

Every lag keeps its real reverse-input two-rank matrix until retained
semigroup sortedness clears it. All tail monotonicities hold individually;
cross-lag common permutation and actual chain-height transition omitted.
Never a real cost lower or actual trajectory.
"""
from pathlib import Path
import importlib.util
import json

ROOT=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('candidate',ROOT/'scratch-root-burst-gap-candidate-experiment.py')
c=importlib.util.module_from_spec(spec);spec.loader.exec_module(c)


def price(n,Q):
    reach=1;mask=(1<<n)-1;total=0;rows=[]
    for q in Q:
        bits=reach.to_bytes((n+7)//8,'little')
        holes=[L for L in range(q,n,q) if not (bits[L//8]>>(L%8)&1)]
        charge=sum(n-L for L in holes);total+=charge
        current=q
        while current<n:
            reach|=(reach<<current)&mask
            current*=2
        after=reach.to_bytes((n+7)//8,'little')
        assert all((after[L//8]>>(L%8))&1 for L in range(q,n,q))
        rows.append(dict(q=q,chargedLagCount=len(holes),charge=charge))
    assert reach==mask
    return total,rows


def main():
    rows=[]
    for H in range(8,21,2):
        n=1<<H;Q,params=c.candidate(n);B=sum(n-q for q in Q)
        P,stages=price(n,Q)
        row=dict(n=n,H=H,gaps=Q,parameters=params,scans=B,
                 relaxedCharge=P,relaxedToScan=P/B,stages=stages)
        rows.append(row)
        print(json.dumps({k:v for k,v in row.items() if k not in ('gaps','parameters','stages')}),flush=True)
    # Exact reverse state at each fixed L or all-zero state obeys every tail
    # contraction and linked fourcorner nonnegativity, but not actualheight
    # transition or global permutation compatibility.
    result=dict(rows=rows,scope='Relaxation certificate price only, not actual Shellsort lower.')
    (ROOT/'scratch-root-burst-arithmetic-tail-relaxation.json').write_text(json.dumps(result,indent=2),encoding='utf-8')


if __name__=='__main__':main()
