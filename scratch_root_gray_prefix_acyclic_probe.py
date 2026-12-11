"""Fresh finite exploration of the necessary all-prefix orientation condition.

Prints finite counts only. No assertion that the relaxation is sufficient or
that its extremal values give an all-size bound. Never edits old artifacts.
"""
from itertools import permutations


def gray(n):
    if n == 1:
        return [0]
    q = gray(n // 2)
    return [2*x for x in q] + [2*x+1 for x in q[::-1]]


def gates(m):
    return [(i, m+j) for d in gray(2*m) for i in range(m)
            if 0 <= (j := i+d-m+1) < m]


def acyclic(n, edges):
    reach = [0]*n
    for i,j in edges:
        reach[i] |= 1 << j
    for k in range(n):
        for i in range(n):
            if reach[i] >> k & 1:
                reach[i] |= reach[k]
    return not any(reach[i] >> i & 1 for i in range(n))


def relaxation(m, mask, word):
    for t in range(len(word)+1):
        oriented = list(word[:t])
        oriented += [(j,i) for k,(i,j) in enumerate(word[t:], t)
                     if mask >> k & 1]
        if not acyclic(2*m, oriented):
            return False
    return True


def actual(m, word):
    out = set()
    for p in permutations(range(2*m)):
        x = list(p)
        mask = 0
        for k,(i,j) in enumerate(word):
            if x[i] > x[j]:
                mask |= 1 << k
                x[i],x[j] = x[j],x[i]
        out.add(mask)
    return out


def triple_pattern(xs, ys, word):
    """The unrestricted three-child relaxation, not a realized input."""
    if len(xs) == 1:
        return set(word)
    # Every recursive node is a translated dyadic residue class. Its
    # two children split the next physical low bit.
    bit = (xs[1]-xs[0]).bit_length()-1
    x = [[i for i in xs if (i >> bit) & 1 == a] for a in (0,1)]
    y = [[j for j in ys if (j >> bit) & 1 == a] for a in (0,1)]
    # Earliest cross gate identifies which XOR child is completed first.
    u,v = word[0]
    xor = ((u >> bit) ^ (v >> bit)) & 1
    blocks = [(0,xor),(1,1^xor),(0,1^xor)]
    ans = set()
    for a,b in blocks:
        w = [(i,j) for i,j in word if i in x[a] and j in y[b]]
        ans |= triple_pattern(x[a],y[b],w)
    return ans


if __name__ == '__main__':
    for m in (1,2,4):
        word = gates(m)
        realized = actual(m, word)
        relaxed = {s for s in range(1 << len(word))
                   if relaxation(m, s, word)}
        assert realized <= relaxed
        print(dict(m=m, actual_patterns=len(realized),
                   relaxed_patterns=len(relaxed),
                   actual_max=max(s.bit_count() for s in realized),
                   relaxed_max=max(s.bit_count() for s in relaxed),
                   first_spurious=next(iter(relaxed-realized), None)),
              flush=True)
    for m in (8,16,32):
        word = gates(m)
        chosen = triple_pattern(list(range(m)),list(range(m,2*m)),word)
        mask = sum(1 << k for k,e in enumerate(word) if e in chosen)
        print(dict(m=m, triple_edges=len(chosen),
                   triple_passes_prefix_acyclic=relaxation(m,mask,word)),
              flush=True)
