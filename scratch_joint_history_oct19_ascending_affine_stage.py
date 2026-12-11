"""Fresh literal finite-array check of AS1--AS3, no registered imports."""
from itertools import combinations
from random import Random


def check(q, offsets):
    x = [2*(q-1-i) for i in range(q)]
    x += [2*(q-1-i)+1 for i in range(q)]
    assert sorted(x) == list(range(2*q))
    assert all(x[i] < x[i+q] for i in range(q))
    cap = max(offsets, default=0)
    shift = 0
    prev = 0
    twice_residual = 1
    gates = 0
    active = 0
    for a in offsets:
        delta = 2*a+2*shift-1
        predicted = delta > 0
        old_twice_residual = twice_residual
        twice_residual = abs(twice_residual-2*(a-prev))
        assert predicted == (2*(a-prev) > old_twice_residual)
        expected = set(range(cap, q-2*cap)) if predicted else set()
        actual = set()
        g = q+a
        for i in range(g, 2*q):
            j = i
            while j >= g and x[j-g] > x[j]:
                assert j == i  # here the actual insertion pass is matching
                x[j-g], x[j] = x[j], x[j-g]
                actual.add(j-g)
                gates += 1
                j -= g
        assert actual.intersection(range(cap, q-2*cap)) == expected
        if predicted:
            shift = 1-shift-2*a
            active += 1
        assert 1-2*shift-2*a == twice_residual
        for i in range(cap, q-cap):
            assert x[i] == 2*(q-1)-2*i+shift
            assert x[q+i] == 2*(q-1)-2*i+1-shift
        prev = a
    assert gates >= active*(q-3*cap)
    return len(offsets), gates


def main():
    rng = Random(191019)
    histories = phases = gates = 0
    for q in (16, 32, 64):
        domain = list(range(1, q//8+1))
        if len(domain) <= 8:
            for size in range(len(domain)+1):
                for chosen in combinations(domain, size):
                    p, w = check(q, chosen)
                    histories += 1
                    phases += p
                    gates += w
    for q in (128, 256, 512, 1024, 2048):
        for _ in range(120):
            domain = list(range(1, q//8+1))
            chosen = sorted(rng.sample(domain, rng.randrange(len(domain)+1)))
            p, w = check(q, chosen)
            histories += 1
            phases += p
            gates += w
    print(dict(histories=histories, phases=phases, actual_successes=gates,
               status="AS1--AS3 finite-array interior and exact reflection PASS"))


if __name__ == "__main__":
    main()
