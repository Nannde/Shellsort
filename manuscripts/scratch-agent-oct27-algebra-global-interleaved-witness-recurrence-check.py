"""Exact rational check of IW supersolutions, not a literal sorting audit."""
from fractions import Fraction as F
from pathlib import Path
import json


def main():
    states = 0
    cases = 0
    for h in range(3, 21):
        for k in range(min(h, 5)):
            b = h-k-1
            for t in (1, 2, min(3, h), max(1, h//2), h):
                previous = [F(2**v * (2**h+1), 2**h) for v in range(b+1)]
                for row in range(1, 21):
                    current = [F(0)]*(b+1)
                    def parent(v):
                        if v >= h:
                            return F(0)
                        return current[v] if v <= b else F(k+1)
                    for v in reversed(range(b+1)):
                        # Error +1 dominates every genuine congruence rounding.
                        current[v] = max(parent(v+1)/2,
                                         (previous[v]+parent(v+t))/3)+1
                        upper = F(k+3)+F(2**(b+1), 2**row)
                        assert current[v] <= upper
                        states += 1
                    assert current[b] >= F(2**b, 3**row)
                    previous = current
                cases += 1
    result = {"kind": "exact_rational_witness_operator_not_actual_Shellsort",
              "parameter_cases": cases, "state_inequalities": states,
              "adversarial_rounding_error": 1, "h_range": [3, 20]}
    output = Path(__file__).with_name(Path(__file__).stem.replace("-check", "-audit")+".json")
    output.write_text(json.dumps(result, indent=2)+"\n", encoding="utf-8")
    print(json.dumps(result))


if __name__ == "__main__":
    main()
