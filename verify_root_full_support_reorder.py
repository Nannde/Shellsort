"""Paid full-support reordering: exact source costs and matching premises.

Reuses no prior verifier. Older all-N Pratt/descending theorems are credited
in the companion note, not inferred from these checks.
"""
from itertools import permutations
from pathlib import Path
import json


def make_word(n):
    assert n >= 4
    word, seen = [], set()
    def acquire(g):
        if g >= n or g in seen:
            return
        acquire(2*g)
        acquire(3*g)
        seen.add(g)
        word.append(g)
    acquire(n//2)
    smooth = set()
    a = 1
    while a < n:
        b = a
        while b < n:
            smooth.add(b)
            b *= 3
        a *= 2
    for g in sorted(smooth-{1}, reverse=True):
        if g not in seen:
            seen.add(g)
            word.append(g)
    for g in range(n-1, 1, -1):
        if g not in seen:
            seen.add(g)
            word.append(g)
    word.append(1)
    assert sorted(word) == list(range(1, n))
    return word, len(smooth)


def certify(n, word):
    generators = []
    for g in word:
        assert all(t*g >= n or t*g in generators for t in (2, 3))
        held = {0}
        for i in range(1, n):
            if any(i >= a and i-a in held for a in generators):
                held.add(i)
        assert all(t*g >= n or t*g in held for t in (2, 3))
        generators.append(g)


def run(original, word, require_matching=False):
    a = list(original)
    w = c = b = r = 0
    per_pass = []
    for g in word:
        touched = set()
        old_w = w
        for i in range(g, len(a)):
            b += 1
            v, j, moved = a[i], i, False
            while j >= g:
                c += 1
                if a[j-g] <= v:
                    break
                if require_matching:
                    assert j not in touched and j-g not in touched
                    touched.update((j-g, j))
                a[j] = a[j-g]
                j -= g
                w += 1
                moved = True
            a[j] = v
            r += bool(moved and j < g)
        per_pass.append(w-old_w)
    assert a == sorted(original)
    assert c == b+w-r
    return dict(W=w, C=c, B=b, R=r, TOTAL=w+c+b, per_pass=per_pass)


def audit():
    cases = []
    for k in list(range(2, 81))+[127,128,255,256]:
        for tail in (0,1):
            n = 2*k+tail
            word, count = make_word(n)
            certify(n, word)
            x = list(range(k, 2*k))+list(range(k))+list(range(2*k, n))
            u = run(x, word, True)
            d = run(x, list(range(n-1, 0, -1)), True)
            bill = n*(n-1)//2
            assert u['W'] == u['R'] == k
            assert u['C'] == u['B'] == bill
            assert d['W'] == k*k
            assert d['R'] == (3*k*k+3)//4
            assert d['C'] == bill+k*k//4
            assert d['TOTAL'] == 2*bill+k*k+k*k//4
            assert u['TOTAL'] == 2*bill+k
            assert d['per_pass'] == [min(g,2*k-g) if g<2*k else 0
                                    for g in range(n-1,0,-1)]
            cases.append(dict(n=n,k=k,original=u,descending=d,smooth_count=count))
    histories = 0
    for n in range(4,8):
        word, p = make_word(n)
        for x in permutations(range(n)):
            result = run(x,word,True)
            assert result['W'] <= (p+2)*(n//2)
            histories += 1
    result = dict(status='PASS', full_support_source_cases=len(cases),
                  exhaustive_original_histories=histories,
                  scope='Actual finite checks; universal and asymptotic proofs in companion note.',
                  cases=cases)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:v for k,v in result.items() if k!='cases'}))


if __name__ == '__main__':
    audit()
