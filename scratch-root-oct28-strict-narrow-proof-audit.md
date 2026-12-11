# Narrow-band construction: requirement-by-requirement proof audit

2026-10-28. This audit concerns the user-requested classical decreasing
average-case upgrade, not completion of the entire long-term goal.

| Requirement | Authoritative proof | Finding |
|---|---|---|
| Every original N, no padding | SN2/SN6; N1 empty, h0<H actual gap1 | Covered |
| Strictly decreasing gaps, final1 | SN3 floor recurrence and half-open bands | Covered for every support word |
| Input-independent schedule | Deterministic temperatures, all choices presampled | Covered |
| One fixed word, INPUT expectation | SN15 finite exact mean argmin, finite averaging | Covered, offline synthesis may be enormous |
| Full actual binary orbit | SN9/10 pointwise same-input modulation, no state reset | Covered |
| All primitive divisor atoms | SN5--8 low/high split, even denominators zero, no coprime assumption | Covered |
| Same ranked input and common sampled gap | SN11 coarea over actual thresholds | Covered; does not assume threshold independence |
| Costs of acquired prefixes | Every actual pass charged in SN6 | Covered; reference certificates prove drift only |
| Block stitching / arbitrary lengths | No artificial blocks or stitched inputs used; finite original array throughout | No unproved stitching transfer needed |
| Actual successful moves | One complete pass W<=2sqrt(NQ)/g, invariant/Jensen | O(N log N) in stated expectation |
| Actual comparisons/root termination | W<=C<=W+B and C>=B | Covered without claiming C=W+B |
| All scans | B=sum(N-g), Theta(N log N) on support asymptotically | Covered |
| Last cleanup | Explicit gap1 paid at actual exit energy | Covered; huge fixed cutoff retained in constant |
| Optimal average TOTAL order | O from SN14/15, Omega from deterministic scans | Theta(N log N) |
| Efficient practical fixed-gap synthesis | No such estimate | Not established, not silently claimed |
| Fixed-word ALL-input worst optimum | WORD expectation cannot exchange with max | Not established; overall goal stays active |

Two important arithmetic checks:

1. Narrowing multiplies only the HIGH-denominator bound by2K. The low
   weight comparison is1+10/D because h>=KD². Multiplying the reference
   contraction byK instead would invalidate the conclusion.
2. Cooling uses floor(Kh/(K+1)), not the old overlapping-band recurrence.
   The new upper endpoint is<=the old lower endpoint; it is excluded,
   so equality of endpoints still produces strict gap decrease.

The analytic dependency chain was reread in the actual source files:
517.9's binary sparse certificate,518.1's exact modulation identity,
518.2/3's moment-restricted large sieve. At reference T=2^256 the correct
binary noise radius is(t+25)T=282T, with t257 and delta1/777. The old
154T/393 constants from T=2^128 were NOT reused for the new reference.

Fresh checker `verify_root_oct28_strict_narrow_schedule.py` reports PASS:
4930 weight checks,1500 cooling/invariant checks, seven constant checks,
five complete production word generations (largest317987 passes), and
508 actual finite base histories. Production words check legal geometry,
not sorting on astronomically large arrays; all-size correctness and
fees follow from the stated proof. No finite experiment is presented as
proof of uniform drift. Frozen old audit files were not modified.

The previously considered wide dyadic constant-k candidate is still
unproved. It was not used in this theorem. Its finite mean-cost tables,
the marked-state evaluator, and the covariance response lemmas retain
their stated independent scopes. The marked evaluator supplies a finite
exact way to implement SN15's objective, not an efficient synthesis bound.
