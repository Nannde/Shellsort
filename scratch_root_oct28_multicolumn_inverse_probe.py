"""Diagnostic unchanged periodic sources under all genuinely active grid columns."""
from pathlib import Path
from math import gcd
import json
from verify_root_oct28_coprime_column_inverse import inverse_states,periodic_pass


def pass_cycles(v,q):
    period=len(v);cycle=period//gcd(period,q)
    up=[0]*period;down=[0]*period
    for a in range(period):
        for r in range(1,cycle):
            b=(a+r*q)%period
            span=v[a]-v[b]-r*q
            count=max(0,-((-span)//(cycle*q)))
            up[a]+=count;down[b]+=count
    out=[None]*period
    for a in range(period):
        shift=up[a]-down[a];dest=(a+q*shift)%period
        assert out[dest] is None
        out[dest]=v[a]-q*shift
    return out,sum(up)


def probe(A,B,m,K):
    period=A**m;P=B**K
    v=inverse_states(period,B,K)[-1]
    assert all(P+v[(i+P)%period]-v[i]>0 for i in range(period))
    rows=[];total=0
    cells=sorted([(A**a*B**b,a,b) for a in range(m) for b in range(K)],reverse=True)
    for q,a,b in cells:
        out,fee=pass_cycles(v,q)
        if period<=64:
            old,oldfee=periodic_pass(v,q)
            assert old==out and oldfee==fee
        total+=fee;v=out
        rows.append(dict(g=q,a=a,b=b,fee=fee))
    assert v==[0]*period
    return dict(A=A,B=B,m=m,K=K,period=period,P=P,period_moves=total,
                moves_per_key=total/period,
                ratio_to_genus_cells=total/(period*((A-1)*(B-1)/2)*m*K),
                column_fees=[sum(r['fee'] for r in rows if r['a']==a)/period for a in range(m)],
                profile=rows)


def main():
    results=[probe(A,B,m,K) for A,B in [(2,3),(4,3),(4,9),(8,9)]
             for m in range(1,4) for K in [1,2,3,5]]
    Path(__file__).with_suffix('.json').write_text(json.dumps(dict(scope='diagnostic only',results=results),indent=2)+'\n')
    for r in results:print(json.dumps({k:v for k,v in r.items() if k!='profile'}))


if __name__=='__main__':main()
