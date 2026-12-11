"""Audit the corrected BA construction, not merely arbitrary block additivity."""
from pathlib import Path
from fractions import Fraction
from random import Random
import json


def insertion(x, g):
    W = C = 0
    for i in range(g, len(x)):
        key, j = x[i], i
        while j >= g:
            C += 1
            if x[j-g] < key:
                break
            x[j] = x[j-g]
            W += 1
            j -= g
        x[j] = key
    return W, C, max(0, len(x)-g)


def grid(n):
    out = set()
    u = 1
    while u < n:
        v = u
        while v < n:
            out.add(v)
            v *= 3
        u *= 2
    return sorted(out, reverse=True)


def power(g, B):
    while g > 1 and g % B == 0:
        g //= B
    return g == 1


def source(n, A, B, word):
    P = 1
    while 10*A*P*B <= n:
        P *= B
    assert P > 1 and 10*A*P <= n
    q, records = P, []
    for t, g in enumerate(word):
        if power(g, B) and g < q:
            records.append((t, g, q))
            q = g
    assert q == 1
    v = [0]*A
    fee = {}
    jump_sum = 0
    for t, q, Q in reversed(records):
        assert Q % q == 0
        D = Q//q
        center = (D-1)*(A-1)//2
        T = [i+q*(center-(D-1)*(pow(Q, -1, A)*i % A))
             for i in range(A)]
        v = [T[i]+v[T[i] % A]-i for i in range(A)]
        assert sum(v) == 0
        assert all(Q+v[(i+Q) % A]-v[i] > 0 for i in range(A))
        # Independently enumerate base inverse inversions for ell(A,D).
        base = [center-(D-1)*(pow(D, -1, A)*i % A)
                for i in range(A)]
        ell = sum(base[i]-base[(i+k) % A] > k
                  for i in range(A)
                  for k in range(1, max(base)-min(base)+1))
        assert 2*ell >= (D-1)*(A*A//4)
        fee[t] = ell
        jump_sum += D-1
    assert max(map(abs, v)) <= (A-1)*(P-1)//2
    raw = [i+v[i % A] for i in range(n)]
    assert len(set(raw)) == n
    ranks = {z: i for i, z in enumerate(sorted(raw))}
    x = [ranks[z] for z in raw]
    assert all(x[i] < x[i+A] for i in range(n-A))
    return x, P, records, fee, jump_sum


def boundary_comparisons(right, left_len, g):
    return sum(left_len+i % g >= g and
               all(right[i] < right[j] for j in range(i-g, -1, -g))
               for i in range(len(right)))


def check(n, word, mode):
    n3, n2 = n//2, n-n//2
    left, P3, rec3, fee3, J3 = source(n3, 2, 3, word)
    right, P2, rec2, fee2, J2 = source(n2, 3, 2, word)
    joint = left + [n3+z for z in right]
    W = C = S = E = inert = gates = 0
    for t, g in enumerate(word):
        extra = boundary_comparisons(right, n3, g)
        jw, jc, js = insertion(joint, g)
        lw, lc, ls = insertion(left, g)
        rw, rc, rs = insertion(right, g)
        assert joint == left + [n3+z for z in right]
        assert jw == lw+rw
        assert jc == lc+rc+extra
        assert js-ls-rs == max(0,n-g)-max(0,n3-g)-max(0,n2-g)
        for A, local_n, local_w, fees in [
                (2,n3,lw,fee3), (3,n2,rw,fee2)]:
            if t in fees:
                assert 2*A*local_w >= local_n*fees[t]
                gates += 1
            else:
                assert local_w == 0
                inert += 1
        assert all(left[i] < left[i+2] for i in range(n3-2))
        assert all(right[i] < right[i+3] for i in range(n2-3))
        W += jw; C += jc; S += js; E += extra
    assert joint == list(range(n))
    bound = Fraction(n3*J3, 8)+Fraction(n2*J2, 6)
    assert W >= bound
    return dict(n=n, mode=mode, P3=P3, P2=P2, p3=len(rec3),
                p2=len(rec2), J3=J3, J2=J2, moves=W,
                comparisons=C, scans=S, extra_comparisons=E,
                lower_numerator=bound.numerator,
                lower_denominator=bound.denominator,
                passes=len(word), record_gates=gates,
                inert_local_passes=inert)


def main():
    rng = Random(281033)
    rows = []
    for n in [180, 257, 513, 1025, 2049, 4097]:
        full = grid(n)
        for mode in range(8):
            word = full[:]
            if mode >= 3:
                word = [g for g in word if g == 1 or rng.randrange(3) == 0]
            if mode == 1:
                word.reverse()
            elif mode >= 2:
                rng.shuffle(word)
            if mode >= 4:
                word += [rng.choice(word) for _ in range(4)]
            rows.append(check(n, word, mode))
    totals = {key: sum(r[key] for r in rows)
              for key in ["passes", "record_gates", "inert_local_passes",
                          "moves", "comparisons", "scans", "extra_comparisons"]}
    result = dict(status="PASS", scope="corrected inverse sources and literal "
                  "complete histories; finite calibration, not asymptotic proof",
                  histories=len(rows), totals=totals, rows=rows)
    Path(__file__).with_suffix(".json").write_text(
        json.dumps(result, indent=2)+"\n", encoding="utf-8")
    print(json.dumps({k:v for k,v in result.items() if k != "rows"}))


if __name__ == "__main__":
    main()
