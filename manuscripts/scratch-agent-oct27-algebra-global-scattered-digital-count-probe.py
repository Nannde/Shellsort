"""Sparse-seed shared acquisition without exponential modulus tables.

At each target boundary all earlier helpers are positive multiples of a
completed target, hence the old semigroup has an exact mixed digit cost.
During one target only we retain its helper multipliers as normalized
coins. Dijkstra modulo the nearest-anchor multiple tests all intermediate
positive closure, not only each retained helper separately.
"""
from heapq import heappush, heappop
from math import ceil, log2
from pathlib import Path
import json


def digit_count(residue, anchors):
    count = 0
    for v in reversed(anchors):
        units, residue = divmod(residue, 1 << v)
        count += units
    assert residue == 0
    return count


def initial_member(value, H, anchors):
    quotient, residue = divmod(value, H)
    return quotient >= digit_count(residue, anchors)


def compile_one(h, target, oldanchors):
    H = 1 << h
    gap = H+(1 << target)
    higher = min(v for v in oldanchors if v > target)
    multiplier_modulus = 1 << (higher-target)
    # A positive multiple modulus*gap is held by the higher anchor.
    distances = [10**100000]*multiplier_modulus
    distances[0] = 0
    word = []
    visited = 0

    def add_coin(coin):
        queue = []
        for residue in range(multiplier_modulus):
            following = (residue+coin) % multiplier_modulus
            cost = distances[residue]+coin
            if cost < distances[following]:
                distances[following] = cost
                heappush(queue, (cost, following))
        while queue:
            cost, residue = heappop(queue)
            if cost != distances[residue]:
                continue
            following = (residue+coin) % multiplier_modulus
            candidate = cost+coin
            if candidate < distances[following]:
                distances[following] = candidate
                heappush(queue, (candidate, following))

    def held(multiplier):
        # Mixed initial anchors may combine with NEW helpers. For each
        # helper-coin residue class, the cheapest helper cost is exact;
        # the old semigroup test is monotone upon adding the known
        # modulus*gap, so enumerate remaining feasible helper multiples.
        if initial_member(multiplier*gap, H, oldanchors):
            return True
        for cost in distances:
            if cost <= multiplier and initial_member((multiplier-cost)*gap,
                                                      H, oldanchors):
                return True
        return False

    def acquire(multiplier):
        nonlocal visited
        visited += 1
        if held(multiplier):
            return
        acquire(2*multiplier)
        acquire(3*multiplier)
        if held(multiplier):
            return
        word.append(multiplier)
        add_coin(multiplier)

    acquire(1)
    return word, visited


def construct(h, step):
    targets = sorted(set(range(0, h, step))|{h-1}, reverse=True)
    oldanchors = [0, h]  # h is the vacuous/retained H-multiple boundary.
    result = []
    for target in targets:
        if target == 0:
            continue
        word, visited = compile_one(h, target, oldanchors)
        oldanchors = sorted(set(oldanchors)|{target})
        result.append({'target':target, 'passes':len(word),
                       'visited':visited, 'multipliers':word})
    return {'h':h, 'step':step, 'passes':sum(row['passes'] for row in result),
            'cells':result}


def main():
    # Independent full physical-residue AP recursion for every small gate.
    import importlib.util
    spec = importlib.util.spec_from_file_location('old_scattered',
        'scratch_root_oct27_scattered_seed_probe.py')
    reference = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(reference)
    comparisons = 0
    for h in range(3, 13):
        for step in range(2, min(h, 6)+1):
            targets = sorted(set(range(0,h,step))|{h-1},reverse=True)
            actual = reference.compile_targets(h,targets)
            symbolic = construct(h,step)
            H = 1 << h
            symbolic_word = [multiplier*(H+(1 << cell['target']))
                             for cell in symbolic['cells']
                             for multiplier in cell['multipliers']]
            assert symbolic_word == actual['word'], (h,step)
            comparisons += len(symbolic_word)
    results = []
    for h in (8,10,12,14,24,32,48,64):
        result = construct(h, max(2,h.bit_length()))
        results.append(result)
        print(json.dumps({key:result[key] for key in ('h','step','passes')}),flush=True)
    Path(__file__).with_suffix('.json').write_text(json.dumps({
        'scope':'exact scalar semigroup positive coin checks; small complete words compared independently to full AP',
        'independent_fullAP_gate_comparisons': comparisons,
        'results':results},indent=2)+'\n',encoding='utf8')


if __name__=='__main__':
    main()
