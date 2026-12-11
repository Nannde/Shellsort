"""Independent finite checks; writes only this route's fresh audit file."""
import importlib.util
import itertools
import json
from math import gcd
from pathlib import Path

ROOT = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("smooth_orbit", ROOT / "scratch-route-all-n-smooth-orbit.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
counts = dict(coin_conductors=0, source_orbits=0, actual_passes=0,
              exhaustive_inputs=0, exhaustive_orbits=0, residue_fibers=0)


def dp_semigroup(generators, cap):
    member = [False] * (cap + 1)
    member[0] = True
    for i in range(1, cap + 1):
        member[i] = any(i >= g and member[i - g] for g in generators)
    return member


def held(state, gaps):
    return all(all(state[i] <= state[i + gap] for i in range(len(state) - gap))
               for gap in gaps if gap < len(state))


def literal_pass(state, gap):
    fee = 0
    for residue in range(min(gap, len(state))):
        chain = list(range(residue, len(state), gap))
        highs = 0
        for i in chain:
            if state[i]:
                highs += 1
            else:
                fee += highs
        ordered = sorted(state[i] for i in chain)
        for i, value in zip(chain, ordered):
            state[i] = value
    return fee


for p in range(2, 8):
    for r in range(p + 1, 12):
        if gcd(p, r) != 1:
            continue
        for h in range(1, 81):
            data = mod.threshold_data(h, p, r)
            c = data["conductor"]
            if c > 16000:
                continue
            gens = [x[2] for x in data["frontier"]]
            membership = dp_semigroup(gens, c + max(gens))
            holes = [i for i, yes in enumerate(membership) if not yes]
            assert (max(holes) + 1 if holes else 0) == c
            assert len(holes) == c // 2
            source, _ = mod.hole_source(h, p, r)
            assert source == [int(membership[i]) for i in range(c)]
            assert mod.moment(source) == data["moment"]
            counts["coin_conductors"] += 1
            if h <= 40 or h % 11 == 0:
                for padding in (0, 1, 3):
                    state = source + [1] * padding
                    for gap in data["missing"]:
                        fee = literal_pass(state, gap)
                        assert fee == data["gamma"] * gap
                        counts["actual_passes"] += 1
                    assert state == sorted(state)
                    counts["source_orbits"] += 1
            # Verify the exact fiber equality for the first several stages.
            if h <= 15:
                larger = list(gens)
                for gap in data["missing"]:
                    old = dp_semigroup(larger, c + p * r * gap)
                    new = dp_semigroup(larger + [gap], len(old) - 1)
                    for residue in range(gap):
                        m = next(i for i in range(residue, len(new), gap) if new[i])
                        local = dp_semigroup([p, r], (len(old) - 1 - m) // gap)
                        assert all(old[m + t * gap] == local[t] for t in range(len(local)))
                        counts["residue_fibers"] += 1
                    larger.append(gap)

for p, r, h in ((2, 3, 2), (2, 3, 3), (2, 3, 4),
                (2, 5, 2), (2, 5, 3), (3, 4, 2)):
    data = mod.threshold_data(h, p, r)
    for n in range(data["conductor"], min(data["conductor"] + 3, 15)):
        maximum = 0
        for bits in itertools.product((0, 1), repeat=n):
            if not held(bits, [x[2] for x in data["frontier"]]):
                continue
            counts["exhaustive_inputs"] += 1
            state, fee = list(bits), 0
            for gap in data["missing"]:
                step = literal_pass(state, gap)
                assert step <= data["gamma"] * gap
                fee += step
            assert state == sorted(state)
            maximum = max(maximum, fee)
        assert maximum == data["gamma"] * sum(data["missing"])
        counts["exhaustive_orbits"] += 1

audit = dict(status="PASS", scope="uniform theorem in accompanying proof; independent finite checks below", **counts)
(ROOT / "scratch-route-all-n-smooth-orbit-audit.json").write_text(json.dumps(audit, indent=2) + "\n", encoding="utf-8")
print(json.dumps(audit, indent=2))
