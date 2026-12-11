"""Frozen class-entry NC candidates with input-independent priorities.

The compiler retains genuine semigroup parents. Numerical diagnostics do
not prove an all-input fee. No frozen verifier/module imports.
"""
from random import Random


def gray(n):
    if n == 1:
        return [0]
    a = gray(n//2)
    return [2*x for x in a]+[2*x+1 for x in a[::-1]]


def compile_word(d, b=1, priority='ascending'):
    R = b*d+1
    w = [r*R for r in range(d)]
    word = []
    groups = []

    def batches(q, scale=1):
        if q == 1:
            return
        yield from batches(q//2, scale*2)
        z = pow(3, -1, q)
        yield scale, q, [scale*z]
        if q >= 8:
            for c in (7, 5, 1, 3):
                rs = [r for r in gray(q) if r % 8 == c and r != z]
                if rs:
                    yield scale, q, [scale*r for r in rs]
        elif q == 4:
            yield scale, q, [scale]

    for scale, q, residues in batches(d):
        pending = []
        for r in residues:
            lower = max((w[2*r % d]+1)//2, (w[3*r % d]+2)//3, r)
            g = r+d*max(0, (lower-r+d-1)//d)
            assert 2*g >= w[2*g % d] and 3*g >= w[3*g % d]
            if g < w[r]:
                pending.append(g)
        if priority == 'ascending':
            pending.sort()
        elif priority == 'descending':
            pending.sort(reverse=True)
        elif priority != 'gray':
            raise ValueError(priority)
        active = []
        for g in pending:
            if g >= w[g % d]:
                continue
            assert 2*g >= w[2*g % d] and 3*g >= w[3*g % d]
            assert scale*R <= 3*g <= scale*R+15*d
            word.append(g)
            active.append(g)
            old = w
            w = [min(old[r], g+old[(r-g) % d]) for r in range(d)]
        groups.append((scale, q, tuple(active)))
    assert max(w)-d+1 <= (2*R+27*d+3)//3
    return word, w, groups


def gap_sort(a, g):
    a = list(a)
    w = 0
    for i in range(g, len(a)):
        j = i
        while j >= g and a[j-g] > a[j]:
            a[j-g], a[j] = a[j], a[j-g]
            j -= g
            w += 1
    return a, w


def ordinary(a, d, R, word):
    a, _ = gap_sort(a, d)
    a, _ = gap_sort(a, R)
    total = 0
    phases = {}
    for g in word:
        before = a
        assert all(before[i] < before[i+2*g] for i in range(len(a)-2*g))
        assert all(before[i] < before[i+3*g] for i in range(len(a)-3*g))
        a, w = gap_sort(a, g)
        assert w <= len(a)//2
        total += w
        scale = g & -g
        phases[scale] = phases.get(scale, 0)+w
    return total, phases


def check():
    rng = Random(19102547)
    rows = []
    passes = 0
    histories = 0
    for d in (8, 16, 32, 64):
        for b in (1, 4, 16):
            R = b*d+1
            n = min(4096, 5*R+2*d)
            sources = [list(range(n))[::-1]]
            a = list(range(n))
            rng.shuffle(a)
            sources.append(a)
            fees = {}
            for priority in ('ascending', 'descending', 'gray'):
                word, w, groups = compile_word(d, b, priority)
                passes += len(word)
                costs = [ordinary(a, d, R, word)[0] for a in sources]
                histories += len(costs)
                fees[priority] = [round(v/n, 5) for v in costs]
            rows.append((d, b, fees))
    for row in rows:
        print(row)
    print(dict(compiled_passes=passes, real_histories=histories,
               scope='two literal inputs per parameter, no worst-case inference'))


if __name__ == '__main__':
    check()
