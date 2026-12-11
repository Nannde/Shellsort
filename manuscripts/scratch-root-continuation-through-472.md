# Root continuation through §472

2026-10-16. Main/ledger/README/roadmap registered through §472; goal ACTIVE. Safe aggregate: 1078 paired unique formula tags, 1089 matching hashes, zero controls/mismatches.

## §472 quotient and multiplicity closed form

For q=2r+1 and m+r=Aq+B with 0<=B<q, the first quotient fee is exactly
D_m(q)=q*A*(A-1)/2+A*(B+1).
For signed residual v in [-r,r], the exact physical preimage multiplicity is
n_(m,q)(v)=#{d>=0: 1<=q d+(-1)^d v<=m}.
This closes the integer arithmetic in §470''s weighted decomposition. The high-first-gap case immediately recovers §471''s pair lower.

The corrected independent verifier passed 3,320 exhaustive D checks, 180,440 exhaustive multiplicity checks, and 2,000 random D plus 2,000 random multiplicity checks. An earlier overlarge three-loop verifier was stopped as an implementation-timeout and is not counted as evidence.

## Current frontier

The exact first-fold kernel is now available in closed form, but its multiplicity-weighted suffix cost still needs a structural bound for the §273 prefix-plus-tail functional V. Main unrestricted matching and uniform-random-input expected TOTAL remain open.

