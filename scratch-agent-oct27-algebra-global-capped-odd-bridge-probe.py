"""Uniform-output legal hybrid: use cheap 3-parent iff OP envelope survives.

Every trigger depends only on arithmetic parameters. No input is sampled.
This file counts full compiled helpers, not merely endpoint requests.
"""
from pathlib import Path
import json
from math import ceil, log2


def ceiling(a, b):
    return (a+b-1)//b


def construct(h, t):
    H = 1 << h
    B = 1 << t
    p, ell = B-3, B+3
    J, power = 0, 1
    while power < H:
        power *= p
        J += 1
    depth, power = 0, 1
    while power < ell:
        power *= 3
        depth += 1
    envelope = [(1 << v)*(1 << ceiling(h-v,t)) for v in range(h)]
    previous = [1 << v for v in range(h)]
    old_c = 1
    inv = pow(-p, -1, H)
    bridges = cheap = 0
    bridges_by_v = [0]*h
    for row in range(1, J+1):
        c = old_c*inv % H
        current = [0]*h
        residues = [c*(1 << v) % H for v in range(h)]
        for v in reversed(range(h)):
            r = residues[v]
            rn = residues[v+1] if v+1<h else 0
            rf = residues[v+t] if v+t<h else 0
            ro = old_c*(1 << v) % H
            qn = current[v+1] if v+1<h else 0
            qf = current[v+t] if v+t<h else 0
            k2 = (2*r-rn)//H
            k3 = (3*r-ro-rf)//H
            kell = (ell*r-ro-2*rf)//H
            assert 2*r-rn == k2*H
            assert 3*r-ro-rf == k3*H
            assert ell*r-ro-2*rf == kell*H
            candidate = max(1,ceiling(qn-k2,2),ceiling(previous[v]+qf-k3,3))
            if candidate <= envelope[v]:
                current[v] = candidate
                cheap += 1
            else:
                current[v] = max(1,ceiling(qn-k2,2),
                                 ceiling(previous[v]+2*qf-kell,ell))
                assert current[v] <= envelope[v]
                bridges += 1
                bridges_by_v[v] += 1
        previous, old_c = current, c
    return {'h':h,'t':t,'rows':J,'kernel_depth':depth,
            'cheap_nodes':cheap,'bridge_nodes':bridges,
            'actual_pass_bound':cheap+depth*bridges,
            'all_oddparent_pass_bound':h*J*depth,
            'bridge_fraction':bridges/(cheap+bridges),
            'bridges_by_valuation':bridges_by_v,
            'endpoint_q_odd':previous[0], 'endpoint_envelope_odd':envelope[0]}


def main():
    results = []
    for h in (16,24,32,48,64,96,128,192,256,384,512,768,1024):
        t = max(3,min(h,h.bit_length()-1))
        result = construct(h,t)
        results.append(result)
        print(json.dumps({key:value for key,value in result.items()
                          if key not in ('bridges_by_valuation','endpoint_q_odd',
                                         'endpoint_envelope_odd')}),flush=True)
    Path(__file__).with_suffix('.json').write_text(json.dumps({
        'scope':'fixed uniform-output hybrid arithmetic; no subquadratic fee proved',
        'results':results},indent=2)+'\n',encoding='utf8')


if __name__=='__main__':
    main()
