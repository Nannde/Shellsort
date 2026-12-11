"""All-N arithmetic certificate and literal augmented-word fee checks."""
from itertools import permutations
from pathlib import Path
import json
import random


def smooth(n):
    result = set()
    a = 1
    while a < n:
        b = a
        while b < n:
            result.add(b)
            b *= 3
        a *= 2
    return result


def conductor_certificate(t):
    k = (t-1).bit_length()
    q = 1 << k
    generators = []
    for j in range(k):
        h = 1 << j
        while h < t:
            h *= 3
        generators.append(h)
    c = sum(generators)-q+1
    assert 0 < c < 3*t*k
    return c, q, generators


def audit_word(x, extras):
    n = len(x)
    core = smooth(n)
    word = sorted(core | set(extras), reverse=True)
    a = list(x)
    total = 0
    bound = 0
    records = []
    for g in word:
        c_bound, _, _ = conductor_certificate(g+1)
        cap = min((c_bound-1)//g, (n-1)//g)
        fee_bound = cap*n-g*cap*(cap+1)//2
        w = c = 0
        touched = set()
        for i in range(g, n):
            v, j, count = a[i], i, 0
            while j >= g:
                c += 1
                if a[j-g] <= v:
                    break
                if g in core:
                    assert j not in touched and j-g not in touched
                    touched.update((j-g, j))
                a[j] = a[j-g]
                j -= g
                w += 1
                count += 1
            a[j] = v
            assert count <= cap
        b = n-g
        total += w+c+b
        if g in core:
            assert w+c+b <= 3*b
            bound += 3*b
        else:
            assert w <= fee_bound
            bound += 2*(b+fee_bound)
        records.append((g,w,c,b))
    assert a == list(range(n)) and total <= bound
    return total, bound, len(word)


def main():
    arithmetic = 0
    for t in range(2,257):
        c,q,hs = conductor_certificate(t)
        residues = {0:0}
        for h in hs:
            new = {(r+h)%q: value+h for r,value in residues.items()}
            assert not set(residues).intersection(new)
            residues.update(new)
        assert len(residues) == q
        # Every n>=C is obtained by adding a nonnegative multiple of Q
        # to its actual subset-sum representative.
        for n in range(c, c+2*q):
            representative = residues[n%q]
            assert representative <= n and (n-representative)%q == 0
        arithmetic += 1
    histories = passes = 0
    for n in range(2,8):
        missing = sorted(set(range(1,n))-smooth(n))
        for mask in range(1<<len(missing)):
            extras = [g for j,g in enumerate(missing) if mask>>j&1]
            for x in permutations(range(n)):
                _,_,p = audit_word(x,extras)
                histories += 1
                passes += p
    rng = random.Random(2831)
    examples = []
    for n in (16,31,64,127,256):
        missing = sorted(set(range(1,n))-smooth(n))
        for j in range(24):
            extras = [g for g in missing if rng.randrange(4)==0]
            x = rng.sample(range(n),n)
            actual,bound,p = audit_word(x,extras)
            histories += 1
            passes += p
            examples.append(dict(n=n,extras=extras,actual_total=actual,bound=bound))
    result = dict(status='PASS',conductor_certificates=arithmetic,
                  literal_histories=histories,literal_passes=passes,
                  examples=examples,
                  scope='Finite checks of the all-N conductor and whole-word fee proof; no improved optimum claim.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:v for k,v in result.items() if k!='examples'}))


if __name__ == '__main__':
    main()
