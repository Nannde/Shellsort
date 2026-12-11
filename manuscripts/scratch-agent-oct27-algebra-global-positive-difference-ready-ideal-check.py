"""Independent arithmetic check of PD1--PD5; no old checker imports."""
from heapq import heappop, heappush
from math import gcd
from pathlib import Path
import json


def apery(a, generators):
    infinity = 1 + a * max(generators)
    w = [infinity] * a
    w[0] = 0
    queue = [(0, 0)]
    while queue:
        distance, residue = heappop(queue)
        if distance != w[residue]:
            continue
        for gap in generators:
            value = distance + gap
            following = value % a
            if value < w[following]:
                w[following] = value
                heappush(queue, (value, following))
    return w


def main():
    counts = dict(entries=0, ready_hole_checks=0, translate_checks=0,
                  physical_ready_passes=0, request_replacement_checks=0)
    examples = []
    for a in range(2, 41):
        for b in range(a + 1, 3 * a + 2):
            if gcd(a, b) != 1:
                continue
            counts['entries'] += 1
            w = apery(a, [a, b])
            held = lambda x: x >= 0 and x >= w[x % a]
            C = (a - 1) * (b - 1)
            assert max(w) - a + 1 == C
            roots = []
            for r, k in (((a + 1)//2, b//3), ((2*a + 2)//3, b//2)):
                if r < a:
                    x = b*r - a*k
                    assert x > 0 and not held(x)
                    assert held(2*x) and held(3*x)
                    roots.append(x)
            for d in range(1, C + 1):
                is_ready_hole = not held(d) and held(2*d) and held(3*d)
                covered = not held(d) and any(held(d-x) for x in roots)
                assert is_ready_hole == covered, (a, b, d, roots)
                counts['ready_hole_checks'] += 1
                if is_ready_hole:
                    counts['request_replacement_checks'] += 1
                    assert any(x <= d and held(d-x) for x in roots)
            for x in roots:
                following = apery(a, [a, b, x])
                for d in range(C + a + 1):
                    assert (d >= following[d % a]) == (held(d) or held(d-x))
                    counts['translate_checks'] += 1
            actual_generators = [a, b]
            actual = w
            for x in sorted(set(roots)):
                if x >= actual[x % a]:
                    continue
                assert 2*x >= actual[2*x % a] and 3*x >= actual[3*x % a]
                actual_generators.append(x)
                actual = apery(a, actual_generators)
                counts['physical_ready_passes'] += 1
            Cnew = max(actual) - a + 1
            assert Cnew <= (C+1)//2
            if b == a + 1 and a in (4, 8, 16, 32):
                examples.append(dict(a=a, b=b, roots=roots, old_conductor=C,
                                     new_conductor=Cnew))
    result = dict(scope='new PD arithmetic theorem checks only', counts=counts,
                  examples=examples)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result))


if __name__ == '__main__':
    main()
