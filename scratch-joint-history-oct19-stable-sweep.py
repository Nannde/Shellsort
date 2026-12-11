"""Independent actual numeric / common-priority stable-matching sweep check.

No registered artifacts or old verification modules are read or executed.
This checks exact identities, not a new asymptotic move bound.
"""
from itertools import permutations
from random import Random
import json


def gray(n):
    if n == 1:
        return [0]
    a = gray(n // 2)
    return [2 * x for x in a] + [2 * x + 1 for x in a[::-1]]


def gray_edges(m):
    return [(i, m + j) for d in gray(2 * m) for i in range(m)
            if 0 <= (j := i + d - m + 1) < m]


def numeric(src, word):
    a = list(src)
    spans = {}
    for t, (i, j) in enumerate(word):
        if a[i] > a[j]:
            spans[t] = (a[j] + 1, a[i])
            a[i], a[j] = a[j], a[i]
    return a, spans


def matching(src, word, m, k):
    left = {i for i in range(m) if src[i] >= k}
    right = {i for i in range(m, len(src)) if src[i] < k}
    used = set()
    selected = set()
    for t, (i, j) in enumerate(word):
        if i in left and j in right and i not in used and j not in used:
            selected.add(t)
            used.update((i, j))
    # The shared strict edge ranking gives the same preference at both ends.
    mate = {}
    for t in selected:
        i, j = word[t]
        mate[i] = mate[j] = t
    for t, (i, j) in enumerate(word):
        if i in left and j in right and t not in selected:
            assert not (mate.get(i, len(word)) > t
                        and mate.get(j, len(word)) > t)
    return selected


def verify(src, word, m):
    n = len(src)
    out, spans = numeric(src, word)
    ms = [matching(src, word, m, k) for k in range(n + 1)]
    recourse = 0
    longest = 0
    for k in range(n):
        changed = src.index(k)
        diff = ms[k] ^ ms[k + 1]
        recourse += len(diff)
        if diff:
            incident = {}
            for t in diff:
                for v in word[t]:
                    incident.setdefault(v, []).append(t)
            assert len(incident[changed]) == 1
            cur = changed
            seen = set()
            priorities = []
            while True:
                nxt = [t for t in incident[cur] if t not in seen]
                if not nxt:
                    break
                assert len(nxt) == 1
                t = nxt[0]
                seen.add(t)
                priorities.append(t)
                u, v = word[t]
                cur = v if cur == u else u
            assert seen == diff
            assert priorities == sorted(priorities)
            longest = max(longest, len(diff))
    assert recourse == 2 * len(spans)
    assert not ms[0] and not ms[-1]
    for t in range(len(word)):
        actual = [k for k in range(n + 1) if t in ms[k]]
        assert actual == (list(range(spans[t][0], spans[t][1] + 1))
                          if t in spans else [])
    for k, selected in enumerate(ms):
        used = {v for t in selected for v in word[t]}
        for i in range(m):
            assert (out[i] >= k) == (src[i] >= k and i not in used)
        for j in range(m, n):
            assert (out[j] < k) == (src[j] < k and j not in used)
    return len(spans), longest


if __name__ == '__main__':
    rng = Random(19102026)
    reports = []
    for m in (1, 2, 4):
        word = gray_edges(m)
        count = max_w = max_path = 0
        for src in permutations(range(2 * m)):
            w, path = verify(src, word, m)
            count += 1
            max_w = max(max_w, w)
            max_path = max(max_path, path)
        reports.append(dict(m=m, inputs=count, max_moves=max_w,
                            max_single_update_path=max_path))
    general = 0
    for m in (3, 5, 8, 16):
        for _ in range(250):
            src = rng.sample(range(2 * m), 2 * m)
            word = [(i, j) for i in range(m) for j in range(m, 2 * m)
                    if rng.random() < .7]
            rng.shuffle(word)
            verify(src, word, m)
            general += 1
    print(json.dumps(dict(scope='Exact common numeric stable sweep identities; '
                               'not an asymptotic bound',
                          gray_exhaustive=reports,
                          arbitrary_graph_priority_inputs=general), indent=2))
