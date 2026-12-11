"""Exact retained-semigroup exploratory search with the NEW kernel tariff.

This never certifies an asymptotic improvement. The tariff min(z,log²(z+1))
omits absolute constants of the proved CB finite-kernel bound; it is used
only to find growing structural motifs. States and quotient genera are exact.
No frozen registration/verifier is read or changed.
"""
import argparse
import json
import math
import random


def extend(state, g, mask, n):
    step = g
    while step < n:
        state |= (state << step) & mask
        step *= 2
    return state


def price(z, exponent=2.0):
    return min(z, math.log2(1+z)**exponent)


class Model:
    def __init__(self, n):
        self.n = n
        self.mask = (1 << n)-1
        self.mult = [0]*n
        for g in range(1, n):
            self.mult[g] = sum(1 << k for k in range(g, n, g))

    def options(self, state):
        holes = self.mask ^ state
        out = []
        for g in range(1, holes.bit_length()):
            if holes >> g & 1:
                z = (holes & self.mult[g]).bit_count()
                new = extend(state, g, self.mask, self.n)
                out.append((g, z, price(z), new))
        return out


def greedy(model, policy=0, seed=0, temperature=0.0):
    rng = random.Random(seed)
    state = 1
    result = []
    total = 0.0
    while not state & 2:
        holes = model.mask ^ state
        genus = holes.bit_count()
        C = holes.bit_length()
        opts = model.options(state)
        scored = []
        for g, z, cost, new in opts:
            rem = model.mask ^ new
            newgenus = rem.bit_count()
            newC = rem.bit_length()
            # Logarithmic progress potentials are scale homogeneous. Their
            # constants do not constitute a claimed amortized proof.
            if policy == 0:
                gain = math.log2(1+genus)**2-math.log2(1+newgenus)**2
            elif policy == 1:
                gain = math.log2(max(C, 1))**2-math.log2(max(newC, 1))**2
            elif policy == 2:
                gain = math.log2(1+genus)-math.log2(1+newgenus)
            elif policy == 3:
                gain = genus-newgenus
            elif policy == 4:
                gain = C-newC
            else:
                # A cheap lookahead is the cost of buying gap1 next.
                gain = price(genus)-price(newgenus)
            score = gain/cost if cost else float('inf')
            if temperature:
                score *= math.exp(temperature*rng.gammavariate(1, 1))
            scored.append((score, -cost, -newgenus, -g, g, z, cost, new))
        _, _, _, _, g, z, cost, new = max(scored)
        result.append(dict(g=g, z=z, cost=cost,
                           C_before=C, C_after=(model.mask ^ new).bit_length(),
                           genus_after=(model.mask ^ new).bit_count()))
        total += cost
        state = new
    return dict(N=model.n, cost=total, normalized=total/math.log2(model.n)**2,
                requests=len(result), policy=policy, word=result)


def smooth_word(n):
    out = set()
    a = 1
    while a < n:
        b = a
        while b < n:
            out.add(b)
            b *= 3
        a *= 2
    return sorted(out, reverse=True)


def evaluate(model, word, detail=False):
    state = 1
    cost = 0.0
    kept = []
    trace = []
    for g in word:
        if not (state >> g & 1):
            z = ((model.mask ^ state) & model.mult[g]).bit_count()
            cost += price(z)
            state = extend(state, g, model.mask, model.n)
            kept.append(g)
            if detail:
                trace.append((g, z, price(z),
                              (model.mask ^ state).bit_count()))
    assert state & 2
    return (cost, kept, trace) if detail else (cost, kept)


def mutate_search(model, rounds=10000, seed=1):
    rng = random.Random(seed)
    baseline = smooth_word(model.n)
    bestcost, best = evaluate(model, baseline)
    now, nowcost = best[:], bestcost
    for turn in range(rounds):
        trial = now[:]
        op = rng.randrange(7)
        if op in (0, 1) and len(trial) > 1:
            i = rng.randrange(len(trial)-1)
            del trial[i:i+1+(op == 1)*rng.randrange(1, 6)]
            if not trial or trial[-1] != 1:
                trial.append(1)
        elif op in (2, 3):
            i = rng.randrange(len(trial))
            g = rng.randrange(2, model.n)
            trial.insert(i, g)
        elif op == 4 and len(trial) > 2:
            i, j = rng.sample(range(len(trial)-1), 2)
            trial[i], trial[j] = trial[j], trial[i]
        elif op == 5 and len(trial) > 2:
            i = rng.randrange(len(trial)-1)
            old = trial[i]
            trial[i] = max(2, min(model.n-1, old+rng.choice((-3,-2,-1,1,2,3))))
        else:
            i, j = sorted(rng.sample(range(len(trial)), 2))
            g = rng.randrange(2, model.n)
            trial[i:j] = [g]
        cost, trial = evaluate(model, trial)
        temp = 0.6*(1-turn/max(rounds,1))+0.05
        if cost <= nowcost or rng.random() < math.exp(min(0, (nowcost-cost)/temp)):
            now, nowcost = trial, cost
        if cost < bestcost-1e-9:
            best, bestcost = trial, cost
        if turn and turn % 1000 == 0:
            now, nowcost = best[:], bestcost
    cost, best, trace = evaluate(model, best, True)
    return dict(N=model.n, baseline=len(baseline), cost=cost,
                normalized=cost/math.log2(model.n)**2,
                support=best, trace=trace)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--min-j', type=int, default=5)
    ap.add_argument('--max-j', type=int, default=12)
    ap.add_argument('--rounds', type=int, default=8)
    ap.add_argument('--words', action='store_true')
    ap.add_argument('--mutations', type=int, default=0)
    args = ap.parse_args()
    for j in range(args.min_j, args.max_j+1):
        model = Model(2**j)
        if args.mutations:
            print(json.dumps(mutate_search(model, args.mutations, 1000+j)), flush=True)
            continue
        best = None
        for policy in range(6):
            for rep in range(args.rounds):
                result = greedy(model, policy, 100000*j+100*policy+rep,
                                0 if rep == 0 else 0.08)
                if best is None or result['cost'] < best['cost']:
                    best = result
        if not args.words:
            best['support'] = [cell['g'] for cell in best.pop('word')]
        print(json.dumps(best), flush=True)


if __name__ == '__main__':
    main()
