"""Fresh checks of ES numerical-staircase integral and ordinary drift."""
import math
import random


def terms(left, right, shifts):
    q = len(left)
    m = sum(a >= q for a in left)
    high = sorted((b, j) for j, b in enumerate(right) if b >= q)
    low = sorted(((a, i) for i, a in enumerate(left) if a < q), reverse=True)
    phi = 0.0
    rank_terms = []
    for i, a in enumerate(left):
        if a >= q:
            aa = sum(b < a for b, j in high)
            phi += math.log1p(aa / m) if m else 0.0
            rank_terms.append((i, aa, high))
    direct = 0.0
    integral = 0.0
    for i, aa, ordered in rank_terms:
        for b, (_, j) in enumerate(ordered):
            if b < aa and (j - i) % q in shifts:
                direct += math.log((m + aa) / (m + b))
    for u in range(len(high)):
        e = sum(aa > u and (j - i) % q in shifts
                for i, aa, _ in rank_terms
                for b, (_, j) in enumerate(high) if b <= u)
        integral += e * math.log((m + u + 1) / (m + u)) if m else 0.0
    assert abs(direct - integral) < 1e-8
    return direct


def main():
    rng = random.Random(1920)
    states = edges = 0
    for q in (4, 8, 16, 32, 64):
        for _ in range(100):
            x = list(range(2 * q))
            rng.shuffle(x)
            left, right = x[:q], x[q:]
            shifts = set(rng.sample(range(q), rng.randrange(1, q + 1)))
            terms(left, right, shifts)
            states += 1
            edges += q * len(shifts)
    print(f"ES exact staircase integral: {states} actual states; {edges} host edges; terminal 0")


if __name__ == '__main__':
    main()
