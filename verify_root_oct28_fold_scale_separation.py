"""Independent signed-orbit, record-area and residue-carry checks."""
from itertools import combinations
from pathlib import Path
import json


def step(e, q):
    d = (e + (q - 1) // 2) // q
    return (-1 if d % 2 else 1) * (e - q * d), abs(d)


def action(e, word):
    fee = 0
    for q in word:
        e, c = step(e, q)
        fee += c
    assert e == 0
    return fee


def hit(word, budget):
    e = 1
    while action(e, word) <= budget:
        e += 1
    return e


def literal(a, word):
    a = list(a)
    fee = 0
    for q in word:
        for i in range(q, len(a)):
            key, j = a[i], i
            while j >= q and a[j-q] > key:
                a[j] = a[j-q]
                j -= q
                fee += 1
            a[j] = key
    assert a == sorted(a)
    return fee


def path_fee(a, scorer):
    # The scalar coordinate is the LOWER height of each rank-path edge.
    # The whole move count is half the sum of its terminal edge actions.
    pos = [0]*len(a)
    for i, rank in enumerate(a):
        pos[rank] = i
    height = 0
    result = 0
    for i in pos:
        nxt = height + (1 if i % 2 == 0 else -1)
        result += scorer(min(height, nxt))
        height = nxt
    assert result % 2 == 0
    return result // 2


def main():
    counts = dict(signed_actions=0, first_hits=0, record_areas=0,
                  symmetric_areas=0, carry_steps=0, literal_histories=0)
    for mask in range(32):
        u = [q for q in range(11, 1, -2) if mask >> ((q-3)//2) & 1]+[1]
        for k in range(1, 4):
            L = 3**k
            r = (L-1)//2
            v = [3**j for j in range(k-1, -1, -1)]
            w = [L*q for q in u]+v
            S = k*3**(k-1)
            for e in range(-12*L, 12*L+1):
                x = (e+r)//L
                t = e-L*x
                assert action(e, w) == action(x, u)+action(t, v)
                counts['signed_actions'] += 1
            for K in range(k, k+6):
                assert hit(w, K) == L*hit(u, K-k)-r
                counts['first_hits'] += 1
            for h in range(1, 6):
                b = hit(u, h-1)
                D = h*b-sum(action(e, u) for e in range(1, b+1))
                i = L*b-r
                area = sum(action(e, w) for e in range(1, i+1))
                assert hit(w, k+h-1) == i
                predicted = L*D+(b+1)*S+h*r-k*(r+1)
                assert (k+h)*i-area == predicted
                counts['record_areas'] += 1
            for R in range(5):
                area = sum(action(e, w) for e in range(1, L*R+r+1))
                assert area == L*sum(action(x, u) for x in range(1, R+1))+(2*R+1)*S
                counts['symmetric_areas'] += 1

    for L in [3, 5, 9, 27]:
        r = L//2
        for q in range(1, 80, 2):
            g, a = divmod(q, L)
            for e in range(-150, 151):
                x = (e+r)//L
                t = e-L*x
                d = (L*x+t+(q-1)//2)//q
                c = (t-a*d+r)//L
                residue = t-a*d-L*c
                sign = -1 if d % 2 else 1
                xn, tn = sign*(x-g*d+c), sign*residue
                actual, fee = step(e, q)
                assert actual == L*xn+tn and -r <= tn <= r and fee == abs(d)
                counts['carry_steps'] += 1

    # Real complete-insertion histories, not just scalar trajectories.
    for n in [8, 10, 12]:
        for even in combinations(range(n), n//2):
            a = [0]*n
            a[::2] = even
            evens = set(even)
            a[1::2] = [x for x in range(n) if x not in evens]
            for u in [[1], [3, 1], [5, 1]]:
                w = [3*q for q in u]+[1]
                def scorer(e):
                    x = (e+1)//3
                    return action(x, u)+abs(e-3*x)
                assert literal(a, w) == path_fee(a, scorer)
                counts['literal_histories'] += 1

    counter = dict(L=3, word=[11, 3, 1], e=6,
                   actual=action(6, [11, 3, 1]),
                   falsely_decoupled=action(2, [3, 1]))
    assert counter['actual'] == 4 and counter['falsely_decoupled'] == 2
    assert action(3, [11, 3, 1]) == 1
    result = dict(status='PASS', counts=counts, unaligned_counterexample=counter,
                  scope='exact aligned scale law and general carry identity; no universal capacity')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result))


if __name__ == '__main__':
    main()
