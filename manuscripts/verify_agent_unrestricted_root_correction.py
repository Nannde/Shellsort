"""Literal audit of large root correction within O(n log^2 n) schedules.

Independent ordinary complete insertion; no source/checker imports.
The all-size assertion is the algebraic atom recursion in the note.
"""
import json
from pathlib import Path


def atom(h):
    return list(range(1, 2*h, 2)) + list(range(0, 2*h, 2))


def run_pass(a, g):
    a = list(a)
    w = c = r = 0
    b = max(0, len(a)-g)
    for i in range(g, len(a)):
        key = a[i]
        j = i
        moved = False
        while j >= g:
            c += 1
            if a[j-g] < key:
                break
            a[j] = a[j-g]
            j -= g
            w += 1
            moved = True
        a[j] = key
        r += int(moved and j < g)
    assert c == b+w-r
    return a, dict(W=w, C=c, B=b, R=r)


def pratt(n):
    gaps = set()
    a = 1
    while a < n:
        b = a
        while b < n:
            gaps.add(b)
            b *= 3
        a *= 2
    return sorted(gaps, reverse=True)


def main():
    rows = []
    passes = 0
    for h in (4, 8, 16, 32, 64, 128, 512, 2048):
        for p in sorted({1, max(1,h//8), h//2}):
            a = atom(h)
            totals = dict(W=0,C=0,B=0,R=0)
            for j in range(p):
                g = h-j
                a, cost = run_pass(a,g)
                expected = list(range(j+1)) + [j+1+v for v in atom(h-j-1)] + list(range(2*h-j-1,2*h))
                assert a == expected
                assert cost == dict(W=h-j, R=h-2*j, B=h+j, C=h+2*j)
                for name in totals:
                    totals[name] += cost[name]
                passes += 1
            assert totals == dict(W=p*h-p*(p-1)//2,
                                  R=p*h-p*(p-1), B=p*h+p*(p-1)//2,
                                  C=p*h+p*(p-1))
            prefix = dict(totals)
            tail = pratt(2*h)
            for g in tail:
                # The tail's real parents are ordered, including large
                # vacuous parents; check before executing the whole pass.
                for parent in (2*g,3*g):
                    assert all(a[i-parent] < a[i] for i in range(parent,len(a)))
                a,cost=run_pass(a,g)
                assert cost['W'] <= h
                for name in totals:
                    totals[name] += cost[name]
                passes += 1
            assert a == list(range(2*h))
            assert totals['C'] == totals['B']+totals['W']-totals['R']
            assert totals['W'] <= p*3*(2*h)+h*len(tail)
            rows.append(dict(n=2*h,p=p,prefix=prefix,whole=totals,tail_passes=len(tail)))
    out=dict(status='PASS',cases=len(rows),actual_passes=passes,rows=rows,
             scope='Large root correction on one original input; no new minimax lower.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:v for k,v in out.items() if k!='rows'}))


if __name__=='__main__':
    main()
