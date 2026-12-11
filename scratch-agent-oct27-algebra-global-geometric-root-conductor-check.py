"""Independent positive-cover checks; no floating spectral calculation."""
import heapq
import json
from pathlib import Path


def apery(modulus, generators):
    distance = [10**30] * modulus
    distance[0] = 0
    queue = [(0, 0)]
    while queue:
        cost, residue = heapq.heappop(queue)
        if distance[residue] != cost:
            continue
        for gap in generators:
            following = (residue + gap) % modulus
            candidate = cost + gap
            if candidate < distance[following]:
                distance[following] = candidate
                heapq.heappush(queue, (candidate, following))
    return distance


def main():
    intervals = 0
    for p in (5, 13, 29):
        values = {0}
        for ell in range(4):
            values = {a + b * (-p)**ell for a in values for b in range(p)}
            assert len(values) == p**(ell + 1)
            assert max(values) - min(values) + 1 == len(values)
            intervals += 1
    rows = []
    for h in range(3, 14):
        modulus = 1 << h
        for t in range(3, min(h, 7) + 1):
            p = (1 << t) - 3
            length, power = 0, 1
            while power < modulus:
                length += 1
                power *= p
            roots = [pow(-p, -j, modulus) for j in range(length + 1)]
            gaps = [modulus + root for root in roots]
            distances = apery(modulus, gaps)
            bound = 2 * modulus * (p - 1) * (length + 1) - modulus + 1
            conductor = max(distances) - modulus + 1
            assert conductor <= bound
            assert all(distance <= bound + modulus - 1 for distance in distances)
            for integer in range(bound, bound + 2 * modulus):
                assert integer >= distances[integer % modulus]
            rows.append({"h": h, "t": t, "p": p, "renewals": length,
                         "actual_conductor": conductor, "claimed_bound": bound})
    result = {"negative_base_intervals": intervals,
              "semigroup_states": len(rows), "rows": rows,
              "scope": "exact positive arithmetic; physical FC costs retained"}
    output = Path(__file__).with_name(Path(__file__).stem.replace("-check", "-audit") + ".json")
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({key: value for key, value in result.items() if key != "rows"}))


if __name__ == "__main__":
    main()
