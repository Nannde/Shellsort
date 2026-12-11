"""Concrete fixed-word candidates: greedy whole legal coefficient rows.

The arithmetic state is independent of the input. This is a finite search,
not a theorem that its output variance has a uniform exponent saving.
"""
from fractions import Fraction as F
from math import ceil, log2, sqrt
from pathlib import Path
import json
import importlib.util

spec = importlib.util.spec_from_file_location('root_iga',
                                            'scratch_root_oct27_interleaved_geometric_acquisition.py')
iga = importlib.util.module_from_spec(spec)
spec.loader.exec_module(iga)


def stock(w, h):
    H = 1 << h
    gs = [10**40]*h
    for r in range(1, H):
        v = (r & -r).bit_length()-1
        gs[v] = min(gs[v], w[r])
    basis = sum(g*g-4**v for v, g in enumerate(gs))
    green = F(2*sum(w[r]*w[-r % H] for r in range(H)), H)-F(H*H-1, 3)
    return min(F(basis), green), basis, green


def row(w, h, coefficient, branch):
    H = 1 << h
    c = coefficient*pow((3-(1 << branch)) % H, -1, H) % H
    w = w[:]
    word = []
    for v in reversed(range(h)):
        r = c*(1 << v) % H
        floor = max((w[2*r % H]+1)//2, (w[3*r % H]+2)//3, 1)
        gap = r+max(0, (floor-r+H-1)//H)*H
        assert 2*gap >= w[2*r % H] and 3*gap >= w[3*r % H]
        if gap >= w[r]:
            continue
        word.append(gap)
        w = iga.adjoin(w, gap, H)
    return c, w, word


def construct(h, preseed):
    H = 1 << h
    w = [r*(H+1) for r in range(H)]
    word = []
    multiplier = 1
    while multiplier*H < H*(H-1):
        multiplier *= 3
    multiplier //= 3
    while multiplier:
        for v in range(h-1, h-preseed-1, -1):
            gap = multiplier*(H+(1 << v))
            assert 2*gap >= w[2*gap % H] and 3*gap >= w[3*gap % H]
            if gap >= w[gap % H]:
                continue
            word.append(gap)
            w = iga.adjoin(w, gap, H)
        multiplier //= 3
    preseed_passes = len(word)
    c = 1
    budget = ceil(h*h/max(1, log2(h)))+preseed_passes
    rows = []
    while len(word) < budget:
        choices = []
        for t in range(2, h+1):
            candidate, following, additions = row(w, h, c, t)
            if not additions or len(word)+len(additions) > budget:
                continue
            value, basis, green = stock(following, h)
            choices.append((value, len(additions), t, candidate, following,
                            additions, basis, green))
        if not choices:
            break
        value, _, t, c, w, additions, basis, green = min(choices, key=lambda x:x[:3])
        word += additions
        rows.append({'branch': t, 'coefficient': c, 'new_passes': len(additions),
                     'passes': len(word), 'four_stock': str(value),
                     'sigma': sqrt(float(value)/4),
                     'conductor': max(w)-H+1})
    value, basis, green = stock(w, h)
    return {'h':h, 'preseed':preseed, 'budget':budget,
            'preseed_passes':preseed_passes, 'passes':len(word),
            'word':word, 'rows':rows, 'four_basis':basis,
            'four_green':str(green), 'sigma':sqrt(float(value)/4),
            'finite_exponent':log2(sqrt(float(value)/4))/h}


def main():
    results = []
    for h in range(6, 13):
        for preseed in (0, max(1, h.bit_length()-1)):
            result = construct(h, preseed)
            results.append(result)
            print(json.dumps({key: result[key] for key in
                ('h','preseed','passes','sigma','finite_exponent')})
                  + ' branches='+str([r['branch'] for r in result['rows']]), flush=True)
    out = {'scope':'finite fixed actual matching-word search; all first acquisition paid; no asymptotic claim',
           'results':results}
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')


if __name__ == '__main__':
    main()
