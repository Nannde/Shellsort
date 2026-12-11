"""Uniform paid rounded-anchor prime fold, standalone ordinary validation."""
from random import Random
from importlib.util import spec_from_file_location, module_from_spec

s = spec_from_file_location('nf', 'scratch-route-global-construction-oct19-nested-fold.py')
nf = module_from_spec(s)
s.loader.exec_module(nf)


def word(p, R):
    assert p % 2 and p >= 3
    H = 1
    while H < (p-1)*(R-1):
        H *= 2
    anchors = []
    a = p
    while a > 1:
        a = (a+2)//3
        a += not(a % 2)
        anchors.append(a)
    gaps = []
    h = H//2
    while h:
        gaps.extend(h*a for a in anchors)
        h //= 2
    return gaps


def run():
    rng = Random(261019919)
    histories = passes = shifts = 0
    for p in (3, 5, 7, 9, 11, 17, 31, 61):
        for b in (1, 3, 8):
            R = b*p+1
            for n in (31, 80, 171, 320):
                for _ in range(3):
                    x = nf.ideal_source(n, p, R, rng)
                    for g in word(p, R):
                        assert nf.held(x, 2*g) and nf.held(x, 3*g)
                        x, w = nf.insertion(x, g)
                        assert w <= n//2
                        shifts += w
                        passes += 1
                    assert x == sorted(x)
                    histories += 1
    print(dict(ordinary_whole_histories=histories,
               true_parent_passes=passes, actual_shifts=shifts, failures=0))


if __name__ == '__main__':
    run()
