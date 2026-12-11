import importlib.util
import itertools
import json
import random
import sys
from fractions import Fraction
from pathlib import Path

root = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("telescopic_moment", root / "scratch-route-all-n-telescopic-moment.py")
module = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = module
spec.loader.exec_module(module)
counts = {}


def count(label, number=1):
    counts[label] = counts.get(label, 0) + number


def moment(binary):
    low = binary.count(0)
    return sum(i for i, value in enumerate(binary) if not value) - low * (low - 1) // 2


def held(binary, gap):
    return all(binary[i] <= binary[i + gap] for i in range(len(binary) - gap))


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


# All real cyclic-mean vertices, plus exact rational convex combinations.
rng = random.Random(260317)
for length in range(2, 12):
    vertices = []
    for shift in range(length):
        values = [(i - shift) % length for i in range(length)]
        center = Fraction(sum(values), length)
        vertices.append([value - center for value in values])
    support = Fraction(length * length - 1, 12)
    for _ in range(60):
        weights = [rng.randrange(0, 20) for _ in vertices]
        if not sum(weights):
            weights[0] = 1
        values = [sum(Fraction(weight, sum(weights)) * vertex[i] for weight, vertex in zip(weights, vertices)) for i in range(length)]
        assert all(values[(i + 1) % length] - values[i] <= 1 for i in range(length))
        assert sum(value * value for value in values) / length <= support
        count("exact_cyclic_variance_simplex_checks")


for threshold in range(1, 121):
    binary, apery, data = module.apery_binary_attainer(threshold)
    assert all(held(binary, gap) for _, _, gap in data["frontier"])
    assert moment(binary) == data["moment_support"]
    mean = Fraction(sum(apery), len(apery))
    variance = sum((value - mean) ** 2 for value in apery) / len(apery)
    assert variance == data["variance_support"]
    count("ordinary_binary_exact_support_attainers")
    count("literal_Apery_variance_coordinates", len(apery))

# Independent enumeration of all small S-held binary arrays, rather than
# generating only the Apéry extremizer.
for threshold in range(1, 10):
    data = module.threshold_box(threshold)
    for n in range(1, 17):
        maximum = 0
        for binary in itertools.product((0, 1), repeat=n):
            if not all(held(binary, gap) for _, _, gap in data["frontier"]):
                continue
            value = moment(binary)
            assert value <= data["moment_support"]
            maximum = max(maximum, value)
            count("exhaustive_held_binary_moment_supports")
        if n >= data["conductor"]:
            assert maximum == data["moment_support"]
            count("exhaustive_attained_intrinsic_supports")


for n in [8, 13, 24, 48, 96, 193]:
    word = module.full_pratt_word(n)
    for _ in range(30):
        values = list(range(n)); rng.shuffle(values)
        initial = {cut: moment(tuple(int(value >= cut) for value in values)) for cut in range(1, n)}
        crossings = {cut: 0 for cut in initial}
        for gap in word:
            values, swaps = run_pass(values, gap)
            support = module.threshold_box(gap)["moment_support"]
            for cut in initial:
                binary = tuple(int(value >= cut) for value in values)
                assert moment(binary) <= support
                crossings[cut] += sum(low < cut <= high for low, high in swaps)
                count("actual_numeric_cut_support_checkpoints")
        for cut, value in crossings.items():
            envelope = module.exact_cut_envelope(n, initial[cut])
            assert value <= envelope <= module.elementary_uniform_cut_bound(initial[cut])
            count("whole_word_improved_cut_occupation")
        count("ordinary_joint_rank_span_histories")


for n in [17, 65, 257, 1025, 4097, 16385]:
    for value in [0, 1, 2, n, n * n // 8, n * n // 4]:
        assert module.exact_cut_envelope(n, value) <= module.elementary_uniform_cut_bound(value)
        count("growing_exact_scalar_occupation_envelopes")

huge = module.threshold_box(2**1000 + 3**500)
assert len(huge["frontier"]) < 1000
assert huge["moment_support"] > 0
count("thousand_bit_exact_support_without_q_array")

calibration = [{"threshold": h, "q": module.threshold_box(h)["q"],
                "conductor": module.threshold_box(h)["conductor"],
                "exact_M_support": module.threshold_box(h)["moment_support"]}
               for h in [2, 3, 4, 8, 16, 32, 64, 128, 256, 1024, 2**32]]
result = {"status": "PASS", "counts": counts, "calibration": calibration,
          "scope": "all-state binary moment exactness and actual whole-word rank-cut occupation; ordinary W upper not claimed"}
(root / "scratch-route-all-n-telescopic-moment-audit.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
print(json.dumps(result, indent=2))
