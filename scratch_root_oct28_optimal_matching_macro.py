"""Exact finite scan-optimal matching refinement at prescribed endpoints.

This optimizes a compiler class, not unrestricted Shellsort. Explicit limits
return UNKNOWN with no optimality claim. No frozen checker is imported.
"""
from functools import lru_cache
import time


def close(S, h, n):
    T = set(S)
    T.add(h)
    for j in range(h, n):
        if j-h in T:
            T.add(j)
    return frozenset(T)


def solve(n, g, S, state_limit=200000, seconds=10):
    assert n >= 1 and g >= 1 and 0 in S
    if g >= n or g in S:
        return dict(status='OPTIMAL', word=[], scans=0, states=0)
    length = (n-1)//g+1
    mask = (1 << length)-1
    start = sum(1 << k for k in range(length) if k*g in S)
    choices = {}
    calls = 0
    deadline = time.monotonic()+seconds

    def held(M, k):
        return k >= length or (M >> k)&1

    @lru_cache(None)
    def dp(M):
        nonlocal calls
        calls += 1
        if calls > state_limit or time.monotonic() > deadline:
            raise TimeoutError
        if M&2:
            return 0
        best = None
        for k in range(1, length):
            if held(M, k) or not held(M, 2*k) or not held(M, 3*k):
                continue
            T = (M | (M << k)) & mask
            candidate = (n-k*g+dp(T), k)
            if best is None or candidate < best:
                best = candidate
        assert best is not None
        choices[M] = best[1]
        return best[0]

    try:
        bill = dp(start)
    except TimeoutError:
        return dict(status='UNKNOWN', states=calls)
    M = start
    word = []
    while not M&2:
        k = choices[M]
        word.append(k*g)
        M = (M | (M << k)) & mask
    assert sum(n-h for h in word) == bill
    return dict(status='OPTIMAL', word=word, scans=bill, states=calls)


def recursive_baseline(n, g, S):
    """The 2/3 compiler, strengthened to skip every semigroup-held gap."""
    word = []
    def acquire(h):
        nonlocal S
        if h >= n or h in S:
            return
        acquire(2*h)
        acquire(3*h)
        if h not in S:
            word.append(h)
            S = close(S, h, n)
    acquire(g)
    return word


def solve_word(n, word, state_limit=200000, seconds=10):
    """Minimize scans over matching refinements preserving EVERY old boundary.

    Budgets are global across macros. UNKNOWN returns no complete word or
    optimal-price claim. The input need not end in1; arbitrary positive,
    repeated and vacuous requests are supported on N>=1 actual sites.
    """
    if not isinstance(n, int) or n < 1:
        raise ValueError('n must be a positive integer')
    word = tuple(word)
    if any(not isinstance(g, int) or g < 1 for g in word):
        raise ValueError('gaps must be positive integers')
    if state_limit < 0 or seconds < 0:
        raise ValueError('budgets must be nonnegative')
    deadline = time.monotonic()+seconds
    held = frozenset({0})
    compiled, macros, boundaries = [], [], []
    states = bill = 0
    for index, g in enumerate(word):
        row = solve(n, g, held, state_limit=max(0, state_limit-states),
                    seconds=max(0, deadline-time.monotonic()))
        states += row['states']
        if row['status'] != 'OPTIMAL':
            return dict(status='UNKNOWN', failed_request=index,
                        completed_requests=index, states=states,
                        completed_scan_lower_bound=bill)
        compiled.extend(row['word'])
        macros.append(row['word'])
        boundaries.append(len(compiled))
        bill += row['scans']
        if g < n:
            held = close(held, g, n)
    assert bill == sum(n-h for h in compiled)
    return dict(status='OPTIMAL', word=compiled, macros=macros,
                boundaries=boundaries, scans=bill, states=states,
                scope='universally matching; every original endpoint preserved')
