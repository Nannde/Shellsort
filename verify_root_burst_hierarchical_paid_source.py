"""Independent direct pair replay of selected hierarchical paid sources.

No search, candidate or affine kernel imported. Full small-period histories
and selected large-period passes are distinguished in the audit.
"""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import hashlib
import json


def direct(v, q):
    d = len(v)
    if all(q+v[(r+q) % d]-v[r] > 0 for r in range(d)):
        return v[:], 0, 0
    length = d // gcd(d, q)
    period = length*q
    out = [None]*d
    w = a = 0
    for root in range(gcd(d, q)):
        phases = [(root+j*q) % d for j in range(length)]
        keys = [v[r]+j*q for j, r in enumerate(phases)]
        for i in range(length):
            for j in range(i+1, length):
                delta = keys[i]-keys[j]
                f = max(0, (delta+period-1)//period)
                b = max(0, (-delta-1)//period)
                w += f+b
                a += f*delta-period*f*(f-1)//2
                a += -b*delta-period*b*(b+1)//2
        residues = sorted(x % period for x in keys)
        assert len(set(residues)) == length
        mass = sum(keys)-sum(residues)
        assert mass % period == 0
        common, rotation = divmod(mass//period, length)
        ordered = residues[rotation:]+[x+period for x in residues[:rotation]]
        for j, r in enumerate(phases):
            out[r] = ordered[j]+common*period-j*q
    assert sum(out) == sum(v) == 0
    assert a >= w
    assert sum(x*x for x in v)-sum(x*x for x in out) == 2*q*a
    assert all(q+out[(r+q) % d]-out[r] > 0 for r in range(d))
    assert len({(r+out[r]) % d for r in range(d)}) == d
    return out, w, a


def main():
    root = Path(__file__).resolve().parent
    data_path = root/'scratch-root-burst-hierarchical-paid-source-probe.json'
    configs = json.loads(data_path.read_text())
    laws = histories = checks = 0
    summaries = []
    for c in configs:
        d, H, B = c['d'], c['H'], c['B']
        n = 1 << H
        assert d == 1 << B and str(n) == c['n']
        word = list(map(int, c['word']))
        assert word == sorted(set(word), reverse=True) and word[-1] == 1
        assert all(0 < q < n for q in word)
        scans = F(sum(n-q for q in word), n)
        assert scans == F(c['scansPerN'])
        for row in c['rows']:
            coefficients = [1 << e for e in row['coefficientExponents']]
            values = list(map(int, row['sourceF']))
            for r in range(d):
                code = r ^ (r >> 1) if row['name'] == 'gray' else r
                expected = sum(s*a*((code >> b) & 1) for s,a,b in
                               zip(row['signs'], coefficients, row['bitOrder']))
                assert values[r] == expected
            v = [d*x-sum(values) for x in values]
            cap = max(map(abs, v))
            assert cap == int(row['sourceCap'])
            assert 64*(len(word)+1)*cap <= n
            assert sum(v) == 0 and len({(r+v[r]) % d for r in range(d)}) == d
            fees = list(map(int, row['perPassMoves']))
            spans = list(map(int, row['perPassRankSpans']))
            assert len(fees) == len(spans) == len(word)
            assert all(w <= a for w,a in zip(fees, spans))
            assert sum(2*q*a for q,a in zip(word, spans)) == sum(x*x for x in v)
            assert sum(fees) == d*F(row['periodicMovesPerN'])
            assert row['activePasses'] == sum(bool(w) for w in fees)
            first = next(j for j,w in enumerate(fees) if w)
            assert first == row['firstActiveIndex'] and str(word[first]) == row['firstActiveGap']
            laws += 1
        chosen = max(c['rows'], key=lambda row: F(row['periodicMovesPerN']))
        values = list(map(int, chosen['sourceF']))
        v = [d*x-sum(values) for x in values]
        if d <= 1024:
            for q,w,a in zip(word,chosen['perPassMoves'],chosen['perPassRankSpans']):
                v, actual, span = direct(v,q)
                assert (actual,span) == (int(w),int(a))
                assert max(map(abs,v)) <= int(chosen['sourceCap'])
                checks += 1
            assert v == [0]*d
            histories += 1
            summaries.append(dict(H=H,d=d,name=chosen['name'],completePasses=len(word),
                                  periodicMovesPerN=chosen['periodicMovesPerN'],
                                  exactMoveScanRatio=str(F(chosen['periodicMovesPerN'])/scans),
                                  scope='Independent complete direct periodic replay.'))
        else:
            # This larger history is not independently replayed. Metadata,
            # reconstruction and telescoping checks above are explicitly partial.
            summaries.append(dict(H=H,d=d,name=chosen['name'],
                                  periodicMovesPerN=chosen['periodicMovesPerN'],
                                  scope='Source/ledger structural checks only, no independent full replay.'))
        print(json.dumps(summaries[-1]),flush=True)
    audit = dict(scope='Specific periodic paid-prefix sources, no candidate counterexample or all-input upper.',
                 sourceLaws=laws,independentFullHistories=histories,
                 independentDirectPasses=checks,rows=summaries,
                 dataSHA256=hashlib.sha256(data_path.read_bytes()).hexdigest())
    (root/'scratch-root-burst-hierarchical-paid-source-audit.json').write_text(
        json.dumps(audit,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in audit.items() if k!='rows'}),flush=True)


if __name__ == '__main__':
    main()
