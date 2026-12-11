"""Actual positive-parent kernels under the new proved original-row caps.

Standalone arithmetic / literal audit. No former main or audit import.
"""
import importlib.util
import json
import math
from random import Random

spec = importlib.util.spec_from_file_location('fresh_rd', 'scratch-agent-oct27b-global-row-decay.py')
rd = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rd)


def adjoin(w, H, g):
    """Exact min-plus closure for one actual newly retained gap."""
    d = math.gcd(H, g)
    L = H//d
    for start in range(d):
        r = start
        value = w[r]
        for _ in range(2*L):
            r = (r+g) % H
            value += g
            if w[r] < value:
                value = w[r]
            else:
                w[r] = value


def build(h, policy='depth'):
    H, B, ell, J, a, _, coefficient, original = rd.program(h, rd.choose_t(h))
    w = [r*(H+1) for r in range(H)]
    actual = []
    modules = []
    rowcounts = [0]*J
    depthhist = [0]*(a+1)
    for j, v, cap, _, _, _, _ in original:
        s = cap % H
        candidates = []
        for depth in range(1, a+1):
            power = 3**depth
            threshold = max(H+1, rd.cd(w[2*s % H], 2),
                            rd.cd(w[power*s % H], power))
            g = s+H*max(1, rd.cd(threshold-s, H))
            if g <= cap:
                candidates.append((depth, g))
        assert candidates
        if policy == 'depth':
            depth, g = min(candidates)
        else:
            depth, g = min(candidates, key=lambda x: (x[1], x[0]))
        assert 2*g >= w[2*g % H] and 3**depth*g >= w[3**depth*g % H]
        before = len(actual)
        for b in range(depth-1, -1, -1):
            z = g*3**b
            if z >= w[z % H]:
                continue
            assert 2*z >= w[2*z % H] and 3*z >= w[3*z % H]
            actual.append(z)
            adjoin(w, H, z)
        assert cap >= w[cap % H] and g >= w[g % H]
        modules.append((g, actual[before:]))
        rowcounts[j-1] += len(actual)-before
        depthhist[depth] += 1
    targets = [H+coefficient*(1 << v) % H for v in range(h)]
    assert all(g >= w[g % H] for g in targets)
    return dict(h=h, t=rd.choose_t(h), rows=J, baseline=h*J*a,
                actual=len(actual), rowcounts=rowcounts, depthhist=depthhist,
                coefficient=coefficient, conductor=max(w)-H+1,
                modules=modules, word=actual, apery=w)


def main():
    results = []
    rng = Random(2710271)
    literal = dict(histories=0, matchingpasses=0, macroendpoints=0,
                   moves=0, comparisons=0, scans=0, paid_entry_total=0)
    for h in range(3, 17):
        policies = ('depth', 'endpoint') if h <= 12 else ('depth',)
        for policy in policies:
            p = build(h, policy)
            results.append({k:v for k,v in p.items() if k not in ('word', 'modules', 'apery')}
                           | dict(policy=policy))
            print(json.dumps(results[-1]), flush=True)
            if h <= 7:
                H = 1 << h
                fresh = rd.apery(H, [H, H+1]+p['word'])
                assert fresh == p['apery']
                for n in (H+3, H*H):
                    for _ in range(3):
                        x = list(range(n))
                        rng.shuffle(x)
                        for z in (H, H+1):
                            literal['paid_entry_total'] += sum(rd.rawpass(x, z))
                        for g, word in p['modules']:
                            direct = x[:]
                            rd.rawpass(direct, g)
                            for z in word:
                                assert rd.held(x, 2*z) and rd.held(x, 3*z)
                                fee = rd.rawpass(x, z)
                                for key, val in zip(('moves', 'comparisons', 'scans'), fee):
                                    literal[key] += val
                                literal['matchingpasses'] += 1
                            assert x == direct
                            literal['macroendpoints'] += 1
                        assert all(abs(val-i) < max(1, p['conductor']) for i,val in enumerate(x))
                        literal['histories'] += 1
    out = dict(results=results, literal=literal, status='all checks passed')
    with open('scratch-agent-oct27b-global-dynamic-cap-audit.json', 'w', encoding='utf8') as f:
        json.dump(out, f, indent=2)
    print(json.dumps(literal, indent=2))


if __name__ == '__main__':
    main()
