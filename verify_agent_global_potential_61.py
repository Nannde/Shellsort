"""Independent finite audit of a common-word risk-sensitive proof interface.

No frozen source is imported. Exact suffix moments below audit the transfer
lemma only; they are expressly not an asymptotic potential construction.
"""
from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import permutations, product
from pathlib import Path
import hashlib
import json


def complete_pass(x, gap):
    a = list(x)
    moves = comparisons = 0
    for i in range(gap, len(a)):
        j = i
        while j >= gap:
            comparisons += 1
            if a[j - gap] <= a[j]:
                break
            a[j - gap], a[j] = a[j], a[j - gap]
            moves += 1
            j -= gap
    return tuple(a), moves, comparisons


def word_ledger(x, word):
    a = x
    w = c = 0
    for gap in word:
        a, dw, dc = complete_pass(a, gap)
        w += dw
        c += dc
    return a, w, c


def expectation_counterexample(half):
    n = 2 * half
    words = [tuple(half + d for d in p) + (1,)
             for p in permutations(range(half))]
    maxima = [-1] * len(words)
    max_witnesses = [None] * len(words)
    maximum_mean = Fraction(-1)
    mean_witness = None
    rows = []
    for x in permutations(range(n)):
        costs = []
        for j, word in enumerate(words):
            out, moves, comparisons = word_ledger(x, word)
            assert out == tuple(range(n))
            assert moves <= comparisons <= moves + sum(n - g for g in word)
            costs.append(moves)
            if moves > maxima[j]:
                maxima[j], max_witnesses[j] = moves, x
        mean = Fraction(sum(costs), len(words))
        if mean > maximum_mean:
            maximum_mean, mean_witness = mean, x
        if n == 4:
            rows.append({"input": x, "moves": costs, "mean": str(mean)})
    expected = {2: (Fraction(3), 4), 3: (Fraction(22, 3), 9)}[half]
    assert (maximum_mean, min(maxima)) == expected
    assert min(maxima) > maximum_mean
    return {
        "n": n, "inputs": __import__("math").factorial(n),
        "words": words, "maximum_fixed_input_mean": str(maximum_mean),
        "mean_witness": mean_witness, "word_worst_moves": maxima,
        "word_worst_witnesses": max_witnesses,
        "best_support_word_worst_moves": min(maxima),
        "full_rows": rows,
    }


def risk_and_coalescence_audit(n=5, rounds=3, choices=(2, 3, 4), z=2):
    inputs = list(permutations(range(n)))
    identity_checks = atom_checks = coalescence_checks = 0
    reachable_state_checks = 0

    @lru_cache(None)
    def future_moment(x, remaining):
        if remaining == 0:
            out, cost, _ = complete_pass(x, 1)
            assert out == tuple(range(n))
            return Fraction(z ** cost)
        return sum(Fraction(z ** complete_pass(x, g)[1])
                   * future_moment(complete_pass(x, g)[0], remaining - 1)
                   for g in choices) / len(choices)

    initial_partition = sum(future_moment(x, rounds) for x in inputs)
    direct_partition = Fraction(0)
    for word in product(choices, repeat=rounds):
        direct_partition += sum(z ** word_ledger(x, word + (1,))[1]
                                for x in inputs)
    direct_partition /= len(choices) ** rounds
    assert initial_partition == direct_partition

    for depth in range(rounds + 1):
        for prefix in product(choices, repeat=depth):
            exact_mass = defaultdict(int)
            direct_states = []
            for x in inputs:
                y, cost, _ = word_ledger(x, prefix)
                exact_mass[y] += z ** cost
                direct_states.append((y, cost))
            if depth < rounds:
                for y in exact_mass:
                    reachable_state_checks += 1
                    parent = future_moment(y, rounds - depth)
                    terms = []
                    for g in choices:
                        y2, cost, _ = complete_pass(y, g)
                        term = z ** cost * future_moment(y2, rounds - depth - 1)
                        terms.append(term)
                        assert term <= len(choices) * parent
                        atom_checks += 1
                    assert sum(terms) == len(choices) * parent
                    identity_checks += 1
                for g in choices:
                    propagated = defaultdict(int)
                    for y, mass in exact_mass.items():
                        y2, cost, _ = complete_pass(y, g)
                        propagated[y2] += mass * z ** cost
                    direct = defaultdict(int)
                    for y, cost in direct_states:
                        y2, dw, _ = complete_pass(y, g)
                        direct[y2] += z ** (cost + dw)
                    assert propagated == direct
                    coalescence_checks += 1

    # Conditional expectation chooses one common gap from an ensemble. It
    # never chooses different gaps for different original inputs.
    mass = {x: 1 for x in inputs}
    chosen = []
    current_partition = initial_partition
    selection_checks = []
    for depth in range(rounds):
        candidates = []
        for g in choices:
            new_mass = defaultdict(int)
            for y, weight in mass.items():
                y2, dw, _ = complete_pass(y, g)
                new_mass[y2] += weight * z ** dw
            partition = sum(weight * future_moment(y, rounds - depth - 1)
                            for y, weight in new_mass.items())
            candidates.append((partition, g, dict(new_mass)))
        assert sum(p for p, _, _ in candidates) == len(choices) * current_partition
        partition, gap, mass = min(candidates, key=lambda t: (t[0], t[1]))
        assert partition <= current_partition
        chosen.append(gap)
        selection_checks.append({"prefix": chosen.copy(),
                                 "candidate_partitions": [str(t[0]) for t in candidates],
                                 "selected_partition": str(partition)})
        current_partition = partition
    terminal_partition = sum(weight * z ** complete_pass(y, 1)[1]
                             for y, weight in mass.items())
    assert terminal_partition == current_partition
    chosen.append(1)
    direct_terminal = sum(z ** word_ledger(x, chosen)[1] for x in inputs)
    assert direct_terminal == terminal_partition <= initial_partition
    worst = max(word_ledger(x, chosen)[1] for x in inputs)
    assert z ** worst <= terminal_partition
    return {
        "n": n, "inputs": len(inputs), "rounds": rounds,
        "choices": choices, "moment_base": z,
        "reachable_state_checks": reachable_state_checks,
        "conditional_moment_equalities": identity_checks,
        "atom_gate_checks": atom_checks,
        "coalesced_pushforward_checks": coalescence_checks,
        "initial_partition": str(initial_partition),
        "chosen_common_word": chosen,
        "terminal_partition": str(terminal_partition),
        "chosen_word_worst_moves": worst,
        "selection_checks": selection_checks,
        "scope": "Exact suffix oracle audits the transfer lemma; no asymptotic upper claim.",
    }


def prior_entropy_audit():
    checks = 0
    for a in ((1, 1), (1, 2, 7), (1, 2, 4, 8)):
        uniform_ratio = sum(a)
        for nums in product(range(1, 5), repeat=len(a)):
            prior = [Fraction(v, sum(nums)) for v in nums]
            ratio = sum(p * v for p, v in zip(prior, a)) / min(prior)
            assert ratio >= uniform_ratio
            checks += 1
        prior = [Fraction(1, len(a))] * len(a)
        assert sum(p * v for p, v in zip(prior, a)) / min(prior) == uniform_ratio
    return checks


def nonlinear_missing_lag_blindness_audit():
    cases = 0
    largest = None
    for n in range(2, 65, 2):
        m = n // 2
        x = tuple(v for i in range(m) for v in (m + i, i))
        for q in range(1, n, 2):
            y, moves, _ = complete_pass(x, q)
            formula = sum((n - t * q + 1) // 2
                          for t in range(1, n, 2) if t * q < n)
            assert moves == formula
            old = tuple(sum(max(x[i] - x[i + lag], 0)
                            for i in range(n - lag))
                        for lag in range(2, n, 2))
            new = tuple(sum(max(y[i] - y[i + lag], 0)
                            for i in range(n - lag))
                        for lag in range(2, n, 2))
            assert old == new == (0,) * (m - 1)
            if q == 1:
                assert moves == m * (m + 1) // 2
            cases += 1
            if largest is None or moves > largest["moves"]:
                largest = {"n": n, "gap": q, "moves": moves}
    return {"actual_complete_pass_cases": cases,
            "largest_case": largest,
            "scope": "Only potentials of the missing-even-lag span vector; not richer history state."}


def main():
    report = {
        "status": "PASS",
        "mean_quantifier_counterexamples": [expectation_counterexample(h) for h in (2, 3)],
        "risk_sensitive_transfer": risk_and_coalescence_audit(),
        "uniform_prior_minimax_checks": prior_entropy_audit(),
        "nonlinear_missing_lag_blindness": nonlinear_missing_lag_blindness_audit(),
    }
    report["verifier_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    output = Path(__file__).with_name("scratch-agent-global-potential-audit-61.json")
    output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": report["status"], "audit": str(output),
                      "risk": report["risk_sensitive_transfer"],
                      "prior_checks": report["uniform_prior_minimax_checks"]}, indent=2))


if __name__ == "__main__":
    main()
