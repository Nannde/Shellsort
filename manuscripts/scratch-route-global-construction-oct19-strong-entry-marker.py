"""Fresh diagnostic of literal strong-entry LONG-GAP TG marker trajectories."""
from random import Random


def gray(n):
    if n == 1:
        return [0]
    z = gray(n // 2)
    return [2*a for a in z] + [2*a+1 for a in z[::-1]]


def partial_word(q, target):
    cap = q * q
    apery = [r * (q + 1) for r in range(q)]
    out = []
    for g in gray(cap):
        if g < target:
            continue
        if g >= apery[g % q]:
            continue
        assert 2*g >= apery[2*g % q]
        chain = [g]
        while 3*chain[-1] < apery[3*chain[-1] % q]:
            chain.append(3*chain[-1])
        for a in chain[::-1]:
            assert 2*a >= apery[2*a % q] and 3*a >= apery[3*a % q]
            out.append(a)
            # Exact positive closure with the newly acquired generator.
            for k in range(q):
                apery = [min(apery[r], a + apery[(r-a) % q]) for r in range(q)]
        if max(apery) - q + 1 <= target:
            return out, max(apery) - q + 1
    return out, max(apery) - q + 1


def source(n, q, rng):
    indegree = [int(i >= q) + int(i >= q + 1) for i in range(n)]
    ready = [i for i in range(n) if not indegree[i]]
    x = [0] * n
    for value in range(n):
        at = rng.randrange(len(ready))
        i = ready[at]
        ready[at] = ready[-1]
        ready.pop()
        x[i] = value
        for j in (i+q, i+q+1):
            if j < n:
                indegree[j] -= 1
                if not indegree[j]:
                    ready.append(j)
    return x


def run(x, word, q):
    x = x[:]
    smaller = [0] * len(x)
    steps = [0] * len(x)
    w = 0
    for g in word:
        assert all(x[i] < x[i+2*g] for i in range(len(x)-2*g))
        assert all(x[i] < x[i+3*g] for i in range(len(x)-3*g))
        for i in range(g, len(x)):
            if x[i-g] > x[i]:
                a, b = x[i-g], x[i]
                smaller[b] += 1
                steps[a] += 1
                steps[b] += 1
                x[i-g], x[i] = b, a
                w += 1
        assert all(x[i] < x[i+q] for i in range(len(x)-q))
        assert all(x[i] < x[i+q+1] for i in range(len(x)-q-1))
    return w, max(smaller), max(steps)


if __name__ == '__main__':
    rng = Random(19101983)
    for q in (8, 16, 32, 64):
        target = 1 << int(1.35 * (q.bit_length()-1))
        word, actual = partial_word(q, target)
        n = 3 * q * q
        samples = [run(source(n, q, rng), word, q) for _ in range(8)]
        print(dict(q=q, n=n, target=target, final_conductor=actual,
                   passes=len(word), min_gap=min(word),
                   max_seen_w_over_n=max(a for a, b, c in samples)/n,
                   max_seen_smaller_fee=max(b for a, b, c in samples),
                   max_seen_token_steps=max(c for a, b, c in samples)), flush=True)
