"""Literal checks for NC1--NC2; no frozen files or empirical asymptotics."""

from itertools import permutations
from random import Random


def check(source, g):
    n = len(source)
    disp = [0] * n
    degree = [0] * n
    charged = [0] * n
    for i, key in enumerate(source):
        disp[key] = abs(i - key)
    for i in range(n):
        for j in range(i + g, n, g):
            a, b = source[i], source[j]
            if a > b:
                degree[a] += 1
                degree[b] += 1
                assert j - i < disp[a] + disp[b]
                large = a if disp[a] >= disp[b] else b
                charged[large] += 1
    assert all(g * charged[k] <= 4 * disp[k] for k in range(n))

    actual = [0] * n
    x = list(source)
    for i in range(g, n):
        j = i
        while j >= g and x[j - g] > x[j]:
            actual[x[j - g]] += 1
            actual[x[j]] += 1
            x[j - g], x[j] = x[j], x[j - g]
            j -= g
    assert actual == degree

    for t in range(16, n + 1):
        low = [k for k in range(n)
               if degree[k] >= t and 8 * disp[k] < t * g]
        tail = sum(disp[k] for k in range(n) if 8 * disp[k] >= t * g)
        assert len(low) * t * g <= 8 * tail


def main():
    checks = 0
    for n in range(2, 8):
        for source in permutations(range(n)):
            for g in range(1, n):
                check(source, g)
                checks += 1
    rng = Random(1910192247)
    for n in (32, 64, 128, 256):
        for _ in range(30):
            source = list(range(n))
            rng.shuffle(source)
            for g in (1, 2, 3, 7, n // 8, n // 2):
                check(source, g)
                checks += 1
    print({"complete_pass_checks": checks,
           "identities": "initial runner degrees = actual key participations; large-displacement charge; far-degree count",
           "scope": "NC combinatorial identities, not an ordinary wholeword thin bound"})


if __name__ == "__main__":
    main()
