# Root continuation through §469

2026-10-16. Main/ledger/README/roadmap registered through §469; goal ACTIVE. Safe aggregate: 1069 paired unique formula tags, 1086 matching hashes, zero controls/mismatches.

## §469 pure-three exact radius

For Q_k=(3^(k-1),...,3,1), let R_k=(3^k-1)/2. The exact fold action satisfies E_k(e)=0 and A_k(e)<=k for every 0<=e<=R_k; at e=R_k+1 the action is exactly k+1. The proof is an all-size induction on the first q=3^(k-1) fold: d=0 handles e<=R_(k-1), d=1 reflects the middle interval into [0,R_(k-1)], and d=2 at the first outside boundary forces the extra unit.

Thus the pure-three word gives a binary Fix(2) merger moves upper <=k floor(N/2) whenever floor(N/2)<=R_k, hence O(N log N) for all N. This is an exact baseline, not a move-optimality theorem.

Verifier evidence: 398586 radius edges, 12 boundary checks, 158178 literal small 2-sorted inputs. New result not Lean verified.

## Current binary frontier

Canonical signed inverse requires signed d and |v|<=(q-1)/2 at each inverse step; forward/inverse consistency passed. Exact all-subset search through m=30 found minimum maximum action K=2 up to m=4, K=3 up to m=13, K=4 up to m=30. Fixed-word radii include pure-three R_k and sparse candidates, but no asymptotic sparse upper is proved. The next question is whether m_max(K) grows faster than 3^K, which would improve binary moves, or whether a universal action-occupation lower forces K=Omega(log m).

Main unrestricted matching and uniform-random-input expected TOTAL remain open.


## Odd-radix calibration (unregistered)

The naive odd-radix extension is false as a moves improvement. Exact forward folds for words (b^(k-1),...,b,1) give, at four gaps, radius 40 for b=3, 12 for b=5, 10 for b=7, and 4 for b=9 and b=11 under the same action budget k. The d=0 half interval of the first fold can exceed what the remaining word covers; pure b=3 is special because (3^(k-1)-1)/2 exactly matches the previous radius. No odd-radix theorem is registered beyond §469.
