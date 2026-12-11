"""Independent literal verification; writes only its own new audit file."""
import importlib.util
import itertools
import json
import random
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("route_all_n_ferrers", here / "scratch-route-all-n-ferrers-completion.py")
module = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = module
spec.loader.exec_module(module)
counts = {}


def count(name, amount=1):
    counts[name] = counts.get(name, 0) + amount


def run_pass(values, gap):
    values = list(values)
    moves = comparisons = 0
    for index in range(gap, len(values)):
        value = values[index]
        target = index
        while target >= gap:
            comparisons += 1
            if values[target - gap] <= value:
                break
            values[target] = values[target - gap]
            target -= gap
            moves += 1
        values[target] = value
    return tuple(values), moves, comparisons


def held(values, gap):
    return all(values[i] < values[i + gap] for i in range(len(values) - gap))


def coin_dp(n, generators):
    reachable = [True] + [False] * (n - 1)
    for value in range(1, n):
        reachable[value] = any(gap <= value and reachable[value - gap] for gap in generators)
    return reachable


def independent_word(n, generators):
    reachable = coin_dp(n, generators)
    gaps = set()
    power2 = 1
    while power2 < n:
        power3 = 1
        while power2 * power3 < n:
            if not reachable[power2 * power3]:
                gaps.add(power2 * power3)
            power3 *= 3
        power2 *= 2
    return tuple(sorted(gaps, reverse=True))


rng = random.Random(539127)
# Includes noncofinite, no retained gaps, and large vacuous generators.
for n in range(1, 160):
    families = [(), (2,), (3,), (4, 9), (5, 7), (6, 10, 15), (12, 18),
                (16, 24, 54, 81), (n + 1,),
                tuple(sorted(set(rng.randrange(1, n + 5) for _ in range(5))))]
    for generators in families:
        descriptor = module.compile_completion(n, generators)
        assert descriptor.word() == independent_word(n, generators)
        assert descriptor.pass_count == len(descriptor.word())
        count("independent_coin_DP_frontiers")

# Check the monomial/additive characterization on many nontrivial frontiers.
smooth = [2**a * 3**b for a in range(5) for b in range(4)]
for _ in range(500):
    generators = tuple(rng.sample(smooth, rng.randrange(1, 8)))
    reach = coin_dp(1500, generators)
    for target in smooth:
        if target < len(reach):
            assert reach[target] == any(target % gap == 0 for gap in generators)
            count("smooth_additive_divisibility_identities")

# Exact finite matching caps, with a joint W/C attainer.
for n in range(1, 180):
    for gap in range(1, n + 2):
        source = list(range(n))
        lengths = []
        for residue in range(min(gap, n)):
            sites = list(range(residue, n, gap))
            lengths.append(len(sites))
            start = len(sites) % 2
            for k in range(start, len(sites) - 1, 2):
                i, j = sites[k:k+2]
                source[i], source[j] = source[j], source[i]
        assert held(source, 2 * gap) and held(source, 3 * gap)
        _, moves, comparisons = run_pass(source, gap)
        assert moves == sum(length // 2 for length in lengths) == module.matching_moves(n, gap)
        expected_c = sum(max(0, length - 1) + max(0, (length - 1) // 2) for length in lengths)
        assert comparisons == expected_c == module.matching_comparisons(n, gap)
        count("all_N_joint_matching_attainers")

# Literal exhaustive retained entries, never resetting an intermediate input.
for n in range(1, 8):
    families = [(), (2,), (3,), (4,), (4, 9), (2, 3), (3, 4), (5, 7)]
    for generators in families:
        descriptor = module.compile_completion(n, generators)
        word = descriptor.word()
        bounds = descriptor.bounds()
        for permutation in itertools.permutations(range(n)):
            if not all(held(permutation, gap) for gap in generators):
                continue
            values = permutation
            moves = comparisons = 0
            for gap in word:
                assert held(values, 2 * gap) and held(values, 3 * gap)
                before = values
                values, w, c = run_pass(values, gap)
                assert w <= module.matching_moves(n, gap)
                assert c <= module.matching_comparisons(n, gap)
                assert all(held(values, old) for old in generators)
                moves += w
                comparisons += c
                count("actual_tail_passes")
            assert values == tuple(range(n))
            assert moves <= bounds["moves_upper"] and comparisons <= bounds["comparisons_upper"]
            count("exhaustive_held_complete_histories")

# Paid original-input prefixes include arbitrary order/repeats and non-smooth gaps.
for n in range(2, 90):
    for _ in range(18):
        prefix = tuple(rng.randrange(1, n + 9) for _ in range(rng.randrange(1, 6)))
        certificate = module.paid_prefix_upper(n, prefix)
        values = list(range(n))
        rng.shuffle(values)
        moves = comparisons = 0
        for gap in certificate["word"]:
            values, w, c = run_pass(values, gap)
            moves += w
            comparisons += c
        assert values == tuple(range(n))
        assert moves <= certificate["moves_upper"]
        assert comparisons <= certificate["comparisons_upper"]
        count("paid_arbitrary_original_prefix_sorters")

# No q-array or actual N-array: symbolic smooth frontier with thousands of bits.
huge = module.compile_completion(2**4096 + 123, (2**2000, 3**1700), max_modulus=1)
assert huge.membership_mode == "smooth-frontier"
assert len(huge.rows) > 1700 and huge.pass_count > 100000
assert huge.rows[0] == 2000 and huge.rows[1700] == 0
count("huge_all_N_frontier_without_Apery")

for operation in [lambda: huge.word(max_passes=1),
                  lambda: module.compile_completion(100, (101, 103), max_modulus=10),
                  lambda: module.compile_completion(10**100, (), max_rows=1)]:
    try:
        operation()
    except module.ResourceUnknown:
        count("UNKNOWN_without_partial_word")
    else:
        raise AssertionError("resource limit was not respected")

calibration = module.compile_completion(200, (4, 9)).bounds()
assert module.compile_completion(200, (4, 9)).word() == (6, 3, 2, 1)
result = {"status": "PASS", "counts": counts,
          "calibration_N200_retained_4_9": calibration,
          "scope": "conditional sufficient tail; every actual acquisition prefix remains paid; no unrestricted optimum claim"}
(here / "scratch-route-all-n-ferrers-completion-audit.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
print(json.dumps(result, indent=2))
