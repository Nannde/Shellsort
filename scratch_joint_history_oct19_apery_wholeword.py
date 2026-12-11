"""One actual periodic Apery input through all lower degree layers.

Unregistered exploratory tool, not an asymptotic upper-bound verifier.
All values are integer lifts x[r+a*q]=b[r]+a*q. Each layer is a
sequence of complete matching passes; no population is reset.
"""
import argparse
import json


def held(b, g):
    q = len(b)
    return all(b[r] <= b[(r+g) % q]+q*((r+g)//q) for r in range(q))


def entry(ell):
    q = 2**ell
    gs = [2**j*3**(ell-j) for j in range(ell)]
    b = [None]*q
    w_at = [None]*q
    for bits in range(q):
        w = sum(g for j, g in enumerate(gs) if bits >> j & 1)
        r = w % q
        assert b[r] is None
        b[r] = r-w+q-1-bits
        w_at[r] = (w, bits)
    assert all(held(b, 2**j*3**(ell+1-j)) for j in range(ell+2))
    return b, w_at


def pass_matching(b, g):
    assert held(b, 2*g) and held(b, 3*g)
    q = len(b)
    out = b[:]
    moves = 0
    units = 0
    for r in range(q):
        nxt = b[(r+g) % q]+q*((r+g)//q)
        prv = b[(r-g) % q]+q*((r-g)//q)
        src, sink = b[r] > nxt, prv > b[r]
        assert not (src and sink)
        if src:
            delta = b[r]-nxt
            moves += 1
            units += delta == 1
            out[r] = nxt
        elif sink:
            out[r] = prv
    assert held(out, g)
    assert sum(out) == sum(b)
    assert sorted(v % q for v in out) == list(range(q))
    return out, moves, units


def run(ell):
    q = 2**ell
    b, wa = entry(ell)
    total = 0
    layers = []
    for level in range(ell, -1, -1):
        w = 0
        u = 0
        for j in range(level+1):
            b, dw, du = pass_matching(b, 2**j*3**(level-j))
            w += dw
            u += du
        if level == ell:
            assert b == [r-wa[r][0]+wa[r][1] for r in range(q)]
        total += w
        layers.append({'level': level, 'moves_per_site': w/q,
                       'units_per_site': u/q})
    assert all(b[r]-r == b[0] for r in range(q))
    return {'ell': ell, 'period': q, 'moves_per_site': total/q,
            'layers': layers}


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--max-level', type=int, default=12)
    args = ap.parse_args()
    for ell in range(1, args.max_level+1):
        print(json.dumps(run(ell)), flush=True)
