"""Independent integer checks for the single-crossarc/hole-potential note."""

import argparse


def triangle(z):
    return z * (z + 1) // 2


def constrained_source(a, b, p, q):
    """Literal legal-grid DP; no priced-branch formula enters this routine."""
    table = [[None] * (b + 1) for _ in range(a + 1)]
    table[a][b] = 0
    states = 0
    for i in range(a, -1, -1):
        for j in range(b, -1, -1):
            if i <= p and j > q:
                continue
            states += 1
            if i == a and j == b:
                continue
            choices = []
            if i < a:
                choices.append(max(min(b, i) - j, 0) + table[i + 1][j])
            if j < b and (j != q or i > p):
                choices.append(max(min(a, j + 1) - i, 0) + table[i][j + 1])
            table[i][j] = max(choices)
    return table[0][0], states


def verify_crossarcs(max_b):
    instances = states = gates = 0
    for b in range(1, max_b + 1):
        for a in (b, b + 1):
            for p in range(a):
                for q in range(b):
                    value, count = constrained_source(a, b, p, q)
                    proposed = max(a * (a - 1) // 2,
                                   b * (b + 1) // 2 - (p + 1) * (b - q))
                    assert value == proposed, (a, b, p, q, value, proposed)
                    instances += 1
                    states += count
                    # Direct pair-count derivation of the through-gate C.
                    for j in range(q + 1):
                        selected_internal = max(
                            sum(min(j, u) for u in range(p)),
                            sum(min(p, v + 1) for v in range(j)))
                        selected_remaining = (
                            sum(max(u - j, 0) for u in range(p))
                            + sum(max(v + 1 - p, 0) for v in range(j)))
                        through_gate = (selected_internal + selected_remaining
                                        + max(p - j, 0))
                        simple = triangle(p) - j if j < p else triangle(j)
                        assert through_gate == simple, (p, j)
                        gates += 1
    return instances, states, gates


def semigroup_below(limit, k):
    """Independent additive closure rather than the residue formula."""
    members = {0}
    for d in range(1, limit + 1):
        if d - k in members or d - k - 1 in members:
            members.add(d)
    return members


def verify_holes(max_n=11, max_k=5):
    ideals = edges = cases = 0
    for n in range(1, max_n + 1):
        for h in range(1, min(n, 3) + 1):
            for k in range(1, max_k + 1):
                members = semigroup_below(n, k)
                predecessors = [0] * n
                hole_pairs = []
                for x in range(n):
                    for y in range(x + 1, n):
                        if (y - x) % h:
                            continue
                        if (y - x) // h in members:
                            predecessors[y] |= 1 << x
                        else:
                            hole_pairs.append((x, y))
                lengths = [len(range(r, n, h)) for r in range(h)]
                source = sum(max(length - d, 0)
                             for d in range(1, n)
                             if d not in members for length in lengths)
                assert source == len(hole_pairs)
                assert source <= n * k * (k - 1) // 2
                full = (1 << n) - 1
                for selected in range(1 << n):
                    if any((selected >> y) & 1
                           and predecessors[y] & selected != predecessors[y]
                           for y in range(n)):
                        continue
                    ideals += 1
                    remaining = full ^ selected
                    inventory = sum((remaining >> x) & (remaining >> y) & 1
                                    for x, y in hole_pairs)
                    for z in range(n):
                        if selected >> z & 1:
                            continue
                        if predecessors[z] & selected != predecessors[z]:
                            continue
                        after = remaining ^ (1 << z)
                        later_inventory = sum((after >> x) & (after >> y) & 1
                                              for x, y in hole_pairs)
                        reward = sum((remaining >> x) & 1
                                     for x in range(z) if (z - x) % h == 0)
                        assert inventory - later_inventory >= reward, (
                            n, h, k, selected, z, inventory, later_inventory,
                            reward)
                        edges += 1
                cases += 1
    # Check the full genus with closure extending beyond the conductor.
    for k in range(1, max_k + 1):
        members = semigroup_below(k * (k + 1), k)
        holes = [d for d in range(1, k * (k + 1)) if d not in members]
        assert len(holes) == k * (k - 1) // 2
        for d in range(k * (k + 1)):
            quotient, residue = divmod(d, k)
            assert (d in members) == (quotient >= residue)
    return cases, ideals, edges


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-b", type=int, default=32)
    args = parser.parse_args()
    instances, states, gates = verify_crossarcs(args.max_b)
    print(f"single arc: {instances} instances, {states} legal grid states, "
          f"{gates} independently counted gates; all exact")
    cases, ideals, edges = verify_holes()
    print(f"hole supersolution: {cases} posets, {ideals} ideals, {edges} "
          "legal edges; all inequalities verified")
