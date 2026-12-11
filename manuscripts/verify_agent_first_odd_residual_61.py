"""Actual residual rank trajectories after the first odd connector."""
import json
import random
from pathlib import Path
from verify_agent_budget_guarded_extraction_61 import sortpass, run, packed, budget


def source(H):
    return [v for i in range(H) for v in (H+i, i)]


def inv(x):
    return sum(a > b for i, a in enumerate(x) for b in x[i+1:])


def connector_cost(H, q):
    a = (H+(q-1)//2)//q
    return a*(H-(q-1)//2)-q*a*(a-1)//2


def low_parity(i, q):
    return (1+(i+(q+1)//2)//q) % 2


def from_parities(parities):
    out = [None]*len(parities)
    counters = [0, 0]
    for rank, parity in enumerate(parities):
        position = 2*counters[parity]+parity
        assert position < len(out) and out[position] is None
        out[position] = rank
        counters[parity] += 1
    assert all(v is not None for v in out)
    return out


def predicted(H, q):
    low = [low_parity(i, q) for i in range(H)]
    return from_parities(low+[1-v for v in reversed(low)])


def residual_from_parities(parities):
    counters = [0, 0]
    displacement = 0
    for rank, parity in enumerate(parities):
        position = 2*counters[parity]+parity
        displacement += abs(position-rank)
        counters[parity] += 1
    assert displacement % 2 == 0
    return displacement//2


def parity_pass(parities, h):
    x = from_parities(parities)
    positions = [0]*len(x)
    for i, rank in enumerate(x):
        positions[rank] = i
    chains = {}
    out = []
    moves = 0
    for rank, position in enumerate(positions):
        residue = position % h
        previous = chains.setdefault(residue, [])
        moves += sum(p > position for p in previous)
        out.append((residue+h*len(previous)) % 2)
        previous.append(position)
    return out, moves


def L(u):
    return source(u-1)+[2*u-2, 2*u-1]


def R(u):
    return [0, 1]+[v+2 for v in source(u-1)]


def router_state(H, u):
    blocks = [L(u)]*(H//(2*u))+[R(u)]*(H//(2*u))
    x = []
    for block in blocks:
        base = len(x)
        x.extend(base+v for v in block)
    x[H-1], x[H] = x[H], x[H-1]
    return x


def mobile_ledger(x, word, nodes):
    def J(state, band):
        lo, mid, hi = band
        return sum(a >= mid and b < mid for i, a in enumerate(state)
                   if lo <= a < hi for b in state[i+1:] if lo <= b < hi)
    initial = [J(x, band) for band in nodes]
    payments = [0]*len(nodes)
    largest = [0]*len(nodes)
    valid = [True]*len(nodes)
    for h in word:
        for end in range(h, len(x)):
            j = end
            while j >= h and x[j-h] > x[j]:
                i = j-h
                a, b = x[i], x[j]
                before = [J(x, band) for band in nodes]
                for k, (lo, mid, hi) in enumerate(nodes):
                    inside_a, inside_b = lo <= a < hi, lo <= b < hi
                    if inside_a != inside_b:
                        if any(lo <= v < hi for v in x[i+1:j]):
                            valid[k] = False
                    if inside_a and inside_b and b < mid <= a:
                        payments[k] += 1
                        largest[k] = max(largest[k], h)
                x[i], x[j] = b, a
                after = [J(x, band) for band in nodes]
                for k, (lo, mid, hi) in enumerate(nodes):
                    inside_a, inside_b = lo <= a < hi, lo <= b < hi
                    if inside_a != inside_b and valid[k]:
                        assert before[k] == after[k]
                    if inside_a and inside_b and b < mid <= a:
                        assert 1 <= before[k]-after[k] <= h
                j -= h
    for k in range(len(nodes)):
        if valid[k] and J(x, nodes[k]) == 0:
            assert initial[k] <= payments[k]*largest[k] if largest[k] else initial[k] == 0
    return initial, payments, valid


def ranktree(lo, hi):
    if hi-lo < 2:
        return []
    mid = (lo+hi)//2
    return [(lo, mid, hi)]+ranktree(lo, mid)+ranktree(mid, hi)


def main():
    transitions = even = exact = guarded = ledgers = ladder = recurrences = allocations = 0
    for H in range(1, 81):
        x = source(H)
        for q in range(1, 2*H, 2):
            y, c, w, roots = sortpass(x, q)
            assert y == predicted(H, q)
            assert w == connector_cost(H, q)
            assert all(y[i] < y[i+2] for i in range(len(y)-2))
            residual = inv(y)
            pos = {v:i for i, v in enumerate(y)}
            assert residual_from_parities([pos[i]%2 for i in range(2*H)]) == residual
            z, _, finalw, _ = sortpass(y, 1)
            assert z == list(range(2*H)) and finalw == residual
            for g in range(2, 2*H+1, 2):
                z, _, moves, _ = sortpass(y, g)
                assert z == y and moves == 0
                even += 1
            if H >= 8 and H & (H-1) == 0:
                if 3 <= q <= H//2:
                    assert w*8*q >= H*H
                    assert residual*36 >= H*q
                elif q > H//2:
                    assert residual*256 >= H*H
                assert w+residual >= H**1.5/256
            transitions += 1
    for H in (4, 8, 16, 32, 64, 128):
        x = source(H)
        y, _, w, _ = sortpass(x, H-1)
        assert w == H//2+1
        assert inv(y) == H*H//4-H//2+1
        low = [v for v in y if v < H]
        high = [v-H for v in y if v >= H]
        assert inv(low) == inv(high) == (H//2)*(H//2-1)//2
        assert sum(a >= H and b < H for i, a in enumerate(y) for b in y[i+1:]) == 1
        for q in (3, H-1, 2*H-1):
            y, _, _, _ = sortpass(x, q)
            if H <= 16:
                initial, payments, valid = mobile_ledger(y[:], [1], ranktree(0, 2*H))
                assert all(valid) and initial == payments
                assert sum(initial) == inv(y)
                ledgers += 1
            word = [g for g in range(2*H-2, 0, -2)]+[q]+[8, 6, 4, 2, 1]
            guard = 2*H-1
            globalx = packed(x, guard, 2, 3)
            _, c, globalw, roots = run(globalx, word)
            _, _, localw, _ = run(x, word)
            assert roots == 0 and globalw == 2*localw
            assert c == budget(len(globalx), word)+2*localw
            guarded += 1
        exact += 1
    for k in range(2, 10):
        H = 1 << k
        x = source(H)
        total = 0
        for ell in range(k):
            q = (H >> ell)-1
            x, _, w, _ = sortpass(x, q)
            total += w
            if q > 1:
                u = (q+1)//2
                assert x == router_state(H, u)
                assert inv(x) == H*(u-1)//2+1
            if ell in (0, k-1):
                assert w == H//2+1
            else:
                assert w == H//2
            ladder += 1
        assert total == H*k//2+2 and x == list(range(2*H))
    for u in range(2, 33):
        for local in (L(2*u), R(2*u)):
            y, _, w, _ = sortpass(local, 2*u-1)
            half = L(u) if local == L(2*u) else R(u)
            assert y == half+[v+2*u for v in half]
            assert w == u
    rng = random.Random(61198)
    for H in range(1, 25):
        for _ in range(10):
            x = source(H)
            parities = [1]*H+[0]*H
            for h in [rng.randrange(1, 2*H+3) for _ in range(12)]+[1]:
                parities, moves = parity_pass(parities, h)
                x, _, actual, _ = sortpass(x, h)
                assert x == from_parities(parities) and actual == moves
                assert residual_from_parities(parities) == inv(x)
                recurrences += 1
    for _ in range(120):
        sizes = rng.sample(range(2, 14), 4)
        word = [rng.choice([1, 3, 5, 7, 13, 29, 2, 4, 8, 16, 32]) for _ in range(12)]+[1]
        guard = max(h for h in word if h % 2 and any(h < 2*H for H in sizes))
        x = list(range(guard))
        total = 0
        for H in sizes:
            local = source(H)
            base = len(x)
            x.extend(base+v for v in local)
            _, _, w, _ = run(local, word)
            total += w
        x.extend(range(len(x), len(x)+3))
        y, c, w, roots = run(x, word)
        assert y == list(range(len(x))) and roots == 0
        assert w == total and c == budget(len(x), word)+total
        allocations += 1
    # Outside jumps may delete an internal reserve; no-leap is substantive.
    x = [2, 1, 0]
    initial, payments, valid = mobile_ledger(x, [2, 1], [(1, 2, 3)])
    assert initial == [1] and payments == [0] and valid == [False]
    result = dict(exact_odd_connector_states=transitions,
                  inert_post_connector_even_passes=even,
                  exact_largest_connector_residuals=exact,
                  guarded_actual_comparison_inputs=guarded,
                  mobile_rank_tree_ledgers=ledgers,
                  exact_odd_router_ladder_stages=ladder,
                  arbitrary_actual_parity_recurrence_passes=recurrences,
                  heterogeneous_guarded_rank_allocations=allocations,
                  outside_jump_obstruction=True,
                  all_checks_passed=True)
    Path('scratch-agent-first-odd-residual-audit-61.json').write_text(json.dumps(result, indent=2), encoding='utf-8')
    print(json.dumps(result))


if __name__ == '__main__':
    main()
