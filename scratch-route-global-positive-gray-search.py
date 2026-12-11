"""Relaxed fixed-role Gray paths; background decisions omitted, no fee bound.

The path can choose LOW/HIGH for an unvisited opposite slot independently;
real background comparisons may preempt it. Values below are relaxed path
maxima, never asserted ordinary input witnesses or true wholeword prices.
"""
from functools import lru_cache


def reflected(n):
    if n == 1:
        return [0]
    child = reflected(n//2)
    return [2*r for r in child]+[2*r+1 for r in child[::-1]]


def longest(n, reverse=False):
    order = reflected(2*n)
    if reverse:
        order.reverse()
    # Whole 2n diagonal support; full source i0..n-1, sink j0..n-1.
    offsets = [d-(n-1) for d in order]

    @lru_cache(None)
    def solve(t, side, pos, lowL, highR):
        if t == len(offsets):
            return 0
        k = offsets[t]
        j = pos+k if side == 0 else pos-k
        if not 0 <= j < n:
            return solve(t+1, side, pos, lowL, highR)
        if side == 0:
            if highR >> j & 1:
                return solve(t+1, side, pos, lowL, highR)
            # Either initial sink is HIGH and stays so, or LOW makes a left move.
            stay = solve(t+1, side, pos, lowL, highR | (1 << j))
            move = 1+solve(t+1, 1, j, lowL | (1 << pos), highR)
        else:
            if lowL >> j & 1:
                return solve(t+1, side, pos, lowL, highR)
            stay = solve(t+1, side, pos, lowL | (1 << j), highR)
            move = solve(t+1, 0, j, lowL, highR | (1 << pos))
        return max(stay, move)

    value = max(solve(0, 0, p, 0, 0) for p in range(n))
    return dict(n=n, max_L_to_R=value, states=solve.cache_info().currsize,
                scope='relaxed path, actual background excluded')


if __name__ == '__main__':
    for n in (2, 4, 8):
        print(longest(n), flush=True)
