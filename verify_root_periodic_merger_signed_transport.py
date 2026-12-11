"""Independent affine periodic intrinsic sorting / finite same-source audit.

Input/output positions are indexed by integer key representative, not by
the initial chain label. Finite actual insertion is a separate implementation.
"""
from itertools import product
from math import comb
from pathlib import Path
import json
import random


def window(z):
    k = len(z)
    return tuple(a+k*v for a, v in enumerate(z))


def array_value(pos, i):
    k = len(pos)
    for a, p in enumerate(pos):
        if (i-p) % k == 0:
            return a+k*((i-p)//k)
    raise AssertionError('inverse residues not a permutation')


def periodic_pass(pos, q):
    k = len(pos)
    D = max(abs(p-a) for a, p in enumerate(pos))
    initial_sum = sum(pos)
    W = sum(array_value(pos, i) > array_value(pos, i+j*q)
            for i in range(k) for j in range(1, 2*D//q+1))
    out = []
    for a, p in enumerate(pos):
        r = p % q
        charge = sum((array_value(pos, i) < a)-(i < a)
                     for i in range(a-D, a+D+1) if i % q == r)
        result = r+q*((a-1-r)//q+charge+1)
        assert (result-p) % q == 0
        out.append(result)
    out = tuple(out)
    assert len({p % k for p in out}) == k
    assert sum(out) == initial_sum
    assert max(abs(p-a) for a, p in enumerate(out)) <= D
    assert all(array_value(out, i) < array_value(out, i+q) for i in range(k))
    digits = tuple((u-v)//q for u, v in zip(out, pos))
    assert sum(abs(d) for d in digits) <= 2*W
    if q >= 2*D:
        assert out == pos and W == 0
    return out, W, digits


def insertion(x, q):
    y = list(x)
    W = C = 0
    for i in range(q, len(y)):
        value = y[i]
        j = i
        while j >= q:
            C += 1
            if y[j-q] < value:
                break
            y[j] = y[j-q]
            j -= q
            W += 1
        y[j] = value
    return y, W, C


def parallel(x, q, D):
    y = list(x)
    layers = 2*((2*D+q-1)//q)+4
    swaps = 0
    for layer in range(layers):
        for i in range(len(y)-q):
            if (i//q) % 2 == layer % 2 and y[i] > y[i+q]:
                y[i], y[i+q] = y[i+q], y[i]
                swaps += 1
    assert all(y[i] < y[i+q] for i in range(len(y)-q))
    return y, swaps, layers


def ball(p, K):
    return sum(2**j*comb(p,j)*comb(K,j) for j in range(min(p,K)+1))


def main():
    binary_windows = 0
    for length in range(1, 13):
        for bits in product((0, 1), repeat=length):
            for phase in (0, 1):
                state = list(bits)
                for layer in range(2*length):
                    for i in range((phase+layer) % 2, length-1, 2):
                        if state[i] > state[i+1]:
                            state[i], state[i+1] = state[i+1], state[i]
                assert state == sorted(bits)
                binary_windows += 1
    intrinsic = parallel_checks = locality = inversion_density = 0
    random_word_runs = actual_passes = 0
    rng = random.Random(319)
    for k in range(2, 12):
        for _ in range(24):
            z = [0]*k
            for a in range(0, k-1, 2):
                z[a] = rng.randrange(-3, 4)
                z[a+1] = -z[a]
            pos = window(z)
            D = max(abs(p-a) for a, p in enumerate(pos))
            choices = [q for q in range(1, max(3, 2*D+3))]
            qs = [rng.choice(choices) for _ in range(6)]+[1]
            n = max(64, 256*(len(qs)+1)*max(D,k))
            finite = [array_value(pos, i) for i in range(n)]
            assert all(finite[i] < finite[i+k] for i in range(n-k))
            initial = pos
            all_digits = []
            total_infinite = total_finite = total_C = 0
            margin = 0
            for q in qs:
                out, W, digits = periodic_pass(pos, q)
                intrinsic += 1
                # Independent finite parallel sorting agrees with insertion.
                if actual_passes % 7 == 0:
                    # Use a short array with a boundary, at either phase origin.
                    short = [array_value(pos, i-11) for i in range(9*max(D,k)+27)]
                    a, wa, _ = insertion(short, q)
                    b, wb, layers = parallel(short, q, D)
                    assert a == b and wa == wb
                    if q < 2*D:
                        assert layers*q <= 16*D
                    parallel_checks += 1
                y, w, c = insertion(finite, q)
                if q < 2*D:
                    # Before the pass, inversion pairs whose left endpoint lies
                    # in this core have both endpoints in the old agreed core.
                    length = n-2*margin-4*D
                    if length >= k:
                        periods = length//k
                        assert w >= periods*W
                        inversion_density += 1
                    margin += 16*D
                assert all(y[i] == array_value(out, i)
                           for i in range(margin, n-margin))
                locality += 1
                assert w*2*k >= n*W  # n chosen to guarantee half-core.
                assert max(abs(y[i]-i) for i in range(n)) <= D
                finite = y
                pos = out
                all_digits.append(digits)
                total_infinite += W
                total_finite += w
                total_C += c
                actual_passes += 1
            assert pos == tuple(range(k))
            reconstructed = tuple(a-sum(q*d[a] for q,d in zip(qs, all_digits))
                                  for a in range(k))
            assert reconstructed == initial
            assert sum(abs(d) for row in all_digits for d in row) <= 2*total_infinite
            assert 2*k*total_finite >= n*total_infinite
            assert finite == sorted(finite)
            random_word_runs += 1
        print(f'k={k}: periodic transport and actual finite common-source passed', flush=True)

    code_families = code_inputs = 0
    for k in range(2, 8):
        for M in (1, 2):
            words = [(1,), (k+1, k-1, 1), (2*k+1, 3, 2, 1),
                     (k-1, k+2, k-1, 1), (9, 5, 7, 3, 1)]
            for word in words:
                codes = set()
                maximum = 0
                for choices in product(range(-M, M+1), repeat=k//2):
                    z = [0]*k
                    for r,v in enumerate(choices):
                        z[2*r] = v
                        z[2*r+1] = -v
                    initial = pos = window(z)
                    digits = []
                    total = 0
                    for q in word:
                        pos, w, d = periodic_pass(pos, q)
                        total += w
                        digits.extend(d)
                    assert pos == tuple(range(k))
                    assert tuple(digits) not in codes
                    codes.add(tuple(digits))
                    maximum = max(maximum, total)
                    code_inputs += 1
                expected = (2*M+1)**(k//2)
                assert len(codes) == expected
                assert expected <= ball(k*len(word), 2*maximum)
                assert expected <= 2**(2*maximum)*3**(k*len(word))
                code_families += 1
    result = dict(exhaustive_binary_window_two_phase_checks=binary_windows,
                  periodic_intrinsic_pass_checks=intrinsic,
                  independent_parallel_vs_insertion_checks=parallel_checks,
                  finite_interior_locality_checks=locality,
                  actual_inversion_density_core_checks=inversion_density,
                  actual_arbitrary_word_runs=random_word_runs,
                  actual_finite_insertion_passes=actual_passes,
                  signed_transport_code_families=code_families,
                  distinct_affine_inputs_in_code_families=code_inputs,
                  passed=True,
                  scope='Affine periodic integer-key transport, finite actual same-source locality/lower, signed net-displacement injection for arbitrary k including odd. The uniform asymptotic comparison theorem requires the accompanying size-independent proof.')
    Path('scratch-root-periodic-merger-signed-transport-audit.json').write_text(
        json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps(result, ensure_ascii=False))


if __name__ == '__main__':
    main()
