"""Exact small-N DP for all-input matching gap words.

The unrestricted DP stores the additive-closure bitmask; this is sufficient
for minimum cost because future admissibility depends only on that closure.
The descending DP scans gaps from large to small.  The two minima are
compared, while the separate N=12 history demonstrates that a valid
arbitrary-order selected set need not itself be descending-valid.
"""
from functools import lru_cache
import json
from pathlib import Path


def closure(mask, q, n):
    # Existing mask is already additively closed.  Ascending scan propagates
    # all sums involving the new generator q, including its multiples.
    for s in range(q, n):
        if s == q or ((mask >> (s - q - 1)) & 1):
            mask |= 1 << (s - 1)
    return mask


def admissible(mask, q, n):
    if (mask >> (q - 1)) & 1:
        return False
    return ((2 * q >= n or ((mask >> (2 * q - 1)) & 1)) and
            (3 * q >= n or ((mask >> (3 * q - 1)) & 1)))


def unrestricted(n):
    @lru_cache(None)
    def dp(mask):
        if mask & 1:
            return 0, ()
        best = (10**9, ())
        for q in range(1, n):
            if not admissible(mask, q, n):
                continue
            c, tail = dp(closure(mask, q, n))
            cand = (n - q + c, (q,) + tail)
            if cand[0] < best[0]:
                best = cand
        return best
    return dp(0), dp.cache_info().currsize


def descending(n):
    @lru_cache(None)
    def dp(mask, hi):
        if mask & 1:
            return 0
        if hi <= 0:
            return 10**9
        best = dp(mask, hi - 1)  # omit hi
        if admissible(mask, hi, n):
            best = min(best, n - hi + dp(closure(mask, hi, n), hi - 1))
        return best
    return dp(0, n - 1), dp.cache_info().currsize


def check_counterexample():
    n = 12
    word = (8, 6, 4, 2, 5, 3, 1)
    mask = 0
    for q in word:
        assert admissible(mask, q, n)
        mask = closure(mask, q, n)
    mask = 0
    for q in sorted(word, reverse=True):
        if q == 5:
            assert not admissible(mask, q, n)
            break
        mask = closure(mask, q, n)


def main():
    check_counterexample()
    rows = []
    for n in range(3, 31):
        (a_cost, a_word), a_states = unrestricted(n)
        d_cost, d_states = descending(n)
        assert a_cost == d_cost
        rows.append(dict(n=n, unrestricted_cost=a_cost,
                         unrestricted_word=list(a_word),
                         unrestricted_states=a_states,
                         descending_states=d_states))
    result = dict(all_checks_passed=True, max_n=30, rows=rows,
                  note="Finite equality of minima does not prove a general exchange theorem.")
    Path("scratch-agent-matching-word-dp-audit-61.json").write_text(
        json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(result))


if __name__ == "__main__":
    main()
