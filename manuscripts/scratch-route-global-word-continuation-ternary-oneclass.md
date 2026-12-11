# A single nonzero physical class is enough at each ternary node

2026-10-17. Broader genuine static construction; its move price is open.

The same pure constructor `ternary-window.py` now accepts `classes=(1,)`
or `(2,)`. At every true node it buys only missing g in [K,K+d) in that
ONE congruence class modulo3, still with K=ceil((3Cchild+2R)/2).
Actual2g,3g eligibility and pair-sum closure are unchanged.

For each residue r modulo d, choose the unique k in{0,1,2} such that
r-k belongs to the purchased class modulo3. If t_(r-k) is its window
representative, then kR+t_(r-k) is available (possibly already held).
Therefore its Apéry representative is at most K+d-1+2R and

    Cparent <= K+2R <= (3/2)Cchild+3R+1/2.

The same exponent a0=1+log_3(3/2)<sqrt2 follows, with a larger constant.
There are at most sum_(j=1)^J 3^(j-1)=(q-1)/2 noninert passes.
This is still an O(q)-pass word, not the cheap fixed-logpower acquisition
excluded by the comparison lower bound.

The exact Apéry update for any allowed class subset A is

    w'_r=min(w_r, min_{0<=k<3, (r-k mod d) mod3 in A}
                         (kR+t_(r-k mod d))).

As before, any nonzero extra 3T increment is at least d, so cannot beat
the available same-class window representative with the same k. Pair
sums of new gaps already belong to entry, proving that every permitted
priority shares one fixed gapset and one retained output.

The possible advantage is graph structure: all supported distances have
one residue mod3. In the actual fixed-role inverse graph, each physical
source class can connect only to one sink class. The three class pairs
share no active vertex, because a fixed source cannot simultaneously be
a sink. Thus one whole phase decomposes into three disjoint numeric
comparison components, on the same real input. Their inherited cross-R
constraints and prior child histories remain retained. This does not
by itself bound their costs or permit independent worst inputs.

The base for class1 happens to buy no new gap at d3 (R is already held),
while class2 acquires one; neither changes the asymptotic recurrence.
The stronger 9/10 and uniform smallspan deadline constants established
for the TWO-class family are NOT asserted for these variants without
their own proof. They remain an independent broader fee construction.
