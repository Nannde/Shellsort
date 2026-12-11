"""UNREGISTERED bounded local search; exact individual values, no global upper.

Imports the frozen392 evaluator without running its __main__ driver.
Explicit per-instance limits preserve UNKNOWN as missing, not zero.
"""
from pathlib import Path
from fractions import Fraction
from random import Random
from time import monotonic
import json
from scratch_root_coupled_greedy_matching_rank_credit import expected_rank_credit


def probe(H, seconds=24):
    rng = Random(392000 + H)
    start = monotonic()
    cache = {}
    unknown = 0
    best = None

    def score(mask, pos):
        nonlocal unknown, best
        key = mask, pos
        if key not in cache:
            r = expected_rank_credit(H, mask, pos, max_states=20000,
                                     timeout_seconds=.22)
            cache[key] = r
            if r['status'] == 'unknown':
                unknown += 1
            elif best is None or Fraction(r['expectedLargerRankCredit']) > Fraction(best['expectedLargerRankCredit']):
                best = r
        r = cache[key]
        return Fraction(r['expectedLargerRankCredit']) if r['status'] == 'exact' else None

    restarts = 0
    while monotonic() - start < seconds and restarts < 10:
        restarts += 1
        pos = rng.randrange(H)
        split = rng.randrange(pos + 1, H + 1)
        rightsplit = rng.randrange(H)
        code = [2 if i < split else 0 for i in range(H)] + [2 if i < rightsplit else 0 for i in range(H)]
        code[pos] = 1
        for _ in range(3):
            k = rng.randrange(2 * H)
            if k != pos:
                code[k] = 2 - code[k]
        mask = sum(1 << i for i, c in enumerate(code) if c == 0)
        val = score(mask, pos)
        if val is None:
            continue
        for step in range(10):
            if monotonic() - start >= seconds:
                break
            neighbors = [(mask ^ (1 << k), pos) for k in range(2 * H) if k != pos]
            # Exchange marker with another slot, retaining the low set's size.
            for k in range(H):
                if k == pos:
                    continue
                newmask = mask
                if mask >> k & 1:
                    newmask ^= (1 << k) | (1 << pos)
                neighbors.append((newmask, k))
            rng.shuffle(neighbors)
            choice = None
            for nm, np in neighbors:
                if monotonic() - start >= seconds:
                    break
                nv = score(nm, np)
                if nv is not None and nv > val and (choice is None or nv > choice[0]):
                    choice = nv, nm, np
            if choice is None:
                break
            val, mask, pos = choice
    if best:
        mask, pos = best['lowMask'], best['markedInitialPosition']
        code = ''.join('1' if i == pos else '0' if mask >> i & 1 else '2' for i in range(2 * H))
        best = dict(best, ternaryLeft=code[:H], ternaryRight=code[H:])
    return dict(H=H, completed=sum(r['status'] == 'exact' for r in cache.values()),
                unknown=unknown, restarts=restarts, seconds=monotonic() - start,
                bestAttainedState=best,
                scope='Local-search attaining witness only; no exhaustive maximum or all-H upper')


if __name__ == '__main__':
    rows = []
    for H in [8, 10, 12, 14, 18]:
        row = probe(H)
        rows.append(row)
        print(json.dumps(row), flush=True)
        Path('scratch-root-rank-credit-constant-probe.json').write_text(
            json.dumps(dict(scope='UNREGISTERED exact-state diagnostics; WORD not INPUT expectation', rows=rows), indent=2),
            encoding='utf-8')
