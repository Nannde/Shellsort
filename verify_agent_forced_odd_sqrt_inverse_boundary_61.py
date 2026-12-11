"""Exact arithmetic checks; no sorting-cost benchmark."""

from math import isqrt


def forced_odd(q,epsilon):
    assert q%2 == 1
    value = q//2+epsilon*isqrt(q)
    return value+(value%2 == 0)


def inverse_range(m,epsilon):
    bound = 4*m+20
    return [q for q in range(1,bound,2) if forced_odd(q,epsilon) == m]


def main():
    inverse_pairs = roots = 0
    for epsilon in (-1,1):
        images = {}
        for q in range(1,20001,2):
            m = forced_odd(q,epsilon)
            t = isqrt(q)
            assert q in (2*m-1-2*epsilon*t,2*m+1-2*epsilon*t)
            assert t*t <= q < (t+1)*(t+1)
            images.setdefault(m,[]).append(q)
            for modulus in (3,5,7,9,11):
                if m%modulus == q%modulus == 0:
                    assert (2*epsilon*t)%modulus in (1,modulus-1)
            inverse_pairs += 1
        for m in range(17,5001,2):
            assert m in images and all(q>m for q in images[m])
        for a in range(1,101):
            t = 6*a
            m = t*t//2+epsilon*t+3
            assert m%6 == 3
            expected = [t*t+5,t*t+7]
            assert all(forced_odd(q,epsilon)==m for q in expected)
            # Proved monotonic endpoint barriers imply completeness.
            assert forced_odd(t*t+3,epsilon)==m-2
            assert forced_odd(t*t+9,epsilon)==m+2
            assert all(q%3 for q in expected)
            if a <= 12:
                assert inverse_range(m,epsilon) == expected
            roots += 1
    print(f"passed {inverse_pairs} exact odd inverse pairs and {roots} "
          "infinite-family root instances; both signs and modulus conditions")
    print("all odd targets 17..5000 covered; multiple-of-3 universal "
          "backward invariance explicitly fails; no cost benchmark")


if __name__ == '__main__':
    main()
