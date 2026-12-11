"""Exact quotient-genus updates and paid fundamental compilation, fresh code."""
from math import gcd
from random import Random


def apery(q, generators):
    # Fresh shortest paths with a tiny direct min scan, no old builder.
    w = [None]*q
    w[0] = 0
    unseen = set(range(q))
    while unseen:
        r = min(unseen, key=lambda s: float('inf') if w[s] is None else w[s])
        assert w[r] is not None
        unseen.remove(r)
        for g in generators:
            s = (r+g) % q
            z = w[r]+g
            if w[s] is None or z < w[s]:
                w[s] = z
    return w


def quotient(w, q, g):
    Q = q//gcd(q, g)
    # On k=r+Qt, membership is t>=height[r].
    height = [max(0, (w[(r*g) % q]-r*g+Q*g-1)//(Q*g))
              for r in range(Q)]
    holes = sorted(r+Q*t for r in range(Q) for t in range(height[r]))
    assert not holes or holes[0] > 0
    return height, holes


def compile_hole_multiples(w, q, g):
    _, holes = quotient(w, q, g)
    current = w[:]
    word = []
    for k in reversed(holes):
        z = k*g
        if z >= current[z % q]:
            continue
        assert 2*z >= current[2*z % q]
        assert 3*z >= current[3*z % q]
        old = current
        current = [min(old[r], z+old[(r-z) % q]) for r in range(q)]
        word.append(z)
    return current, word


def run():
    rng = Random(261019811)
    instances = steps = 0
    for q in range(2, 55):
        for _ in range(8):
            gens = [q+1]+[rng.randrange(1, 6*q) for _ in range(4)]
            w = apery(q, gens)
            g = rng.randrange(1, 8*q)
            heights, holes = quotient(w, q, g)
            C = max(w)-q+1
            brute = [k for k in range(1, max(1, (C+g-1)//g))
                     if k*g < w[k*g % q]]
            assert holes == brute
            compiled, word = compile_hole_multiples(w, q, g)
            assert compiled == apery(q, gens+[g])
            assert len(word) <= len(holes)
            instances += 1
            steps += len(word)
    print(dict(exact_quotient_instances=instances,
               true_fundamental_steps=steps, failures=0))


if __name__ == '__main__':
    run()
