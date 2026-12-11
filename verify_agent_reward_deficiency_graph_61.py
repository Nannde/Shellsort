"""Literal physical-history audit of the reward-deficiency graph budget."""
from itertools import product
from math import comb, cos, pi, sqrt, floor
from random import Random


def edges_and_gap(h, kind):
    if kind == "complete":
        return {(c, d) for c in range(h) for d in range(c + 1, h)}, h - 1, h
    edges = {tuple(sorted((c, (c + 1) % h))) for c in range(h)}
    return edges, (1 if h == 2 else 2), (2 if h == 2 else 2 - 2 * cos(2 * pi / h))


def check(h, k, offsets, edges, degree, gamma, values):
    n = 2 * k * h
    gaps = [k * h] + [k * h + s for s in offsets]
    assert sorted(values) == list(range(n))
    assert all(values[i] < values[i + g] for g in gaps for i in range(n - g))
    reward = sum(values[i] > values[j] for i in range(n)
                 for j in range(i + h, n, h))
    ceiling = 3 * h * comb(k, 2)
    deficit = ceiling - reward
    assert deficit >= 0
    energy_total = fields = 0
    for t in range(n + 1):
        eta = [int(values[r] < t) + int(values[r + k * h] < t)
               for r in range(k * h)]
        p = [sum(eta[c + a * h] == 1 for a in range(k)) for c in range(h)]
        heights = [sum(eta[c + a * h] for a in range(k)) for c in range(h)]
        assert sum(comb(v, 2) for v in p) <= deficit
        for c, d in edges:
            assert abs(heights[c] - heights[d]) <= p[c] + p[d] + 2
        energy = sum((heights[c] - heights[d]) ** 2 for c, d in edges)
        assert energy <= 4 * degree * (3 * deficit + 2 * h)
        variance = sum((v - t / h) ** 2 for v in heights)
        assert variance <= energy / gamma + 1e-7
        q, r = divmod(t, h)
        ham = sum(abs(v - q - int(c < r)) for c, v in enumerate(heights))
        assert ham <= h * (sqrt((12 * deficit / h + 8) * degree / gamma) + .5) + 1e-7
        energy_total += energy
        fields += 1
    post = values[:]
    for c in range(h):
        post[c::h] = sorted(values[c::h])
    terminal = sum(abs(i - v) for i, v in enumerate(post)) / h
    assert terminal <= n * (sqrt((12 * deficit / h + 8) * degree / gamma) + .5) + 1e-7
    return reward, terminal, fields


def literal_extension(h, k, offsets, rng):
    n = 2 * k * h
    successors = [[] for _ in range(n)]
    incoming = [0] * n
    for gap in [k * h] + [k * h + s for s in offsets]:
        for i in range(n - gap):
            successors[i].append(i + gap)
            incoming[i + gap] += 1
    avail = [i for i in range(n) if incoming[i] == 0]
    values = [-1] * n
    rank = 0
    while avail:
        v = avail.pop(rng.randrange(len(avail)))
        values[v] = rank
        rank += 1
        for w in successors[v]:
            incoming[w] -= 1
            if incoming[w] == 0:
                avail.append(w)
    assert rank == n
    return values


def main():
    rng = Random(61151)
    assignments = fields = 0
    for h in range(2, 10):
        for k in range(2, 13):
            for kind in ("cycle", "complete"):
                offsets = {1, h - 1} if kind == "cycle" else set(range(1, h))
                edges, degree, gamma = edges_and_gap(h, kind)
                n = 2 * k * h
                scored = [( -2 * r + (2 * max(offsets) + 1) * e, r + e * k * h)
                          for r in range(k * h) for e in range(2)]
                values = [-1] * n
                for rank, (_, pos) in enumerate(sorted(scored)):
                    values[pos] = rank
                reward, _, count = check(h, k, offsets, edges, degree, gamma, values)
                assert reward == 3 * h * comb(k, 2)
                assignments += 1
                fields += count
                terminal_witness = [-1] * n
                for c in range(h):
                    for a in range(k):
                        v = k * (h - 1 - c) + a
                        terminal_witness[c + a * h] = v
                        terminal_witness[c + (a + k) * h] = k * h + v
                _, terminal, count = check(h, k, offsets, edges, degree, gamma,
                                           terminal_witness)
                assert terminal >= 2 * k * (k + 1) * floor(h * h / 4) / h
                assert terminal >= 4 * k * k * h / 9
                assignments += 1
                fields += count
                for _ in range(8):
                    values = literal_extension(h, k, offsets, rng)
                    _, _, count = check(h, k, offsets, edges, degree, gamma, values)
                    assignments += 1
                    fields += count
    print(f"passed {assignments} actual physical fixed-image assignments, "
          f"{fields} literal rankcuts: partial-pair loss, gradients, "
          "shared energy, Poincare/coarea, and both exact witnesses")
    # Independently enumerate small literal history ideals without rank inputs.
    ideals = 0
    for h in range(2, 5):
        for k in range(2, 4):
            offsets = {1, h - 1}
            edges, _, _ = edges_and_gap(h, "cycle")
            for eta in product(range(3), repeat=k * h):
                if any(eta[r] == 2 and eta[r - s] == 0
                       for s in offsets for r in range(s, k * h)):
                    continue
                p = [sum(eta[c + a * h] == 1 for a in range(k)) for c in range(h)]
                height = [sum(eta[c + a * h] for a in range(k)) for c in range(h)]
                assert all(abs(height[c] - height[d]) <= p[c] + p[d] + 2
                           for c, d in edges)
                ideals += 1
    print(f"passed {ideals} separately enumerated small literal history ideals")


if __name__ == "__main__":
    main()
