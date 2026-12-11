"""Exact/anytime SMT maximization of total Shellsort moves (research scratch)."""

import argparse
import time

import z3


SCHEDULES = {
    128: (92, 88, 63, 45, 44, 20, 16, 12, 9, 6, 4, 3, 2, 1),
    256: (255, 237, 231, 215, 183, 167, 121, 73, 45, 39, 16, 12, 9, 5, 3, 2, 1),
}


def concrete_cost(word, schedule):
    state = list(word)
    counts = []
    for gap in schedule:
        count = 0
        for residue in range(gap):
            chain = list(range(residue, len(state), gap))
            for right in range(1, len(chain)):
                for left in range(right - 1, -1, -1):
                    i, j = chain[left], chain[left + 1]
                    if state[i] > state[j]:
                        state[i], state[j] = state[j], state[i]
                        count += 1
        counts.append(count)
    return counts


def build(dimension, schedule, decision=None):
    solver = z3.Optimize() if decision is None else z3.Solver()
    initial = [z3.Int(f"x_{i}") for i in range(dimension)]
    solver.add(z3.Distinct(initial))
    solver.add(*(z3.And(0 <= x, x < dimension) for x in initial))
    state = initial
    moves = []
    per_pass = []
    serial = 0
    for pass_no, gap in enumerate(schedule):
        current = list(state)
        charged = []
        # Fixed insertion-sort comparator network on every residue chain.
        for residue in range(gap):
            chain = list(range(residue, dimension, gap))
            for right in range(1, len(chain)):
                for left in range(right - 1, -1, -1):
                    i, j = chain[left], chain[left + 1]
                    a, b = current[i], current[j]
                    swap = z3.Bool(f"s_{serial}")
                    low = z3.Int(f"lo_{serial}")
                    high = z3.Int(f"hi_{serial}")
                    solver.add(swap == (a > b))
                    solver.add(low == z3.If(swap, b, a))
                    solver.add(high == z3.If(swap, a, b))
                    current[i], current[j] = low, high
                    charged.append(swap)
                    moves.append(swap)
                    serial += 1
        state = current
        per_pass.append(charged)
    objective = z3.Sum([z3.If(b, 1, 0) for b in moves])
    if decision is None:
        handle = solver.maximize(objective)
    else:
        solver.add(objective >= decision)
        handle = objective
    return solver, handle, initial, per_pass


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--dimension", type=int, default=128)
    parser.add_argument("--passes", type=int)
    parser.add_argument("--timeout-seconds", type=int, default=60)
    parser.add_argument("--at-least", type=int)
    args = parser.parse_args()
    schedule = SCHEDULES[args.dimension]
    if args.passes is not None:
        schedule = schedule[:args.passes]
    solver, handle, initial, per_pass = build(args.dimension, schedule, args.at_least)
    solver.set(timeout=args.timeout_seconds * 1000)
    started = time.time()
    answer = solver.check()
    elapsed = time.time() - started
    print("status", answer, "reason", solver.reason_unknown(), "seconds", round(elapsed, 3))
    if args.at_least is None:
        print("lower", handle.lower(), "upper", handle.upper())
    if answer == z3.sat:
        model = solver.model()
        word = [model.eval(x).as_long() for x in initial]
        counts = concrete_cost(word, schedule)
        print("word", word)
        print("per_pass", list(zip(schedule, counts)), "total", sum(counts))


if __name__ == "__main__":
    main()
