"""Audit the quantifier separation and deterministic scan lower in the
oct28 average-case construction.

This does not re-prove the Fourier contraction; it checks the all-N word
geometry used after that contraction: legal gaps, strict termination, and
the number of stages whose scan bill is at least N/2.
"""
import math

H = 1 << 14
ALPHA_NUM, ALPHA_DEN = 8191, 8192


def hs(N):
    h = (N - 1) // 2
    out = []
    while h >= H:
        out.append(h)
        h = (ALPHA_NUM * h + ALPHA_DEN - 1) // ALPHA_DEN
    return out


def audit(N):
    if N < 2 * H + 2:
        return {"N": N, "passes": 0, "large_scan_stages": 0, "ok": True}
    a = hs(N)
    assert a == sorted(a, reverse=True)
    assert all(v >= H for v in a)
    # Every odd sample in [h,2h) is legal because 2h <= N-1.
    for h in a:
        assert 1 <= h < 2 * h <= N - 1
        assert any(g % 2 and h <= g < 2 * h for g in range(h, 2 * h))
    # Stages with h <= N/4 have every sampled g < N/2 and hence B=N-g>N/2.
    tail = [h for h in a if h <= N // 4]
    assert all(2 * h <= N // 2 for h in tail)
    # The ratio recurrence gives a logarithmic tail, with an explicit bound.
    if N >= 16 * H:
        expected = max(1, math.floor(math.log((N // 4) / H) /
                              math.log(ALPHA_DEN / ALPHA_NUM)))
        assert len(tail) >= expected - 2
        assert len(tail) >= 1
    return {"N": N, "passes": len(a),
            "large_scan_stages": len(tail), "ok": True}


def main():
    rows = [audit(n) for n in [2**15, 2**16, 2**18, 2**20, 2**24, 2**28]]
    # A finite Fubini selection is valid for every N; this audit only checks
    # the word support, so report no probabilistic surrogate as a theorem.
    assert all(r["ok"] for r in rows)
    print({"rows": rows, "status": "PASS"})


if __name__ == "__main__":
    main()
