# Finite 4-sorted merger scan: nondivisor gaps beat the recursive 2-barrier

2026-10-11. Independent finite scan requested after the exact 2-sorted fold reduction. This is a diagnostic finite result, not an asymptotic theorem. Frozen manuscript, fold proof, and earlier merger artifacts are untouched.

For N<=9, enumerate every permutation whose physical chains modulo 4 are increasing. Enumerate every fixed standard insertion word made from distinct gaps q<N with q not divisible by 4, in arbitrary order, ending in 1. Gaps divisible by 4 are inert on every initially 4-sorted input and remain inert by preservation; deleting them is sound for both moves and comparisons. Repeated gaps are likewise deleted after their first occurrence. Every enumerated word is required to sort every enumerated 4-sorted input.

The exact scan gives:

| N | # 4-sorted inputs | # reduced words | beta moves | move word | beta comparisons | comparison word |
|---:|---:|---:|---:|---|---:|---|
| 4 | 24 | 5 | 4 | (3,1) | 6 | (1) |
| 5 | 60 | 5 | 5 | (2,1) | 9 | (3,1) |
| 6 | 180 | 16 | 6 | (5,3,2,1) | 12 | (1) |
| 7 | 630 | 65 | 7 | (5,3,2,1) | 15 | (6,1) |
| 8 | 2520 | 326 | 10 | (5,3,2,1) | 20 | (3,1) |
| 9 | 7560 | 326 | 11 | (5,3,2,1) | 23 | (3,1) |

For N=8, the recursive parity barrier has move cost

    2 beta_2,W(4) + beta_2,W(8) = 2*3 + 7 = 13,

while the nondivisor word (5,3,2,1) has worst 4-sorted move cost 10. This word still executes the gap-2 pass and therefore does complete a 2-sorted barrier; the point is that odd nondivisor mixing happens before that barrier, so the historical costs cannot be charged as two independent parity merges. Any induction that charges every 4-sort through two independent parity merges is only an upper construction, not an optimum lower.

The comparison values are separate minimax values. A word minimizing moves need not minimize comparisons: at N=8, (5,3,2,1) has move optimum 10, while (3,1) has comparison optimum 20. Standard insertion comparisons are counted literally, including failed terminal comparisons; no N-q proxy is used.

Worst-input witnesses include N=8, word (5,3,2,1), source (5,4,0,1,6,7,3,2), with 10 moves; and N=8, comparison-optimal word (3,1), source (0,2,5,1,4,7,6,3), with 20 comparisons. These are finite witnesses only. The rows do not support an asymptotic claim. In particular, the finite move sequence 4,5,6,7,10,11 is not extrapolated. The next structured problem is a genuine r-sorted nondivisor transducer, rather than repeated binary parity merging.

The verifier exhausts all listed inputs and words and independently checks that each candidate output is sorted, then recomputes moves and comparisons by the insertion loop. It writes only its new audit file.
