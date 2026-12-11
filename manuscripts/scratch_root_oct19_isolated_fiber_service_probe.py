"""Exploratory actual isolated-toggle check; no registered outputs."""
from random import Random
from math import log


def insertion(x, gap):
    successes = []
    touched = set()
    matching = True
    for start in range(gap, len(x)):
        j = start
        while j >= gap and x[j-gap] > x[j]:
            left, right = j-gap, j
            matching &= left not in touched and right not in touched
            touched.update([left, right])
            successes.append((left, x[left], x[right]))
            x[left], x[right] = x[right], x[left]
            j -= gap
    return successes, matching


def held(x, gap):
    return all(x[i] < x[i+gap] for i in range(len(x)-gap))


def product(x, h, q):
    positions = [0]*len(x)
    for i, k in enumerate(x):
        positions[k] = i
    z = [0]*h
    answer = 1
    quotient, c = divmod(q, h)
    for p in positions:
        r = p % h
        dep = (r-c) % h
        d = z[dep]+quotient+(dep+c >= h)-z[r]
        assert d >= 1
        answer *= d
        z[r] += 1
    return answer


def main():
    rng = Random(5441943)
    examined = isolated = unchanged = changed = 0
    first = None
    for _ in range(30000):
        h = rng.choice([4, 8, 16, 32])
        q = rng.choice(list(range(h+1, 2*h, 2)))
        n = rng.randrange(3*h, 10*h)
        gap = rng.randrange(2*h, min(n, 6*h))
        if gap % h == 0 or gap == q:
            continue
        x = list(range(n))
        rng.shuffle(x)
        for old in [h, q, 2*gap, 3*gap]:
            insertion(x, old)
        before = x[:]
        gates, matching = insertion(x, gap)
        assert matching and held(before, h) and held(before, q)
        assert held(x, h) and held(x, q)
        examined += 1
        for i, a, b in gates:
            neighbors = [j for j, aj, bj in gates if i != j and
                         abs(j-i) in (h, q) and max(b, bj) < min(a, aj)]
            if neighbors:
                continue
            y = before[:]
            y[i], y[i+gap] = y[i+gap], y[i]
            assert held(y, h) and held(y, q)
            isolated += 1
            pa, pb = product(before, h, q), product(y, h, q)
            unchanged += pa == pb
            changed += pa != pb
            if pa != pb and first is None:
                first = dict(n=n, h=h, q=q, gap=gap, source=i,
                             a=a, b=b, input=before, log_ratio=log(pb)-log(pa))
    print(dict(histories=examined, isolated=isolated, unchanged=unchanged,
               changed=changed, first_change=first))


if __name__ == "__main__":
    main()
