from itertools import permutations, product
import random


def pass_run(a, q):
    a = list(a); moves = comps = 0
    if q <= 0:
        return a, moves, comps
    for i in range(q, len(a)):
        j = i
        key = a[i]
        while j >= q:
            comps += 1
            if a[j-q] <= key:
                break
            a[j] = a[j-q]
            moves += 1
            j -= q
        a[j] = key
    return a, moves, comps


def run(a, word):
    a = list(a); W = C = 0; states = [tuple(a)]
    for q in word:
        a, w, c = pass_run(a, q)
        W += w; C += c; states.append(tuple(a))
    return tuple(a), W, C, states


def stitched(blocks, word):
    out = []; W = C = 0; states = [tuple(sum((list(b) for b in blocks), []))]
    for q in word:
        next_blocks = []
        for b in blocks:
            if q < len(b):
                nb, w, c = pass_run(b, q)
            else:
                nb, w, c = list(b), 0, 0
            next_blocks.append(nb); W += w; C += c
        blocks = next_blocks
        states.append(tuple(sum((list(b) for b in blocks), [])))
    return tuple(sum((list(b) for b in blocks), [])), W, C, states


def K(lengths, q):
    n = sum(lengths)
    return max(n-q, 0) - sum(max(l-q, 0) for l in lengths)


def cross_records(blocks, q):
    """Extra failed tests after a local chain reaches its block boundary."""
    offs = []; off = 0
    for b in blocks:
        offs.append(off); off += len(b)
    total = 0
    for b, block in enumerate(blocks):
        for i, value in enumerate(block):
            # After all local predecessors, the next physical predecessor is
            # at A_b + (i mod q) - q.  It exists iff that index is >= 0.
            if offs[b] + (i % q) - q < 0:
                continue
            # The local insertion reaches the boundary exactly when the
            # current key is a prefix minimum on its local q-chain.
            if all(value < block[j] for j in range(i % q, i, q)):
                total += 1
    return total


def check_case(lengths, local_perms, word):
    offs = []; off = 0
    for z in local_perms:
        offs.append(off); off += len(z)
    x = tuple(offs[b] + v for b, z in enumerate(local_perms) for v in z)
    y, W, C, gs = run(x, word)
    # Replaying the same physical blocks must retain the global rank offsets;
    # comparisons are translation invariant, but prefix-state equality is not.
    bl = [[offs[b] + v for v in z] for b, z in enumerate(local_perms)]
    by, bW, bC, ls = stitched(bl, word)
    assert y == by and W == bW
    expected_C = 0
    cur = [[offs[b] + v for v in z] for b, z in enumerate(local_perms)]
    for q in word:
        old = [list(b) for b in cur]
        cur = []
        local_c = 0
        for block in old:
            nb, _, c = pass_run(block, q)
            cur.append(nb); local_c += c
        expected_C += local_c + cross_records(old, q)
    assert C == expected_C
    assert all(gs[t] == ls[t] for t in range(len(gs)))
    assert all(y[sum(lengths[:b]):sum(lengths[:b+1])] == tuple(range(sum(lengths[:b]), sum(lengths[:b+1])))
               for b in range(len(lengths))) == all(
                   run(tuple(z), [q for q in word if q < len(z)])[0] == tuple(range(len(z)))
                   for z in local_perms)


def main():
    ncases = 0
    rng = random.Random(486)
    for lengths in [(1,2), (2,3), (1,3,2), (2,1,4), (3,2,1), (1,1,3,2), (4,1,2)]:
        perms = [list(permutations(range(l))) for l in lengths]
        words = [(), (1,), (2,1), (3,1,2,1), (7,2,2,1), (4,3,1,5,1)]
        for _ in range(80):
            words.append(tuple(rng.randint(1, sum(lengths)+3) for _ in range(rng.randint(0,8))))
        for word in words:
            for local in product(*perms):
                check_case(lengths, local, word)
                ncases += 1
    # Exhaustive small unequal layouts and all words over a small alphabet.
    for lengths in [(1,2), (2,2), (1,2,1), (2,1,2)]:
        perms = [list(permutations(range(l))) for l in lengths]
        for word in product(range(1,5), repeat=4):
            for local in product(*perms):
                check_case(lengths, local, word)
                ncases += 1
    print({'cases': ncases, 'status': 'ok'})


if __name__ == '__main__':
    main()
