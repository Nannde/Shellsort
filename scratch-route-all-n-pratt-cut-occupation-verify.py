"""Independent exact arithmetic and ordinary complete-pass histories."""
import importlib.util
import itertools
import json
import random
import sys
from fractions import Fraction
from pathlib import Path

root = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("pratt_cut_occupation", root / "scratch-route-all-n-pratt-cut-occupation.py")
module = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = module
spec.loader.exec_module(module)
counts = {}


def count(name, amount=1):
    counts[name] = counts.get(name, 0) + amount


def coin_membership(limit, generators):
    values = [True] + [False] * limit
    for i in range(1, limit + 1):
        values[i] = any(i >= g and values[i - g] for g in generators)
    return values


def moment(values, cut):
    low_positions = [i for i, value in enumerate(values) if value < cut]
    return sum(low_positions) - len(low_positions) * (len(low_positions) - 1) // 2


def run_pass(values, gap):
    values = list(values)
    swaps = []
    for i in range(gap, len(values)):
        j = i
        while j >= gap and values[j - gap] > values[j]:
            high, low = values[j - gap], values[j]
            swaps.append((low, high))
            values[j - gap], values[j] = low, high
            j -= gap
    return tuple(values), swaps


def independent_word(n):
    return tuple(sorted({value for value in range(1, n)
                         if strip(strip(value, 2), 3) == 1}, reverse=True))


def strip(value, base):
    while value % base == 0:
        value //= base
    return value


for threshold in range(1, 301):
    data = module.exact_pratt_conductor(threshold)
    generators = [value for _, _, value in data["generators"]]
    cap = data["conductor"]
    reachable = coin_membership(cap + 3 * max(generators) + 1, generators)
    exact = 0 if all(reachable) else max(i for i, yes in enumerate(reachable) if not yes) + 1
    assert exact == cap
    assert sum(not yes for yes in reachable) == data["genus"]
    count("exact_coin_DP_conductors_and_genera")
    if data["modulus"] <= 512:
        box = [0]
        for radix, value in data["digits"]:
            box = [old + digit * value for old in box for digit in range(radix)]
        assert len(box) == data["modulus"]
        assert len({value % data["modulus"] for value in box}) == len(box)
        for value in box:
            smaller_same_residue = range(value % data["modulus"], value, data["modulus"])
            assert all(not reachable[smaller] for smaller in smaller_same_residue)
        count("literal_exact_Apery_boxes", len(box))


def check_history(values, word, caps):
    values = tuple(values)
    n = len(values)
    cuts = sorted(set(values))[1:]
    initial = {cut: moment(values, cut) for cut in cuts}
    moments = {cut: [initial[cut]] for cut in cuts}
    crossings = {cut: 0 for cut in cuts}
    weighted = {cut: 0 for cut in cuts}
    all_swaps = 0
    for gap, cap in zip(word, caps):
        values, swaps = run_pass(values, gap)
        all_swaps += len(swaps)
        for cut in cuts:
            cross = sum(low < cut <= high for low, high in swaps)
            crossings[cut] += cross
            weighted[cut] += gap * cross
            after = moment(values, cut)
            assert moments[cut][-1] - after == gap * cross
            assert cap is None or after <= cap * cap // 4
            moments[cut].append(after)
            count("actual_cut_gap_moment_drops")
    for cut in cuts:
        assert weighted[cut] == initial[cut] - moments[cut][-1]
        envelope = module.record_cut_envelope(initial[cut], word, caps, moments[cut][-1])
        assert crossings[cut] <= envelope
        count("same_history_whole_word_cut_envelopes")
    if len(cuts) == 1:
        assert all_swaps == crossings[cuts[0]]
    return crossings, initial


for n in range(1, 8):
    word = independent_word(n)
    assert module.pratt_word(n) == word
    caps = [module.exact_pratt_conductor(gap)["conductor"] for gap in word]
    for permutation in itertools.permutations(range(n)):
        crossings, initial = check_history(permutation, word, caps)
        assert all(crossings[cut] <= module.elementary_pratt_cut_upper(initial[cut]) for cut in crossings)
        count("exhaustive_ordinary_Pratt_histories")
    for values in itertools.product((0, 1), repeat=n):
        crossings, initial = check_history(values, word, caps)
        count("exhaustive_binary_Pratt_histories")

rng = random.Random(882091)
for n in [8, 13, 25, 40, 63, 96, 127]:
    word = independent_word(n)
    caps = [module.exact_pratt_conductor(gap)["conductor"] for gap in word]
    for _ in range(30):
        values = list(range(n)); rng.shuffle(values)
        crossings, initial = check_history(values, word, caps)
        assert sum(crossings.values()) <= sum(module.pratt_cut_envelope(n, m) for m in initial.values())
        count("joint_rank_span_Pratt_histories")

# Every finite prefix cap below is separately computed from its literal
# semigroup plus the genuinely vacuous orders n,n+1. No Pratt assumption.
for n in range(2, 16):
    for _ in range(30):
        word = tuple(rng.randrange(1, n + 5) for _ in range(8))
        caps = []
        prefix = [n, n + 1]
        for gap in word:
            prefix.append(gap)
            reach = coin_membership(n * (n + 1) + 1, prefix)
            cap = 0 if all(reach) else max(i for i, yes in enumerate(reach) if not yes) + 1
            caps.append(cap)
        values = list(range(n)); rng.shuffle(values)
        check_history(values, word, caps)
        count("arbitrary_order_repeat_paid_whole_histories")

for n in [9, 17, 35, 64, 129, 257, 513, 1025, 2049]:
    for value in [0, 1, n, n * n // 8, n * n // 4]:
        assert module.pratt_cut_envelope(n, value) <= module.elementary_pratt_cut_upper(value)
        count("source_sensitive_uniform_scalar_envelopes")

huge = module.exact_pratt_conductor(2**1000 + 1234567)
assert len(huge["generators"]) < 1000 and huge["modulus"].bit_length() > 999
count("huge_symbolic_conductor_without_q_array")

calibration = []
for threshold in [2, 3, 4, 8, 16, 32, 64, 128, 256, 1024, 2**32]:
    data = module.exact_pratt_conductor(threshold)
    calibration.append({"threshold": threshold, "conductor": data["conductor"], "generators": len(data["generators"])})

result = {"status": "PASS", "counts": counts, "calibration": calibration,
          "scope": "whole-word binary-cut/rank-span occupation; not ordinary move-count NlogN"}
(root / "scratch-route-all-n-pratt-cut-occupation-audit.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
print(json.dumps(result, indent=2))
