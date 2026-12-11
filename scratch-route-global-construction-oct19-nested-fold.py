"""Exact ordinary whole-word cost from the ONE original preimage array.

This is a fresh standalone diagnostic, not a registration or old verifier.
No periodic completion or independently chosen phase inputs are used.
"""
from random import Random


def insertion(x, gap):
    out = x[:]
    fee = 0
    for i in range(gap, len(out)):
        j = i
        while j >= gap and out[j-gap] > out[j]:
            out[j-gap], out[j] = out[j], out[j-gap]
            fee += 1
            j -= gap
    return out, fee


def direct_sort(x, gap):
    out = x[:]
    for r in range(min(gap, len(x))):
        out[r::gap] = sorted(x[r::gap])
    return out


def original_prefix_fee(original, gap):
    """Merge each pair of 2g chains using only original chain membership."""
    total = 0
    for r in range(min(gap, len(original))):
        keys = sorted((original[i], (i-r)//gap % 2)
                      for i in range(r, len(original), gap))
        even = 0
        for k, (_, bit) in enumerate(keys[:-1], 1):
            even += bit == 0
            total += abs(even-(k+1)//2)
    return total


def original_stream_fee(original, gap):
    """The equivalent pair-of-streams binary earthmover form."""
    total = 0
    for r in range(min(gap, len(original))):
        keys = sorted((original[i], (i-r)//gap % 2)
                      for i in range(r, len(original), gap))
        target_even_positions = list(range(0, len(keys), 2))
        actual_even_positions = [j for j, (_, bit) in enumerate(keys) if not bit]
        assert len(target_even_positions) == len(actual_even_positions)
        total += sum(abs(i-j) for i, j in
                     zip(actual_even_positions, target_even_positions))
    return total


def ideal_source(n, p, R, rng):
    """One genuine full ordinary linear extension of the p,R position order."""
    succ = [[] for _ in range(n)]
    indegree = [0]*n
    for i in range(n):
        for gap in (p, R):
            if i+gap < n:
                succ[i].append(i+gap)
                indegree[i+gap] += 1
    ready = [i for i in range(n) if not indegree[i]]
    out = [None]*n
    for value in range(n):
        j = rng.randrange(len(ready))
        i = ready[j]
        ready[j] = ready[-1]
        ready.pop()
        out[i] = value
        for k in succ[i]:
            indegree[k] -= 1
            if not indegree[k]:
                ready.append(k)
    return out


def held(x, gap):
    return all(x[i] < x[i+gap] for i in range(len(x)-gap))


def run():
    rng = Random(261019638)
    histories = passes = swaps = 0
    for n in range(1, 145):
        sources = [list(range(n)), list(range(n-1, -1, -1))]
        for _ in range(5):
            x = list(range(n))
            rng.shuffle(x)
            sources.append(x)
        for p in (3, 5, 7, 11):
            R = p*rng.randrange(1, 12)+1
            sources.append(ideal_source(n, p, R, rng))
            assert held(sources[-1], p) and held(sources[-1], R)
        for original in sources:
            current = original[:]
            h = 1
            while h < n:
                h *= 2
            total = predicted = 0
            while h:
                # All preceding gaps were multiples of 2h. No new entry.
                assert current == direct_sort(original, 2*h)
                current, fee = insertion(current, h)
                exact = original_prefix_fee(original, h)
                assert exact == original_stream_fee(original, h) == fee
                assert current == direct_sort(original, h)
                total += fee
                predicted += exact
                passes += 1
                swaps += fee
                h //= 2
            assert current == sorted(original) and total == predicted
            histories += 1
    print(dict(histories=histories, literal_passes=passes,
               literal_successful_shifts=swaps, exact_failures=0))


if __name__ == '__main__':
    run()
