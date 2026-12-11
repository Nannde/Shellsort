"""Root rational checks of bounded-kernel and inverse-kernel transport."""
from fractions import Fraction
from itertools import permutations


def inverse(span):
    return Fraction(1, 1 << (span.bit_length() - 1))


def phi(span):
    return 2 - inverse(span)


def potential(ranks, bands, weight):
    return sum((weight(j - i) for i in range(len(ranks))
                for j in range(i + 1, len(ranks))
                if ranks[i] > ranks[j] and bands[ranks[i]] == bands[ranks[j]]),
               Fraction(0))


def check_harmonic_transport():
    for gap in range(1, 129):
        cutoff = 1 << gap.bit_length()
        direct = sum((phi(t + gap) - phi(t) for t in range(1, cutoff + 1)),
                     Fraction(0))
        total = direct + Fraction(gap, cutoff)
        compressed = sum((inverse(t) for t in range(1, gap + 1)), Fraction(0))
        assert total == compressed
        assert total <= gap.bit_length()
    return 128


def check_swaps():
    count = 0
    for n in range(2, 6):
        for boundaries in range(1 << (n - 1)):
            bands = [0]
            for rank in range(1, n):
                bands.append(bands[-1] + ((boundaries >> (rank - 1)) & 1))
            for ranks in permutations(range(n)):
                before_p = potential(ranks, bands, phi)
                before_j = potential(ranks, bands, inverse)
                for i in range(n):
                    for j in range(i + 1, n):
                        a, b = ranks[i], ranks[j]
                        if a < b:
                            continue
                        post = list(ranks)
                        post[i], post[j] = post[j], post[i]
                        gap = j - i
                        delta_p = potential(post, bands, phi) - before_p
                        if bands[a] == bands[b]:
                            assert delta_p <= -phi(gap)
                        else:
                            entries = sum(
                                (bands[c] == bands[b] and c < b)
                                or (bands[c] == bands[a] and c > a)
                                for c in ranks[i + 1:j])
                            transport = sum((inverse(t) for t in range(1, gap + 1)),
                                            Fraction(0))
                            assert delta_p <= 2 * entries + 2 * transport
                            harmonic = sum((Fraction(1, t) for t in range(1, gap)),
                                           Fraction(0))
                            delta_j = potential(post, bands, inverse) - before_j
                            assert abs(delta_j) <= 4 * harmonic + 2 * transport
                        count += 1
    return count


if __name__ == '__main__':
    print({'harmonic_transport_identities': check_harmonic_transport(),
           'bounded_and_inverse_kernel_swaps': check_swaps(), 'passed': True})
