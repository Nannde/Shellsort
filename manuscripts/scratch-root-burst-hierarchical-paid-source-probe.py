"""One hierarchical source, all candidate passes, all prefix costs retained.

Periodic source diagnostics, not finite-array equality or an all-input bound.
Frozen affine pass module is imported read-only; no frozen file is modified.
"""
from fractions import Fraction as F
from pathlib import Path
import importlib.util
import json
from time import perf_counter

from scratch_root_fast_affine_pass import step

ROOT = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location(
    'candidate_readonly', ROOT / 'scratch-root-burst-gap-candidate-experiment.py')
candidate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(candidate)


def main():
    output = []
    for H, B in [(32, 6), (64, 10), (96, 12)]:
        n = 1 << H
        word, params = candidate.candidate(n)
        d = 1 << B
        safe_cap = n // (64 * (len(word) + 1))
        # Centering has cap <= d*sum(coefficients). Leave a factor two.
        top = (safe_cap // (2*d)).bit_length() - 1
        assert top >= B
        exponents = [1 + (top-1)*j//(B-1) for j in range(B)]
        assert len(set(exponents)) == B
        coefficients = [1 << e for e in exponents]
        scans = F(sum(n-q for q in word), n)
        rows = []
        for name, bit_order, signs in [
            ('increasing', list(range(B)), [1]*B),
            ('decreasing', list(reversed(range(B))), [1]*B),
            ('alternating', list(range(B)), [1 if j % 2 else -1 for j in range(B)]),
            ('gray', list(range(B)), [1]*B),
        ]:
            start = perf_counter()
            counts = []
            for r in range(d):
                code = r ^ (r >> 1) if name == 'gray' else r
                counts.append(sum(signs[j]*coefficients[j]*((code >> bit_order[j]) & 1)
                                  for j in range(B)))
            v = [d*a-sum(counts) for a in counts]
            initial = v[:]
            cap = max(map(abs, v))
            assert cap <= safe_cap
            assert sum(v) == 0
            assert len({(r+v[r]) % d for r in range(d)}) == d
            costs = []
            rank_spans = []
            for q in word:
                v, w, a = step(v, q)
                costs.append(w)
                rank_spans.append(a)
            assert v == [0]*d
            assert sum(2*q*a for q, a in zip(word, rank_spans)) == sum(a*a for a in initial)
            assert all(w <= a for w, a in zip(costs, rank_spans))
            density = F(sum(costs), d)
            positive = [j for j, w in enumerate(costs) if w]
            row = dict(name=name,sourceF=list(map(str,counts)),sourceCap=str(cap),
                       coefficientExponents=exponents,bitOrder=bit_order,signs=signs,
                       periodicMovesPerN=str(density),moveScanRatio=float(density/scans),
                       activePasses=len(positive),firstActiveIndex=positive[0],
                       firstActiveGap=str(word[positive[0]]),
                       perPassMoves=list(map(str,costs)),perPassRankSpans=list(map(str,rank_spans)),
                       seconds=round(perf_counter()-start,3))
            rows.append(row)
            textrow = {key: value for key, value in row.items() if key not in
                       ('sourceF','perPassMoves','perPassRankSpans','coefficientExponents','bitOrder','signs')}
            print(json.dumps(dict(H=H,B=B,d=d,**textrow)),flush=True)
            current = dict(H=H,B=B,d=d,n=str(n),parameters=params,
                           word=list(map(str,word)),scansPerN=str(scans),rows=rows,
                           scope='One source executes all passes; periodic diagnostics only, no all-input upper.')
            (ROOT/'scratch-root-burst-hierarchical-paid-source-probe.json').write_text(
                json.dumps(output+[current],indent=2),encoding='utf-8')
        output.append(current)


if __name__ == '__main__':
    main()
