"""Three/four odd gaps per dyadic scale, sampled before inspecting input.

The proof's WORD law uses exact uniform randbelow. random.Random is a
reproducibility convenience, NOT a certificate for any particular seed.
Floyd sampling permits arbitrary Python integer N without allocating bands.
"""
import argparse
import json
import random
import secrets
from pathlib import Path


def uniform_subset(population, size, randbelow):
    selected = set()
    for j in range(population-size, population):
        t = randbelow(j+1)
        selected.add(j if t in selected else t)
    assert len(selected) == size
    return selected


def schedule(n, k=3, seed=None, randbelow=None):
    if n < 0 or k not in (3, 4):
        raise ValueError('n must be nonnegative and k must be3 or4')
    if randbelow is None:
        randbelow = secrets.randbelow if seed is None else random.Random(seed).randrange
    if n < 2:
        return []
    word = []
    h = (n-1)//2
    while h >= 2:
        first = h if h % 2 else h+1
        population = (2*h-first+1)//2
        indices = uniform_subset(population, min(k, population), randbelow)
        word.extend(sorted((first+2*i for i in indices), reverse=True))
        h //= 2
    word.append(1)
    assert all(1 <= g < n for g in word)
    assert all(a > b for a, b in zip(word, word[1:]))
    return word


def sort_count(values, word):
    a = list(values)
    W = C = B = 0
    per_pass = []
    for g in word:
        if not 1 <= g < len(a):
            raise ValueError('illegal gap')
        w = c = 0
        for i in range(g, len(a)):
            key = a[i]
            j = i
            while j >= g:
                c += 1
                if a[j-g] <= key:
                    break
                a[j] = a[j-g]
                j -= g
                w += 1
            a[j] = key
        b = len(a)-g
        W += w; C += c; B += b
        per_pass.append(dict(gap=g, moves=w, comparisons=c, scans=b))
    return a, dict(moves=W, comparisons=C, scans=B, TOTAL=W+C+B, per_pass=per_pass)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('n', type=int)
    parser.add_argument('--k', type=int, choices=(3, 4), default=3)
    parser.add_argument('--seed', type=int)
    parser.add_argument('--output', type=Path)
    parser.add_argument('--demo', action='store_true')
    args = parser.parse_args()
    word = schedule(args.n, args.k, args.seed)
    result = dict(n=args.n, k=args.k, seed=args.seed, gaps=word, passes=len(word),
                  scans=sum(args.n-g for g in word),
                  guarantee='WORD expectation under uniform sampling; fixed PRNG seed not independently certified')
    if args.demo:
        values = list(range(args.n))
        random.Random(20261028).shuffle(values)
        output, costs = sort_count(values, word)
        assert output == sorted(values)
        result['demo_costs'] = costs
    text = json.dumps(result, indent=2)+'\n'
    if args.output:
        args.output.write_text(text, encoding='utf-8')
    print(text)


if __name__ == '__main__':
    main()
