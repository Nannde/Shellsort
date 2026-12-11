"""Independent ordinary-input and numerical-semigroup checks.

Writes only this route's new audit. No frozen verifier is run or imported.
"""
import importlib.util
import itertools
import json
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("packing_compression", ROOT / "scratch-route-all-n-packing-compression.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
counts = dict(ordinary_permutations=0,matching_passes=0,interval_bounds=0,
              cyclic_arc_sets=0,apery_updates=0,residue_minima=0,
              complete_prefixes=0,actual_prefix_histories=0)


def pass_fee(state, gap):
    fee = 0
    for i in range(gap, len(state)):
        j = i
        while j >= gap and state[j-gap] > state[j]:
            state[j-gap], state[j] = state[j], state[j-gap]
            j -= gap
            fee += 1
    return fee


def held(state, gap):
    return all(state[i] <= state[i+gap] for i in range(len(state)-gap))


for n in range(1,9):
    for state in itertools.permutations(range(n)):
        counts["ordinary_permutations"] += 1
        orders = [True] + [held(state,g) for g in range(1,n)]
        def isheld(g):
            return g >= n or orders[g]
        for g in range(1,n):
            if not isheld(2*g) or not isheld(3*g):
                continue
            actual = pass_fee(list(state),g)
            starts = [i for i in range(n-g) if state[i] > state[i+g]]
            assert actual == len(starts)
            counts["matching_passes"] += 1
            for a in range(1,g+1):
                for b in range(a,g+1):
                    if all(isheld(g-d) and isheld(g+d) for d in range(a,b+1)):
                        assert actual*(a+b) <= n*a
                        counts["interval_bounds"] += 1

# Independent exhaustive circular-interval packing, including b<2a-1.
for n in range(2,16):
    for a in range(1,n//2+1):
        b = n-a
        maximum = 0
        for mask in range(1<<n):
            if mask.bit_count() <= maximum:
                continue
            chosen = [i for i in range(n) if mask>>i&1]
            if any(a<=j-i<=b for i,j in itertools.combinations(chosen,2)):
                continue
            maximum = len(chosen)
            counts["cyclic_arc_sets"] += 1
        assert maximum == a

for q in range(2,71):
    apery = tuple(r*(q+1) for r in range(q))
    for iteration in range(12):
        c,G = mod.invariants(apery)
        candidates = mod.fundamental_minima(apery)
        explicit = [g for g in range(1,c) if not mod.member(apery,g)
                    and mod.member(apery,2*g) and mod.member(apery,3*g)]
        least = tuple(sorted(min(g for g in explicit if g%q==v)
                             for v in range(1,q) if any(g%q==v for g in explicit)))
        assert tuple(sorted(candidates)) == least
        counts["residue_minima"] += 1
        if not candidates:
            break
        g = candidates[(q+iteration)%len(candidates)]
        after,gain = mod.adjoin_fundamental(apery,g)
        cap = max(c,mod.invariants(after)[0])+q
        old = [mod.member(apery,x) for x in range(cap)]
        coin = old[:]
        for x in range(g,cap):
            coin[x] |= coin[x-g]
        assert coin == [mod.member(after,x) for x in range(cap)]
        assert gain == sum(not x for x in old)-sum(not x for x in coin)
        counts["apery_updates"] += 1
        apery = after

for q in range(2,25):
    cert = mod.compression(q,max(2,int(q**1.35)),max_steps=200)
    assert cert["status"] == "CERTIFIED_FINITE_PARAMETER_COMPRESSION"
    checked = mod.check_certificate(q,cert["steps"])
    assert checked and checked[0] == cert["price"]
    counts["complete_prefixes"] += 1
    if q <= 6:
        for n in range(1,9):
            for state in itertools.permutations(range(n)):
                if not held(state,q) or not held(state,q+1):
                    continue
                cur,fee = list(state),0
                for step in cert["steps"]:
                    g = step["gap"]
                    actual = pass_fee(cur,g)
                    assert actual <= n*step["price"]
                    fee += actual
                assert fee <= n*cert["price"]
                assert all(held(cur,g) for g in range(cert["conductor"],n))
                counts["actual_prefix_histories"] += 1

audit = dict(status="PASS",scope="uniform proofs in accompanying note; finite independent checks",**counts)
(ROOT/"scratch-route-all-n-packing-compression-audit.json").write_text(json.dumps(audit,indent=2)+"\n",encoding="utf-8")
print(json.dumps(audit,indent=2))
