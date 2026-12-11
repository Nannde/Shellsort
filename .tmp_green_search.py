import argparse
import heapq
import math
import random
from dataclasses import dataclass


def add_gap(semigroup, gap, dimension):
    cutoff = (1 << dimension) - 1
    shift = gap
    while shift < dimension:
        semigroup |= (semigroup << shift) & cutoff
        shift *= 2
    return semigroup


def green_charge(semigroup, gap, dimension):
    counts = [0] * gap
    area = 0
    best = (0, 0, 0)
    for u in range(dimension):
        residue = u % gap
        if (semigroup >> u) & 1:
            counts[residue] += 1
        else:
            area += counts[residue]
        value = (dimension // (u + 1)) * area
        if value > best[0]:
            best = (value, u + 1, area)
    return best


def score_sequence(seq, dimension):
    semigroup = 1
    values = []
    for gap in seq:
        values.append(green_charge(semigroup, gap, dimension))
        semigroup = add_gap(semigroup, gap, dimension)
    return values


def heur(seq, dimension):
    charge = score_sequence(seq, dimension)
    maximum = max(q[0] for q in charge)
    return (maximum, sum(q[0] for q in charge), len(seq))


def hill(dimension, size, tries, iterations, seed):
    rng = random.Random(seed)
    best = None
    best_seq = None
    for trial in range(tries):
        if trial == 0:
            vals = {1}
            for k in range(1, dimension.bit_length()):
                vals.add(1 << k)
                vals.add((1 << k) - 1)
            seq = tuple(sorted((g for g in vals if g < dimension), reverse=True))
            if len(seq) != size:
                trial = 1
        if trial > 0:
            seq = tuple(sorted(rng.sample(range(2, dimension), size - 1) + [1], reverse=True))
        cur = heur(seq, dimension)
        for it in range(iterations):
            i = rng.randrange(size - 1)
            lo = seq[i + 1] + 1
            hi = (dimension - 1) if i == 0 else (seq[i - 1] - 1)
            if lo > hi:
                continue
            if rng.random() < .8:
                proposal = seq[i] + rng.choice([-16, -8, -4, -2, -1, 1, 2, 4, 8, 16])
                proposal = min(hi, max(lo, proposal))
            else:
                proposal = rng.randint(lo, hi)
            if proposal == seq[i]:
                continue
            cand = seq[:i] + (proposal,) + seq[i + 1:]
            new = heur(cand, dimension)
            if new < cur or rng.random() < .02 * (1 - it / iterations):
                seq, cur = cand, new
            if best is None or cur < best:
                best, best_seq = cur, seq
                print('BEST', dimension, size, trial, it, best, best_seq, flush=True)
    print('RESULT', dimension, size, best, best_seq, flush=True)
    print('DETAIL', list(zip(best_seq, score_sequence(best_seq, dimension))), flush=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--dimension', type=int, default=128)
    parser.add_argument('--size', type=int, default=14)
    parser.add_argument('--tries', type=int, default=5)
    parser.add_argument('--iterations', type=int, default=2000)
    parser.add_argument('--seed', type=int, default=91)
    parser.add_argument('--ratio', type=float, default=0)
    parser.add_argument('--quiet', action='store_true')
    args = parser.parse_args()
    if args.ratio:
        hill_ratio(args.dimension, args.size, args.tries, args.iterations, args.seed, args.ratio, args.quiet)
    else:
        hill(args.dimension, args.size, args.tries, args.iterations, args.seed)


def hill_ratio(dimension, size, tries, iterations, seed, ratio, quiet):
    rng = random.Random(seed)
    best = None
    best_seq = None
    ascending = [1, dimension - 1]
    while len(ascending) < size:
        candidates = [(math.log(ascending[j+1]/ascending[j]), j) for j in range(len(ascending)-1)
                      if ascending[j+1]-ascending[j] > 1]
        _, j = max(candidates)
        value = max(ascending[j]+1, min(ascending[j+1]-1, round(math.sqrt(ascending[j]*ascending[j+1]))))
        ascending.insert(j+1, value)
    geometric = tuple(reversed(ascending))
    for trial in range(tries):
        seq = geometric if trial == 0 else best_seq
        cur = heur(seq, dimension)
        for it in range(iterations):
            i = rng.randrange(size - 1)
            lo = seq[i + 1] + 1
            hi = (dimension - 1) if i == 0 else (seq[i - 1] - 1)
            lo = max(lo, math.ceil(((dimension if i == 0 else seq[i - 1]) / ratio) - 1e-9))
            hi = min(hi, math.floor(seq[i + 1] * ratio + 1e-9))
            if lo > hi:
                continue
            if rng.random() < .65:
                proposal = min(hi, max(lo, seq[i] + rng.choice([-8, -4, -2, -1, 1, 2, 4, 8])))
            else:
                proposal = rng.randint(lo, hi)
            if proposal == seq[i]:
                continue
            cand = seq[:i] + (proposal,) + seq[i + 1:]
            new = heur(cand, dimension)
            if new < cur or rng.random() < .035 * (1 - it / iterations):
                seq, cur = cand, new
            if best is None or cur < best:
                best, best_seq = cur, seq
                if not quiet:
                    print('BEST', dimension, size, trial, it, best, best_seq, flush=True)
    print('RESULT', dimension, size, ratio, best, best_seq, flush=True)
    print('DETAIL', list(zip(best_seq, score_sequence(best_seq, dimension))), flush=True)


if __name__ == '__main__':
    main()
