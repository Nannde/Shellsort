"""Fresh finite realization of infinite held binary fronts and majorization."""
from random import Random


def transform(n, g):
    q = len(n)
    pad = max(abs(z) for z in n)+g+5
    left, right = -pad*q, pad*q
    a = [int(p//q >= n[p % q]) for p in range(left, right)]
    old_mass = sum(1-z for z in a)
    for r in range(g):
        sites = list(range(left+((r-left) % g), right, g))
        low = sum(a[p-left] == 0 for p in sites)
        for j, p in enumerate(sites):
            a[p-left] = int(j >= low)
    assert sum(1-z for z in a) == old_mass
    out = []
    for r in range(q):
        word = [a[p-left] for p in range(left+r, right, q)]
        assert word == sorted(word)
        out.append(sum(z == 0 for z in word)-pad)
    assert sum(out) == sum(n)
    return out


def check():
    rng = Random(159729)
    transforms = comparisons = interval_cases = 0
    for q in range(1, 10):
        for g in range(1, 13):
            for _ in range(25):
                u = [rng.randrange(-6, 7) for _ in range(q)]
                v = [rng.randrange(-6, 7) for _ in range(q)]
                tu, tv = transform(u, g), transform(v, g)
                transforms += 2
                k = [b-a for a, b in zip(u, v)]
                kp = [b-a for a, b in zip(tu, tv)]
                assert sum(kp) == sum(k)
                for a in range(-15, 16):
                    assert sum(min(z, a) for z in kp) >= sum(min(z, a) for z in k)
                    comparisons += 1
                shift = rng.randrange(-5, 6)
                assert transform([z+shift for z in u], g) == [z+shift for z in tu]
                w = [a+rng.randrange(8) for a in u]
                tw = transform(w, g)
                before = [b-a for a, b in zip(u, w)]
                after = [b-a for a, b in zip(tu, tw)]
                assert all(z >= 0 for z in after)
                assert sum(z*z for z in after) <= sum(z*z for z in before)
                aa, bb = sorted(after, reverse=True), sorted(before, reverse=True)
                assert all(sum(aa[:j]) <= sum(bb[:j]) for j in range(1, q+1))
                interval_cases += 1
    print({'infinite_front_transforms': transforms,
           'signed_stop_loss_inequalities': comparisons,
           'ordered_original_interval_fronts': interval_cases,
           'translation_conservation_heldness_majorization': True})


if __name__ == '__main__':
    check()
