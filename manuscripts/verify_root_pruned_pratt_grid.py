"""Literal complete-insertion audit of the paid 3/4 product-grid bound."""
from itertools import permutations
from pathlib import Path
import json
import random


def grid(n, a, b):
    result = set()
    x = 1
    while x < n:
        y = x
        while y < n:
            result.add(y)
            y *= b
        x *= a
    return sorted(result, reverse=True)


def cap(n, g):
    q, r = divmod(n, g)
    def f(length):
        return min(length*(length-1)//2, 4*length//3)
    return r*f(q+1)+(g-r)*f(q)


def execute(source, bases=(4, 3)):
    a = list(source)
    n = len(a)
    W = C = B = R = passes = multi = 0
    word = grid(n, *bases)
    for g in word:
        # Check the actual inherited orders, including unequal runners.
        for h in (3*g, 4*g):
            assert all(a[i] < a[i+h] for i in range(n-h))
        w = c = roots = 0
        for i in range(g, n):
            x, j = a[i], i
            shifts = 0
            while j >= g:
                c += 1
                if a[j-g] < x:
                    break
                a[j] = a[j-g]
                j -= g
                w += 1
                shifts += 1
            a[j] = x
            roots += int(shifts > 0 and j < g)
            multi += int(shifts > 1)
        assert w <= cap(n, g)
        assert c == n-g+w-roots
        W += w
        C += c
        B += n-g
        R += roots
        passes += 1
    assert a == sorted(source)
    assert W <= sum(cap(n,g) for g in word)
    assert W+C+B <= 2*B+2*sum(cap(n,g) for g in word)
    return W, C, B, R, passes, multi


def main():
    rng = random.Random(102834)
    totals = [0]*6
    histories = 0
    for n in range(1, 9):
        for source in permutations(range(n)):
            row = execute(source)
            totals = [x+y for x,y in zip(totals,row)]
            histories += 1
    for n in (9,10,11,15,16,17,31,32,33,63,64,65,127,128,129,256,513,1024):
        sources = [list(range(n)),list(range(n-1,-1,-1)),
                   list(range(n//2,n))+list(range(n//2))]
        sources += [rng.sample(range(n),n) for _ in range(10)]
        for source in sources:
            row = execute(source)
            totals = [x+y for x,y in zip(totals,row)]
            histories += 1
    arithmetic = []
    for exponent in (8,12,16,24,32,64,128,256):
        n = 2**exponent
        original = grid(n,2,3)
        pruned = grid(n,4,3)
        assert set(pruned) == {g for g in original if (g & -g).bit_length()%2 == 1}
        b = sum(n-g for g in pruned)
        u = sum(cap(n,g) for g in pruned)
        arithmetic.append(dict(bits=exponent,passes=len(pruned),scans=b,
                               total_certificate=2*b+2*u,
                               pratt_total_certificate=3*sum(n-g for g in original)))
    nondominance = []
    for source in ((2,1,0),(0,3,2,1)):
        old, new = execute(source,(2,3)), execute(source)
        assert sum(new[:3]) > sum(old[:3])
        nondominance.append(dict(input=source,pratt=old[:3],pruned=new[:3]))
    assert nondominance[1]['pruned'][1] > nondominance[1]['pratt'][1]
    result = dict(status='PASS',histories=histories,nondominance=nondominance,
                  totals=dict(zip(('W','C','B','R','passes','multi_shift_insertions'),totals)),
                  arithmetic=arithmetic,
                  scope='Literal finite checks; all-N theorem reuses the existing cubic bound.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:v for k,v in result.items() if k != 'arithmetic'}))


if __name__ == '__main__':
    main()
