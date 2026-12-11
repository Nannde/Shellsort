"""Discovery only: actual K-sort followed by digital direct dictionary.
No frozen imports, registrations, verifiers, or asserted asymptotics.
"""
from math import log
from random import Random


def gap(a, g):
    w = 0
    for i in range(g, len(a)):
        j = i
        while j >= g and a[j-g] > a[j]:
            a[j-g], a[j] = a[j], a[j-g]
            w += 1
            j -= g
    return w


def evaluate(a, K, B, reverse):
    a = a.copy()
    gap(a, K)
    p = 1
    gs = []
    while p < K:
        gs.append(K+p)
        p *= B
    if reverse:
        gs.reverse()
    fees = [gap(a, g) for g in gs]
    return sum(fees), fees, a


def run(K, B, d, steps=1500):
    rng = Random(K*B*d)
    N = K*d
    a = list(range(N))
    rng.shuffle(a)
    score, fees, _ = evaluate(a, K, B, True)
    best = score
    bestfees = fees
    for it in range(steps):
        i, j = rng.sample(range(N), 2)
        a[i], a[j] = a[j], a[i]
        new, fees, _ = evaluate(a, K, B, True)
        if new >= score or rng.random() < .002:
            score = new
        else:
            a[i], a[j] = a[j], a[i]
        if new > best:
            best = new
            bestfees = fees
    return dict(K=K, B=B, d=d, N=N, best=best,
                over_N=round(best/N, 4),
                over_N_t_logd=round(best/(N*len(bestfees)*log(2+d)),4),
                fees=bestfees)


if __name__ == '__main__':
    for B in (2, 3, 4, 8):
        for K in (B**2, B**3):
            for d in (4, 8, 16):
                if K*d <= 8192:
                    print(run(K, B, d), flush=True)
