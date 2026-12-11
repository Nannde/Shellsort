"""Finite exhaustive one-deletion/optional-one-rough-addition certificate probe.

The objective is a valid upper certificate, NOT the true worst-input cost.
"""
from pathlib import Path
import json
import random


def smooth(n):
    out = set()
    a = 1
    while a < n:
        b = a
        while b < n:
            out.add(b)
            b *= 3
        a *= 2
    return out


def budget(n, support):
    held = 1
    total = scans = 0
    for g in sorted(support, reverse=True):
        b = n-g
        scans += b
        if held >> g & 1:
            total += 2*b
            continue
        ready = all(t*g >= n or held >> (t*g) & 1 for t in (2,3))
        if ready:
            total += 3*b
        else:
            q,r = divmod(n,g)
            def cap(length):
                holes = [k for k in range(1,length) if not held >> (k*g) & 1]
                return min(sum(length-k for k in holes), length*len(holes)//2)
            total += 2*b+2*(r*cap(q+1)+(g-r)*cap(q))
        for i in range(g,n):
            if held >> (i-g) & 1:
                held |= 1 << i
    assert held & 2
    return total,scans


def actual(original, support):
    a = list(original)
    w = c = b = 0
    for g in sorted(support,reverse=True):
        for i in range(g,len(a)):
            b += 1
            v,j = a[i],i
            while j >= g:
                c += 1
                if a[j-g] <= v:
                    break
                a[j] = a[j-g]
                j -= g
                w += 1
            a[j] = v
    assert a == sorted(original)
    return dict(W=w,C=c,B=b,TOTAL=w+c+b)


def main():
    rng = random.Random(10328)
    rows = []
    for n in (32,64,128,256):
        core = smooth(n)
        base = budget(n,core)
        best = base[0]
        winners = []
        candidates = 0
        for deleted in sorted(core-{1}):
            for added in [None]+sorted(set(range(2,n))-core):
                candidate = core-{deleted}
                if added is not None:
                    candidate.add(added)
                score,scans = budget(n,candidate)
                candidates += 1
                if score < best:
                    best = score
                    winners = []
                if score == best:
                    winners.append(dict(deleted=deleted,added=added,scans=scans,
                                        word=sorted(candidate,reverse=True)))
        checks = []
        sources = [list(range(n)),list(range(n-1,-1,-1)),
                   list(range(n//2,n))+list(range(n//2))]
        sources += [rng.sample(range(n),n) for _ in range(12)]
        for winner in winners:
            for x in sources:
                paid = actual(x,winner['word'])
                assert paid['B'] == winner['scans'] and paid['TOTAL'] <= best
                checks.append(paid)
        rows.append(dict(n=n,candidates=candidates,baseline_total_certificate=base[0],
                         baseline_scans=base[1],best_total_certificate=best,
                         winners=winners,literal_checks=checks))
    result = dict(status='PASS',
                  scope='Finite exhaustive candidate-class optimization of upper certificates only.',rows=rows)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    for row in rows:
        print(json.dumps({k:v for k,v in row.items() if k != 'literal_checks'}))


if __name__ == '__main__':
    main()
