"""Global current-state ready-donor cover of a fixed legal target word.

Only imports source arithmetic, never an existing verifier main.
"""
from importlib.util import spec_from_file_location, module_from_spec
from pathlib import Path
import json


def module(filename):
    spec = spec_from_file_location('sf_source', Path(__file__).with_name(filename))
    value = module_from_spec(spec)
    spec.loader.exec_module(value)
    return value


sf = module('scratch-agent-oct27b-global-single-far.py')


def ready_candidates(w):
    H = len(w)
    for r in range(1, H):
        lower = max(1, -(-w[2*r % H]//2), -(-w[3*r % H]//3))
        x = r+H*max(0, -(-(lower-r)//H))
        if x < w[r]:
            yield x


def update(w, x):
    H = len(w)
    assert 2*x >= w[2*x % H] and 3*x >= w[3*x % H]
    return [min(value, x+w[(r-x) % H]) for r, value in enumerate(w)]


def source(h, t):
    p = sf.construct(h, [t]*(-(-h//t)))
    targets = sorted({g*3**b for _, _, g, _, _, _, _, a in p['modules']
                      for b in range(a)})
    return p, targets


def compile_cover(h, t, policy):
    H = 1 << h
    p, targets = source(h, t)
    w = [r*(H+1) for r in range(H)]
    pending = [d for d in targets if d < w[d % H]]
    word, records = [], []
    initial = len(pending)
    while pending:
        options = []
        for x in ready_candidates(w):
            covered = [d for d in pending if d >= x and d-x >= w[(d-x) % H]]
            if covered:
                if policy == 'count':
                    score = (-len(covered), x)
                elif policy == 'small':
                    score = (x, -len(covered))
                else:
                    raise ValueError(policy)
                options.append((score, x, covered))
        assert options, (h, t, pending)
        _, x, covered = min(options)
        w = update(w, x)
        word.append(x)
        before = len(pending)
        pending = [d for d in pending if d < w[d % H]]
        assert before-len(pending) == len(covered)
        records.append(dict(gap=x, covered=len(covered), remaining=len(pending)))
    assert all(d >= w[d % H] for d in targets)
    near = [H+p['c']*(1 << v) % H for v in range(h)]
    assert all(g >= w[g % H] for g in near)
    pruned, _, _ = sf.prune(p)
    return dict(h=h, t=t, policy=policy, initial_targets=initial,
                original_pruned_passes=len(pruned), passes=len(word),
                word=word, records=records, conductor=max(w)-H+1,
                near_table=near)


def main():
    results = []
    for h in (4, 6, 8, 10):
        for t in sorted({min(h, 3), min(h, 5), h}):
            for policy in ('count', 'small'):
                r = compile_cover(h, t, policy)
                results.append(r)
                print(json.dumps({k: v for k, v in r.items()
                                  if k not in ('word', 'records', 'near_table')}), flush=True)
    Path(__file__).with_suffix('.json').write_text(json.dumps(dict(
        scope='Actual matching target-cover words; no asymptotic improvement inferred.',
        results=results), indent=2))


if __name__ == '__main__':
    main()
