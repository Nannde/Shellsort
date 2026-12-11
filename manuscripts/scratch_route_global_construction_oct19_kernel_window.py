"""Growing 2/3 dependency-window search using exact Apéry states.

The initial REAL retained semigroup is <2^B,3^B>. The smooth rectangle
has B² fundamental steps. Rough full acquisitions are allowed and charged
the exploratory min(z, log2(1+z)^2) kernel tariff. This is not a claimed
uniform constant bound or asymptotic certificate.
"""
import argparse
import math
import random
import json


def initial(B):
    A, C = 2**B, 3**B
    inv = pow(C, -1, A)
    return [((r*inv) % A)*C for r in range(A)]


def quotient_genus(w, g):
    A = len(w)
    d = math.gcd(A, g)
    M = A//d
    period = M*g
    return sum(max(0, (w[(t*g) % A]-t*g+period-1)//period)
               for t in range(M))


def acquire(w, g):
    A = len(w)
    out = w[:]
    d = math.gcd(A, g)
    M = A//d
    for start in range(d):
        residues = [(start+j*g) % A for j in range(M)]
        v = [w[r]-j*g for j, r in enumerate(residues)]
        suffix = [0]*M
        z = 10**100
        for j in range(M-1, -1, -1):
            z = min(z, v[j])
            suffix[j] = z
        prefix = 10**100
        for j, r in enumerate(residues):
            prefix = min(prefix, v[j])
            best = prefix
            if j+1 < M:
                best = min(best, M*g+suffix[j+1])
            out[r] = j*g+best
    return out


def held(w, g):
    return w[g % len(w)] <= g


def price(z):
    return min(z, math.log2(1+z)**2)


def baseline(B):
    return sorted((2**a*3**b for a in range(B) for b in range(B)),
                  reverse=True)


def evaluate(B, word, detail=False):
    w = initial(B)
    cost = 0.0
    kept = []
    trace = []
    for g in word:
        if not held(w, g):
            z = quotient_genus(w, g)
            cost += price(z)
            kept.append(g)
            w = acquire(w, g)
            if detail:
                trace.append((g, z, price(z), max(w)-len(w)+1))
    assert held(w, 1)
    return (cost, kept, trace) if detail else (cost, kept)


def search(B, rounds):
    rng = random.Random(190000+B)
    best = baseline(B)
    bestcost, best = evaluate(B, best)
    now, nowcost = best[:], bestcost
    for step in range(rounds):
        trial = now[:]
        op = rng.randrange(7)
        if op < 2 and len(trial)>1:
            i = rng.randrange(len(trial)-1)
            del trial[i:i+1+(op == 1)*rng.randrange(1, B+1)]
            if not trial or trial[-1] != 1:
                trial.append(1)
        elif op < 4:
            i = rng.randrange(len(trial))
            # Log-uniform coefficient dictionary, not mostly vacuous hugeg.
            top = rng.choice((2**B, 3**B, 6**B))
            g = max(2, int(math.exp(rng.random()*math.log(top))))
            trial.insert(i, g)
        elif op == 4 and len(trial)>2:
            i, j = rng.sample(range(len(trial)-1), 2)
            trial[i], trial[j] = trial[j], trial[i]
        elif op == 5 and len(trial)>1:
            i = rng.randrange(len(trial)-1)
            trial[i] = max(2, trial[i]+rng.choice((-3,-2,-1,1,2,3)))
        else:
            i, j = sorted(rng.sample(range(len(trial)), 2))
            g = max(2, int(math.exp(rng.random()*math.log(3**B))))
            trial[i:j] = [g]
        cost, trial = evaluate(B, trial)
        temp = 0.8*(1-step/max(rounds,1))+0.05
        if cost <= nowcost or rng.random()<math.exp(min(0,(nowcost-cost)/temp)):
            now, nowcost = trial, cost
        if cost < bestcost-1e-9:
            bestcost, best = cost, trial
        if step and step % 500 == 0:
            now, nowcost = best[:], bestcost
    cost, best, trace = evaluate(B, best, True)
    return dict(B=B, baseline=B*B, cost=cost, ratio=cost/(B*B),
                word=best, trace=trace)


def selfcheck():
    rng = random.Random(618)
    for B in range(1, 6):
        A = 2**B
        w = initial(B)
        for _ in range(50):
            g = rng.randrange(1, 3**B+1)
            cap = max(w)+A+g
            old = [h>=w[h % A] for h in range(cap)]
            z = sum(not old[h] for h in range(g, cap, g))
            assert quotient_genus(w, g) == z
            nw = acquire(w, g)
            closure = old[:]
            for h in range(g, cap):
                closure[h] |= closure[h-g]
            assert all(closure[h] == (h>=nw[h % A]) for h in range(cap))
            w = nw


if __name__ == '__main__':
    selfcheck()
    ap = argparse.ArgumentParser()
    ap.add_argument('--min-B', type=int, default=2)
    ap.add_argument('--max-B', type=int, default=8)
    ap.add_argument('--rounds', type=int, default=5000)
    args = ap.parse_args()
    for B in range(args.min_B, args.max_B+1):
        print(json.dumps(search(B, args.rounds)), flush=True)
