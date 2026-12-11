"""Fresh structural calibration for SCC1--2; no frozen imports or writes."""
from itertools import permutations
from math import log2
from random import Random


def check(entry, word, threshold, truncation):
    n = len(entry)
    state = list(entry)
    roots = list(range(n))
    members = {i: frozenset([i]) for i in range(n)}
    origin = {key: i for i, key in enumerate(entry)}
    nodes = set(members.values())
    records = []

    def find(x):
        while roots[x] != x:
            roots[x] = roots[roots[x]]
            x = roots[x]
        return x

    def site_invariant():
        occupied = {}
        for p, key in enumerate(state):
            occupied.setdefault(find(key), set()).add(p)
        for root, sites in occupied.items():
            assert sites == {origin[k] for k in members[root]}

    unions = 0
    for gap in word:
        for start in range(gap, n):
            insertion = []
            pos = start
            while pos >= gap and state[pos-gap] > state[pos]:
                left, right = pos-gap, pos
                a, b = state[left], state[right]
                ra, rb = find(a), find(b)
                small = ra == rb and len(members[ra]) <= threshold
                old_component = members[ra] if small else None
                site_invariant()
                insertion.append((left, right, old_component, a, b))
                state[left], state[right] = state[right], state[left]
                if ra != rb:
                    unions += 1
                    joined = members.pop(ra) | members.pop(rb)
                    roots[rb] = ra
                    members[ra] = joined
                    nodes.add(joined)
                site_invariant()
                pos -= gap
            retained = len(insertion) < truncation
            for left, right, component, a, b in insertion:
                records.append((left, right, component, retained, a, b))
    assert state == sorted(entry)
    assert unions <= n-1
    small_nodes = [c for c in nodes if len(c) <= threshold]
    maximal = [c for c in small_nodes if not any(c < d for d in small_nodes)]
    assert sum(map(len, maximal)) == n
    assert len(set().union(*maximal)) == n
    pools = [{origin[k] for k in c} for c in maximal]
    multiplicity = {}
    counted = 0
    for left, right, component, retained, a, b in records:
        if retained:
            edge = (left, right)
            multiplicity[edge] = multiplicity.get(edge, 0)+1
        if component is not None:
            containers = [i for i, c in enumerate(maximal) if component <= c]
            assert len(containers) == 1
            pool = pools[containers[0]]
            assert left in pool and right in pool
            counted += retained
    assert max(multiplicity.values(), default=0) < truncation
    edge_count = sum(
        sum(1 for u in pool for v in pool if u < v and v-u in word)
        for pool in pools
    )
    assert counted <= truncation*edge_count
    # For the all-dyadic calibration, independently check RC1's anchor bound.
    if all(g & (g-1) == 0 for g in word):
        assert edge_count <= sum(len(p)*log2(len(p)) for p in pools) + 1e-9
    # New SCC5: reverse accounting, with FORWARD insertion truncation kept.
    roots = list(range(n))
    members = {i: frozenset([i]) for i in range(n)}
    nodes = set(members.values())
    origin = {key: key for key in range(n)}
    reverse_counted = []
    reverse_unions = 0
    for left, right, _, retained, a, b in reversed(records):
        assert state[left] == b and state[right] == a
        ra, rb = find(a), find(b)
        if ra == rb and len(members[ra]) <= threshold:
            reverse_counted.append((left, right, members[ra], retained))
        state[left], state[right] = state[right], state[left]
        if ra != rb:
            reverse_unions += 1
            joined = members.pop(ra) | members.pop(rb)
            roots[rb] = ra
            members[ra] = joined
            nodes.add(joined)
        site_invariant()
    assert state == list(entry)
    assert reverse_unions <= n-1
    small_nodes = [c for c in nodes if len(c) <= threshold]
    maximal = [c for c in small_nodes if not any(c < d for d in small_nodes)]
    assert sum(map(len, maximal)) == n
    for left, right, component, _ in reverse_counted:
        containers = [c for c in maximal if component <= c]
        assert len(containers) == 1
        assert left in containers[0] and right in containers[0]
    reverse_edges = sum(sum(1 for u in c for v in c if u < v and v-u in word)
                        for c in maximal)
    reverse_paid = sum(retained for _, _, _, retained in reverse_counted)
    assert reverse_paid <= truncation*reverse_edges
    return len(records), counted, unions, reverse_paid


def main():
    rng = Random(5441901)
    histories = events = counted = unions = reverse_counted = 0
    for n in range(2, 8):
        descending = list(range(n-1, 1, -1))+[1]
        ascending = list(range(2, n))+[1]
        mixed = list(range(2, n))
        rng.shuffle(mixed)
        mixed += [1]
        dyadic = [1 << j for j in range(n.bit_length()-1, -1, -1) if 1 << j < n]
        words = {tuple(w) for w in [descending, ascending, mixed, dyadic]}
        for entry in permutations(range(n)):
            for word in words:
                threshold = 1+(sum((i+1)*v for i, v in enumerate(entry)) % n)
                truncation = 2+(sum(entry[::2]) % 4)
                e, c, u, r = check(entry, word, threshold, truncation)
                histories += 1
                events += e
                counted += c
                unions += u
                reverse_counted += r
    for _ in range(400):
        n = rng.randrange(8, 65)
        entry = list(range(n))
        rng.shuffle(entry)
        word = list(range(2, n))
        rng.shuffle(word)
        word.append(1)
        e, c, u, r = check(entry, word, rng.randrange(2, n+1), rng.randrange(2, 12))
        histories += 1
        events += e
        counted += c
        unions += u
        reverse_counted += r
    print(dict(histories=histories, successes=events,
               retained_small_current_internal=counted, union_events=unions,
               retained_small_strict_future_internal=reverse_counted,
               status="PASS; structural only, not an asymptotic DE test"))


if __name__ == "__main__":
    main()
