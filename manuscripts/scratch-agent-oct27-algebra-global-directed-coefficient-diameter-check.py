"""Independent finite arithmetic check for the actual directed FC alphabet."""
import json
import math
from pathlib import Path


def compile_multiplier(h, target):
    modulus = 1 << h
    generators = {t: pow((3 - (1 << t)) % modulus, -1, modulus)
                  for t in range(2, h + 1)}
    base = math.prod(generators.values()) % modulus
    epsilon = 0 if (target * pow(base, -1, modulus)) % 4 == 1 else 1
    residual = target * pow(base * pow(generators[2], epsilon, modulus), -1,
                            modulus) % modulus
    bits = {}
    for t in range(2, h):
        assert (residual - 1) % (1 << t) == 0
        delta = generators[t] * pow(generators[t + 1], -1, modulus) % modulus
        assert (delta - 1) % (1 << t) == 0
        assert (delta - 1) % (1 << (t + 1)) != 0
        bit = int(residual % (1 << (t + 1)) != 1)
        bits[t] = bit
        if bit:
            residual = residual * pow(delta, -1, modulus) % modulus
    assert residual == 1
    exponents = {2: 1 + epsilon + bits[2], h: 1 - bits[h - 1]}
    for t in range(3, h):
        exponents[t] = 1 + bits[t] - bits[t - 1]
    assert min(exponents.values()) >= 0
    assert sum(exponents.values()) == h - 1 + epsilon
    exponents[2] %= 2
    word = [t for t in range(2, h + 1) for _ in range(exponents[t])]
    assert len(word) <= h
    endpoint = 1
    for t in word:
        endpoint = endpoint * generators[t] % modulus
    assert endpoint == target
    return word


def main():
    summaries = []
    for h in range(3, 15):
        lengths = [len(compile_multiplier(h, target))
                   for target in range(1, 1 << h, 2)]
        summaries.append({"h": h, "targets": len(lengths),
                          "max_compiled_length": max(lengths),
                          "mean_compiled_length": sum(lengths) / len(lengths)})
    result = {"kind": "exact_modular_arithmetic_not_float_spectrum",
              "checked_targets": sum(row["targets"] for row in summaries),
              "rows": summaries,
              "scope": "positive directed FC words; physical parent checks reused from FC"}
    path = Path(__file__).with_name(Path(__file__).stem.replace("-check", "-audit") + ".json")
    path.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
