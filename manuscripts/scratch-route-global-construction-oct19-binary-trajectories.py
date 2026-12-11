"""Fresh diagnostic: literal binary token motion in compiled ordinary tail bands."""
from random import Random
from itertools import product


def gray(n):
    if n == 1:
        return [0]
    z = gray(n // 2)
    return [2 * a for a in z] + [2 * a + 1 for a in z[::-1]]


def word(c, h):
    out = []
    for g in gray(c):
        if not h <= g < c:
            continue
        v = g & -g
        if g == 3 * v and 3 * g < c:
            chain = []
            a = g
            while a < c:
                chain.append(a)
                a *= 3
            out.extend(reversed(chain))
        else:
            out.append(g)
    return out


def run(bits, c, h):
    x = [(b, i) for i, b in enumerate(bits)]
    paths = [[] for _ in bits]
    w = 0
    for g in word(c, h):
        # Actual complete insertion pass, preserving binary token identity.
        for i in range(g, len(x)):
            j = i
            while j >= g and x[j-g][0] > x[j][0]:
                for a in (x[j-g][1], x[j][1]):
                    paths[a].append(g)
                x[j-g], x[j] = x[j], x[j-g]
                j -= g
                w += 1
    return w, max(map(len, paths), default=0), max(paths, key=len, default=[])


if __name__ == '__main__':
    rng = Random(19101949)
    for c in (8, 16, 32, 64, 128, 256):
        for b in (2, 4, 8, 16):
            if b > c:
                continue
            h = c // b
            n = c  # All binary sources are literal tail-c sources.
            sources = product((0, 1), repeat=n) if n <= 16 else (
                [rng.randrange(2) for _ in range(n)] for _ in range(300))
            best = (0, 0, [])
            for src in sources:
                result = run(src, c, h)
                if result[1] > best[1]:
                    best = result
            print(dict(c=c, h=h, b=b, maximum_seen_token_steps=best[1],
                       its_whole_moves=best[0], its_token_gaps=best[2]), flush=True)
