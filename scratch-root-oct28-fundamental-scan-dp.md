# Exact finite acquisition search with complete TOTAL accounting

2026-10-28. Constructive probe of nonmonotone additive parent acquisition.
It reuses the existing fundamental-acquisition model and exact bitset
semigroup implementation principle from
scratch-route-global-positive-weighted-expansion.md.
It is NOT a new asymptotic upper, nor the optimum of unrestricted Shellsort.

## FS1. State and admissible requests

For fixed N, let S be the retained nonnegative additive semigroup,
truncated below N; distances >=N are vacuously held.
Initially S={0}. A nonredundant request g is admissible if

    g notin S, and 2g,3g are held (or >=N).

It is executed as ONE ordinary complete insertion pass. Previously
held orders survive. All runner lags k>=2 are combinations of 2 and 3,
so the only possible inversions are disjoint adjacent runner pairs.

No numerical order is imposed on the requests. Earlier parents may be
positive combinations of nonmultiples, rather than explicit 2g or 3g.
Every positive-combination parent must lie in the ACTUAL prefix S.

Since every kg, k>=2, is already held, the exact next state is

    S_new=(S union (g+S)) intersect [0,N).          (FS1)

The state strictly grows. If S has a hole, its largest hole is eligible,
so every state can be completed. Universal sorting requires gap1;
the terminal condition is 1 in S, equivalently S=[0,N).

## FS2. Literal per-pass TOTAL is at most three times scans

For one runner of length l, write w for its matching swap count and
r for the indicator that its first two entries are swapped.
Complete insertion has c=w+(l-1)-r comparisons and l-1 outer scans.
Consequently TOTAL=2(l-1)+2w-r.

If l is odd, w<=(l-1)/2, so 2w-r<=l-1.
If l is even and w<l/2, the same inequality holds. If w=l/2,
the matching covers every vertex of the runner path and must include
its root edge, giving r=1 and again 2w-r=l-1.
Length0/1 chains contribute zero.

Summing actual finite runners gives

    W_g+C_g+scans_g <=3(N-g),                     (FS2)

including root termination and unequal runner lengths.
Thus every admissible complete word has the all-input certificate

    worst TOTAL <=3 sum_g (N-g).                 (FS3)

This bound is a sufficient upper certificate; it does not say that
one input attains all per-pass maxima simultaneously.

## FS3. Exact chronological optimization

The minimum scan bill in THIS certificate model satisfies

    F(S)=min_(eligible g) [N-g+F(S_new)],
    F(complete)=0.                               (FS4)

The solver memoizes the acyclic recursion on semigroup bitsets and
recovers an input-independent word. Since FS1 adds exactly one new
generator's closure and all eligible gaps are considered, FS4 is exact
within this model. It is not an optimization over arbitrary high-cost
complete passes or over actual worst-input move vectors.

Resource limits are part of the result: 200,000 states and 15 seconds
per size. A limit returns UNKNOWN with no claimed optimum.

## FS4. Executed result and its limit

The saved run checks even N=4,6,...,30. At every completed size the
minimum scan bill equals that of the full Pratt support:

    N:       16   18   20   22   24   26   28   30
    min B:   83  101  121  141  161  183  206  230

N=30 uses 98,681 states. N=32 reaches 200,001 calls and returns UNKNOWN.

This experiment permitted additive parents and nonmonotone schedules.
It found no scan saving in the listed finite range. It does NOT prove
Pratt optimal for arbitrary N, nor rule out a growing saving, nor supply
a new optimal Shellsort complexity theorem.

An independent set-based Dijkstra search with repeated positive-sum
closure verifies every optimum for N=2,...,16. Literal permutation
enumeration through N=7 verifies 5,912 complete histories and 28,646
passes, including all parent orders and the exact comparison identity
used in FS2. The finite upper bounds are valid by the analytic argument;
the small tests do not supply an asymptotic extrapolation.

Commands:
    python scratch_root_oct28_fundamental_scan_dp.py
    python verify_root_oct28_fundamental_scan_dp.py

Both scripts write their own JSON results. No previously registered
proof, frozen verifier or audit is overwritten. The constructive
main goal remains open; this records an honestly priced search
without treating a small optimal certificate as the final goal.

