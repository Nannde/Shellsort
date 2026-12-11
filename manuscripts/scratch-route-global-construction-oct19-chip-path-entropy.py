"""Fresh check of an explicit common-path chip entropy; no registered driver."""
import importlib.util
import math
from pathlib import Path
from random import Random

path = Path(__file__).with_name('scratch-route-global-construction-oct19-strong-entry-marker.py')
spec = importlib.util.spec_from_file_location('strong_entry', path)
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)


def entropy(x, q):
    z = [0]*q
    locations = [0]*len(x)
    for i, key in enumerate(x):
        locations[key] = i
    score = 0.0
    for i in locations:
        r = i % q
        assert i//q == z[r]
        p = (r-1) % q
        departure = z[p] + (2 if r == 0 else 1) - z[r]
        assert departure >= 1
        score += math.log(departure)
        z[r] += 1
    return score


def probe(q, trials, rng):
    target = 1 << int(1.35*(q.bit_length()-1))
    word, _ = base.partial_word(q, target)
    minimum = (float('inf'), None)
    maximum = (-float('inf'), None)
    for trial in range(trials):
        x = base.source(3*q*q, q, rng)
        for g in word:
            before = entropy(x, q)
            w = 0
            for i in range(g, len(x)):
                if x[i-g] > x[i]:
                    x[i-g], x[i] = x[i], x[i-g]
                    w += 1
            if w:
                gain = (entropy(x,q)-before)/w
                if gain < minimum[0]:
                    minimum = gain, (q, trial, g, w)
                if gain > maximum[0]:
                    maximum = gain, (q, trial, g, w)
    return minimum, maximum


if __name__ == '__main__':
    rng = Random(19101984)
    for q in (4,8,16,32):
        print(q, probe(q, 20, rng), flush=True)
