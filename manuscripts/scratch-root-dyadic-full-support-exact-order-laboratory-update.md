# Completed exact bounded full-support order experiment

2026-10-14. Root alone. UNREGISTERED laboratory; main MOVE direction
only. Not an all-N upper, unrestricted gap optimum or average-TOTALtime
candidate. Full support scans N(N-1)/2 on EVERY input.

Files: scratch-root-dyadic-full-support-exact-order-lab.cpp/.exe/.py,
matching JSON, independent verify_root_dyadic_full_support_exact_order_lab.py
and its audit. All commands complete, terminal exit0; no process live.
No old constructor/kernel/verifier imported. The new independent checker
reads data only and runs chain swaps rather than C++ insertion shifts.

Family: list dyadic bands[2^k,min(2^(k+1)-1,N-1)] in descending k;
permute all gaps within each band, final1. For each N<=9 enumerate ALL
those words, and ALL N! ordinary inputs, counting actual whole-word
successful shifts/comparisons separately and retaining a worst input.

| N | all band words | minimum worst moves within family | best words |
|---|---:|---:|---:|
|2|1|1|1|
|3|1|2|1|
|4|2|4|1|
|5|2|6|2|
|6|4|8|2|
|7|12|10|2|
|8|48|13|7|
|9|48|15|1|

At N8 a bestword is(5,6,4,7,3,2,1), maxW13; at N9 the unique
bestword is(8,7,4,5,6,3,2,1), maxW15. These are optima WITHIN
THIS FAMILY at finite N, not unrestricted full-order optima and not
asymptotic evidence. Report13's expectation-optimal N8word having
worst14 does not conflict: expectation and worst objectives differ.

Completed118words/19417256 true whole histories. Independent Python
full cross-exhaustionN<=7 checks63656 histories and exact max/sumW/C,
plus118 ALL worst-move witnesses and3072 independent sampled inputs
atN8/9. C++ exhaustsN8/9 itself; Python's latter scope remains sampled.

Next analytic question is actual paid traffic under the common band
order, not static support inventory. The full-support barrier385
proves those initial-held-large-order certificates stay≤N even when
the descending word itself incurs quadratic moves. Closed-atom
histories and arbitrary current inputs must remain distinguished.
