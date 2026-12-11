"""Pure candidate field evaluator, NOT a theorem or frozen verifier.

The candidate is min over a nondecreasing vector of numerical rank cuts.
Each erroneous endpoint has cost base+log1p(a/(1+m)).
All inequalities below are strict; thresholds are halfway between ranks.
"""
import math


def variational_field(left, right, base=10.0, return_thresholds=False):
    q = len(left)
    assert len(right) == q
    values = sorted(left + right)
    assert len(set(values)) == 2 * q
    cuts = [values[0] - 1]
    cuts += [(a + b) / 2 for a, b in zip(values, values[1:])]
    cuts += [values[-1] + 1]
    prev = [0.0] * len(cuts)
    back = []
    for i in range(q):
        current = []
        links = []
        best = math.inf
        best_index = 0
        for k, tau in enumerate(cuts):
            if prev[k] < best:
                best, best_index = prev[k], k
            cost = 0.0
            if left[i] > tau:
                a = sum(tau < b < left[i] for b in right[i:])
                m = sum(b < tau for b in right[i:])
                cost += base + math.log1p(a / (m + 1))
            if right[i] < tau:
                a = sum(right[i] < b < tau for b in left[:i + 1])
                m = sum(b > tau for b in left[:i + 1])
                cost += base + math.log1p(a / (m + 1))
            current.append(best + cost)
            links.append(best_index)
        prev = current
        back.append(links)
    endpoint = min(range(len(cuts)), key=prev.__getitem__)
    answer = prev[endpoint]
    if not return_thresholds:
        return answer
    thresholds = [None] * q
    for i in range(q - 1, -1, -1):
        thresholds[i] = cuts[endpoint]
        endpoint = back[i][endpoint]
    return answer, thresholds


def actual_color(left, right, d):
    out_left, out_right = left[:], right[:]
    success = 0
    for i in range(len(left) - d):
        j = i + d
        if out_left[i] > out_right[j]:
            out_left[i], out_right[j] = out_right[j], out_left[i]
            success += 1
    return out_left, out_right, success


def conditional_drift(left, right, base=10.0):
    before = variational_field(left, right, base)
    drop = cost = 0
    for d in range(len(left)):
        post_left, post_right, count = actual_color(left, right, d)
        drop += before - variational_field(post_left, post_right, base)
        cost += count
    return drop, cost
