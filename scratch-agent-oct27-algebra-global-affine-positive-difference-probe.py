"""New actual AC3 source plus cross-residue PD compilation, with optional IR."""
from fractions import Fraction
from pathlib import Path
import importlib.util
import json
import time

spec = importlib.util.spec_from_file_location('ir', 'scratch-agent-oct27-algebra-global-iterated-ready-staircase-check.py')
ir = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ir)
spec = importlib.util.spec_from_file_location('pd', 'scratch-agent-oct27-algebra-global-positive-difference-word-probe.py')
pd = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pd)


def ready_adjoin(w, x, H):
    assert 2*x >= w[2*x % H] and 3*x >= w[3*x % H]
    return [min(w[s], x+w[(s-x) % H]) for s in range(H)]


def source(H, t):
    B = 1 << t
    cap = H*(H-1)
    places = set()
    power2 = B
    while power2 < cap:
        p = power2
        while p < cap:
            places.add(p)
            p *= 3
        power2 *= 2
    return [H+1+p for p in sorted(places, reverse=True)]


def construct(h, t, prep, policy):
    H = 1 << h
    w = [s*(H+1) for s in range(H)]
    word = []
    if prep:
        for k in range(1, prep+1):
            expected = ir.exact_apery(H, k)
            for r in sorted({(H*x.numerator+x.denominator-1)//x.denominator
                             for x, value in ir.jumps(k)
                             if (H*x.numerator+x.denominator-1)//x.denominator < H}):
                gap = expected[r]
                if gap < w[r]:
                    w = ready_adjoin(w, gap, H)
                    word.append(gap)
            assert w == expected
    prep_count = len(word)
    oldword = source(H, t)
    cross = 0
    for index, d in enumerate(oldword):
        assert 2*d >= w[2*d % H] and 3*d >= w[3*d % H]
        if d >= w[d % H]:
            continue
        candidates = [x for x in pd.ready_minima(w, H)
                      if d >= x and d-x >= w[(d-x) % H]]
        assert candidates
        if policy == 'smallest':
            x = min(candidates)
        elif policy == 'cover':
            unheld = [g for g in oldword[index:] if g < w[g % H]]
            x = max(candidates, key=lambda x: (
                sum(g >= x and g-x >= w[(g-x) % H] for g in unheld), -x))
        else:
            raise ValueError(policy)
        cross += (d-x) % H != 0
        w = ready_adjoin(w, x, H)
        assert d >= w[d % H]
        word.append(x)
    # All affine radix roots really retained at the common source endpoint.
    B = 1 << t
    U = H+1
    P = 1
    weighted = U+(B-1)*(2*U)
    while P*B < H:
        P *= B
        assert U+P >= w[(U+P) % H]
        weighted += (B-1)*(U+P)
    C = max(w)-H+1
    assert C <= weighted-H+1
    return dict(h=h,t=t,prep_layers=prep,policy=policy,source_gaps=len(oldword),
                prep_passes=prep_count,total_passes=len(word),cross=cross,
                exact_conductor=C,affine_conductor=weighted-H+1,word=word)


def main():
    results = []
    for h in (8,10,12,14):
        for t in (max(2,h.bit_length()-1), max(2,2*h//5)):
            for prep in (0, max(1,h.bit_length()-2)):
                for policy in ('smallest','cover'):
                    started = time.monotonic()
                    result = construct(h,t,prep,policy)
                    results.append(result)
                    print(json.dumps({k:v for k,v in result.items() if k != 'word'} |
                                     dict(seconds=time.monotonic()-started)),flush=True)
    Path(__file__).with_suffix('.json').write_text(json.dumps(dict(
        scope='new affine source and real PD sharing, no old audits',results=results),indent=2)+'\n')


if __name__ == '__main__':
    main()
