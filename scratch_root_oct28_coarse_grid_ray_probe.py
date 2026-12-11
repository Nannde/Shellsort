"""Diagnostic exact chronological ray-hole bills for coarse Pratt lattices.

This is an upper certificate, not actual worst moves or an asymptotic fit.
"""
from pathlib import Path
from math import log
import json


def word(n,A,B):
    out=set(); u=1
    while u<n:
        v=u
        while v<n:
            out.add(v); v*=B
        u*=A
    return sorted(out,reverse=True)


def probe(n,A,B):
    reachable=1; mask=(1<<n)-1
    conductor=(A-1)*(B-1)
    Wbound=S=0; profile=[]
    for g in word(n,A,B):
        limit=min((n-1)//g,conductor-1)
        holes=[k for k in range(1,limit+1) if not (reachable>>(k*g))&1]
        bill=sum(n-k*g for k in holes)
        Wbound+=bill; S+=n-g
        profile.append(dict(g=g,holes=len(holes),bill=bill))
        shift=g
        while shift<n:
            reachable=(reachable | (reachable<<shift)) & mask
            shift*=2
    assert reachable==mask
    P=len(profile)
    proxy=n*(P+A*B*log(n)/log(A*B))
    return dict(n=n,A=A,B=B,passes=P,scans=S,ray_move_upper=Wbound,
                average_holes=sum(r['holes'] for r in profile)/P,
                terminal_holes=profile[-1]['holes'],
                proposed_amortized_proxy=proxy,ratio_to_proxy=Wbound/proxy,
                profile=profile)


def main():
    rows=[probe(2**k,A,B) for A,B in [(2,3),(4,9),(8,9),(8,27),(16,27),(16,81)]
          for k in [12,16,20]]
    out=Path(__file__).with_suffix('.json')
    out.write_text(json.dumps(dict(status='diagnostic_only',results=rows),indent=2)+'\n')
    for r in rows:
        print(json.dumps({k:v for k,v in r.items() if k!='profile'}))


if __name__=='__main__':
    main()
