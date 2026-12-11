"""Fresh finite same-law final actual gap-one service check."""
from importlib.util import spec_from_file_location, module_from_spec
from fractions import Fraction
from pathlib import Path
from random import Random
import json


def load(name, path):
    spec = spec_from_file_location(name, path)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


cb = load('cb_final_service',
          'scratch-agent-oct27-joint-geometry-coupled-raw-bank.py')


def main():
    rng = Random(271037)
    rows, suffix_rows = [], []
    for K in (2, 3, 4):
        q, D = 1 << K, 1 << (2 * K)
        n = 4 * D
        parameters = cb.parameters(K)
        pairings = cb.couplings(K, parameters)
        sk = sum((Fraction(1, 1 << ell) for j, ell, delta, pairs in pairings),
                 Fraction())
        sources, sorted_keys, rank_maps = [], [], []
        for E in parameters:
            period = cb.period(K, E)
            a = [period[i % q] + q * (i // q) for i in range(n)]
            s = sorted(a)
            assert all(s[i] == i for i in range(D, n - D))
            assert sum(abs(x - i) for i, x in enumerate(s)) <= 2 * D * D
            sources.append(a)
            sorted_keys.append(s)
            rank_maps.append({x: i for i, x in enumerate(s)})
        for trial in range(7):
            arrays = [a.copy() for a in sources]
            word = [rng.randrange(1, 2 * D) for _ in range(trial)]
            for g in word:
                for a in arrays:
                    for r in range(min(g, n)):
                        a[r::g] = sorted(a[r::g])
            before = cb.bank(arrays, pairings, n, q)
            after = cb.bank(sorted_keys, pairings, n, q)
            moves, feet = 0, 0
            for a, s, rm in zip(arrays, sorted_keys, rank_maps):
                ranks = [rm[x] for x in a]
                foot = sum(abs(x - i) for i, x in enumerate(ranks))
                # Actual insertion, not a redundant network gate count.
                rr = ranks.copy()
                w = 0
                for root in range(1, n):
                    at, value = root, rr[root]
                    while at and rr[at - 1] > value:
                        rr[at] = rr[at - 1]
                        at -= 1
                        w += 1
                    rr[at] = value
                assert rr == list(range(n))
                assert foot <= 2 * w
                assert sum(abs(x - y) for x, y in zip(a, s)) <= foot + 4 * D * D
                moves += w
                feet += foot
            mean_moves = Fraction(moves, len(parameters))
            bound = sk * (4 * mean_moves + 8 * D * D) / (n * q)
            stronger = sk * (2 * Fraction(feet, len(parameters)) + 8 * D * D) / (n * q)
            assert before - after <= stronger <= bound
            rows.append(dict(K=K, n=n, prefix=word,
                             samples=len(parameters), actual_final_moves=moves,
                             bank_drop=str(before-after), bound=str(bound),
                             ordinary_footrule_bound=str(stronger)))
            if trial in (0, 3, 6):
                G = trial // 3 + 1
                suffix = [rng.randrange(1, G + 1) for _ in range(4)] + [1]
                suffix_moves = 0
                for a, rm in zip(arrays, rank_maps):
                    rr = [rm[x] for x in a]
                    initial_inversions = sum(rr[i] > rr[j] for i in range(n)
                                             for j in range(i + 1, n))
                    sample_moves = 0
                    for g in suffix:
                        for root in range(g, n):
                            at, value = root, rr[root]
                            while at >= g and rr[at - g] > value:
                                rr[at] = rr[at - g]
                                at -= g
                                sample_moves += 1
                            rr[at] = value
                    assert rr == list(range(n))
                    assert initial_inversions <= (2 * G - 1) * sample_moves
                    suffix_moves += sample_moves
                suffix_bound = 4 * sk / q * (2 * G - 1) * Fraction(
                    suffix_moves, len(parameters) * n) + 8 * sk * D * D / (n * q)
                assert before - after <= suffix_bound
                suffix_rows.append(dict(K=K, prefix=word, G=G, suffix=suffix,
                                        actual_moves=suffix_moves,
                                        paid_bank_drop=str(before-after),
                                        suffix_bound=str(suffix_bound)))
    result = dict(checkpoints=len(rows), rows=rows, suffix_rows=suffix_rows,
                  scope='Finite final gap-one service after actual mixed prefixes; '
                        'short n only tests exact inequalities with explicit boundary term')
    Path('scratch-agent-oct27-joint-geometry-final-pass-service-audit.json').write_text(
        json.dumps(result, indent=2), encoding='utf-8')
    print(json.dumps(dict(checkpoints=len(rows),
                         actual_final_moves=sum(r['actual_final_moves'] for r in rows),
                         mixed_suffixes=len(suffix_rows),
                         actual_mixed_suffix_moves=sum(r['actual_moves'] for r in suffix_rows))))


if __name__ == '__main__':
    main()
