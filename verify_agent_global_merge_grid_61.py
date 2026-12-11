"""Exact global-list-grid diagnostic; no numerical optimizer."""
from functools import lru_cache
from itertools import permutations


def history(ranks, gaps):
    n = len(ranks)
    pi = list(range(n))
    rows = [0] * n
    for h in gaps:
        for end in range(h, n):
            j = end
            while j >= h:
                a, b = pi[j - h], pi[j]
                swap = ranks[a] > ranks[b]
                small, large = (b, a) if swap else (a, b)
                rows[small] |= 1 << large
                if not swap:
                    break
                pi[j - h], pi[j] = b, a
                j -= h
    for k in range(n):
        for a in range(n):
            if rows[a] >> k & 1:
                rows[a] |= rows[k]
    pred = [0] * n
    for a in range(n):
        for b in range(n):
            if rows[a] >> b & 1:
                pred[b] |= 1 << a
    return tuple(pi), tuple(pred)


def grid(pi, pred, h):
    n = len(pi)
    chains = [pi[c::h] for c in range(h)]
    lists = [tuple(chain[p::2]) for chain in chains for p in (0, 1)]
    caps = tuple(map(len, lists))
    prefixes = []
    for seq in lists:
        masks = [0]
        for v in seq:
            masks.append(masks[-1] | 1 << v)
        prefixes.append(masks)
        for a, b in zip(seq, seq[1:]):
            assert pred[b] >> a & 1, ('missing list order', a, b)
    visits = edges = 0

    @lru_cache(None)
    def value(state):
        nonlocal visits, edges
        visits += 1
        t = sum(state)
        mask = 0
        for r, k in enumerate(state):
            mask |= prefixes[r][k]
        assert all(not (mask >> v & 1) or pred[v] & mask == pred[v] for v in range(n))
        if t == n:
            return 0
        best = -1
        for r, k in enumerate(state):
            if k == caps[r]:
                continue
            v = lists[r][k]
            if pred[v] & mask != pred[v]:
                continue
            edges += 1
            c, parity = divmod(r, 2)
            i, j = state[2*c:2*c+2]
            a, b = caps[2*c:2*c+2]
            reward = max(0, min(b, i)-j) if not parity else max(0, min(a, j+1)-i)
            nxt = list(state)
            nxt[r] += 1
            height = [nxt[2*c] + nxt[2*c+1] for c in range(h)]
            ref = [sum(pos < t+1 for pos in range(c, n, h)) for c in range(h)]
            ham = sum(abs(k-l) for k, l in zip(height, ref))
            best = max(best, reward + 2*ham + value(tuple(nxt)))
        assert best >= 0
        return best

    result = value((0,) * (2*h))
    product_bound = 1
    for cap in caps:
        product_bound *= cap + 1
    return result, visits, edges, product_bound


def enumerate_extensions(pi, pred, h):
    n = len(pi)
    ranks = [0] * n
    best = count = 0

    def visit(mask, t):
        nonlocal best, count
        if t == n:
            count += 1
            out = [ranks[v] for v in pi]
            reward = 0
            for c in range(h):
                seq = out[c::h]
                reward += sum(a > b for i, a in enumerate(seq) for b in seq[i+1:])
                out[c::h] = sorted(seq)
            objective = reward + 2*sum(abs(v-i) for i, v in enumerate(out))
            best = max(best, objective)
            return
        for v in range(n):
            if not mask >> v & 1 and pred[v] & mask == pred[v]:
                ranks[v] = t
                visit(mask | 1 << v, t+1)
    visit(0, 0)
    return best, count


def main():
    examples = [(4, (3,), 2), (5, (4,), 2), (10, (8, 7, 6), 3)]
    for n, prefix, h in examples:
        pi, pred = history(tuple(range(n)), prefix)
        result, vertices, edges, bound = grid(pi, pred, h)
        exact, assignments = enumerate_extensions(pi, pred, h)
        assert result == exact
        print(dict(D=n, prefix=prefix, h=h, value=result, legal_vertices=vertices,
                   edges=edges, product_bound=bound, assignments=assignments))
    # Actual nonidentity histories, including temporal routing differences.
    checked = 0
    for n, prefix, h in [(4, (3,), 2), (5, (4,), 2), (5, (4, 3), 2)]:
        seen = set()
        for ranks in permutations(range(n)):
            pi, pred = history(ranks, prefix)
            if (pi, pred) in seen:
                continue
            seen.add((pi, pred))
            assert grid(pi, pred, h)[0] == enumerate_extensions(pi, pred, h)[0]
            checked += 1
    print('All distinct actual D4/D5 routed histories:', checked, 'passed')


if __name__ == '__main__':
    main()
