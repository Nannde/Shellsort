"""Independent actual comparison audit for budget and guarded block extraction."""
import itertools
import json
import math
import random
from pathlib import Path
from verify_agent_atom_record_fragmentation_61 import atom, modelpass, emit
from verify_agent_ascending_prefix_router_61 import realization, semigroup


def sortpass(values, h):
    x = list(values)
    c = w = roots = 0
    for end in range(h, len(x)):
        j = end
        moved = False
        while j >= h:
            c += 1
            if x[j-h] <= x[j]:
                break
            x[j-h], x[j] = x[j], x[j-h]
            w += 1
            moved = True
            j -= h
        roots += int(moved and j < h)
    assert c == max(0, len(x)-h) + w - roots
    return x, c, w, roots


def run(x, word):
    c = w = roots = 0
    for h in word:
        x, a, b, r = sortpass(x, h)
        c += a
        w += b
        roots += r
    return x, c, w, roots


def budget(n, word):
    return sum(max(0, n-h) for h in word)


def reduceword(word, n):
    retained = []
    reachable = set()
    for h in word:
        if h >= n or h in reachable:
            continue
        retained.append(h)
        reachable = semigroup(retained, n)
        if h == 1:
            break
    return retained


def packed(local, guard, copies, padding):
    x = list(range(guard))
    for _ in range(copies):
        base = len(x)
        x.extend(base + v for v in local)
    x.extend(range(len(x), len(x) + padding))
    return x


def main():
    rng = random.Random(61195)
    reduction = locality = guarded = router = dyadic = 0
    for n in range(2, 8):
        words = [list(range(n-1, 0, -1)), list(range(1, n))]
        for _ in range(12):
            word = [rng.randrange(1, n) for _ in range(2*n)] + [1]
            words.append(word)
        perms = list(itertools.permutations(range(n))) if n <= 5 else [tuple(rng.sample(range(n), n)) for _ in range(40)]
        for word in words:
            red = reduceword(word, n)
            assert budget(n, red) <= budget(n, word)
            for p in perms:
                original = run(p, word)
                reduced = run(p, red)
                assert original[0] == reduced[0]
                assert original[2] == reduced[2]
                reduction += 1
    for m in range(2, 18):
        for _ in range(20):
            local = rng.sample(range(m), m)
            prefix = rng.randrange(0, m+1)
            padding = rng.randrange(0, m+1)
            word = [rng.randrange(1, 3*m) for _ in range(12)] + [1]
            x = packed(local, prefix, 1, padding)
            for h in word:
                x, _, w, _ = sortpass(x, h)
                local, _, localw, _ = sortpass(local, h)
                assert x == packed(local, prefix, 1, padding)
                assert w == localw
                locality += 1
            n = len(x)
            active = sum(h < m for h in word)
            assert active*(n-m+1) <= budget(n, word)
    for m in range(2, 18):
        for _ in range(20):
            local = rng.sample(range(m), m)
            copies = rng.randrange(1, 5)
            padding = rng.randrange(m)
            word = [rng.randrange(1, 3*m) for _ in range(12)] + [1]
            x = packed(local, m-1, copies, padding)
            y, c, w, roots = run(x, word)
            localout, _, localw, _ = run(local, word)
            assert y == packed(localout, m-1, copies, padding)
            assert w == copies*localw and roots == 0
            assert c == budget(len(x), word) + copies*localw
            guarded += 1
    for L in range(1, 21):
        H = 3*L
        s = H+L
        local = realization(H, L, [2*L])
        assert local is not None
        for copies in range(1, 5):
            x = packed(local, s-1, copies, 3)
            word = [2*L] + list(range(H, H+L))
            y, c, w, roots = run(x, word)
            expected = copies*L*(L+1)//2
            assert roots == 0 and w == expected
            assert c == budget(len(x), word) + expected
            assert expected <= budget(len(x), range(H, H+L))
            router += 1
    for k in range(1, 10):
        H = (1 << k)-1
        word = [1 << j for j in range(k-1, -1, -1)]
        x = packed(atom(H), H, 2, 1)
        y, c, w, roots = run(x, word)
        assert y == list(range(len(x)))
        assert roots == 0 and w == 2*k*(1 << (k-1))
        assert c == budget(len(x), word)+w
        dyadic += 1
    for n in range(2, 120):
        word = [1 << j for j in range((n-1).bit_length()-1, -1, -1)]
        word = [q for q in word if q < n]
        for _ in range(8):
            blocks = []
            remaining = n
            while remaining:
                h = rng.randrange(0, remaining//2+1)
                blocks.append(h)
                remaining -= 2*h if h else 1
            total = 0
            model = blocks
            for q in word:
                model, w = modelpass(model, q)
                total += w
                assert w <= 1.5*sum(blocks)
            _, _, actual, _ = run(emit(blocks), word)
            assert actual == total <= 1.5*sum(blocks)*len(word)
            dyadic += 1
    result = dict(reduced_same_input_words=reduction,
                  local_actual_passes=locality,
                  exact_guarded_comparison_inputs=guarded,
                  packed_router_inputs=router,
                  dyadic_source_class_inputs=dyadic,
                  all_checks_passed=True)
    Path('scratch-agent-budget-guarded-extraction-audit-61.json').write_text(json.dumps(result, indent=2), encoding='utf-8')
    print(json.dumps(result))


if __name__ == '__main__':
    main()
