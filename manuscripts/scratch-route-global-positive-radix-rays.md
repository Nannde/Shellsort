# One actual B-ray profile, with only R points of set discrepancy

2026-10-18. Exact all-parameter state and progress identities for the
new growing-radix candidate. These are positive arithmetic structure;
they do not yet pay its numerical ordinary move count.

Let S contain B e and odd R coprime to B. At a true physical node of
the growing-radix construction, R=1 modB and its original value is
unchanged by child restriction. Define B integer rays

    E_k={u in Z:kR+B u in S},       k=0,...,B-1.

Each E_k is bounded below, cofinite, and stable under addition of R.
Only E_0 is required to be a nonnegative numerical semigroup. Retaining
the same R proves the exact cyclic nesting

    E_0 subset E_1 subset ... subset E_(B-1),
    R+E_(B-1) subset E_0.                            (BR1)

Negative ray coordinates are essential; one must not truncate them.
At the child checkpoint S=<B T,R>, R in T, ALL rays equal T.

Put a_(k,r)=min(E_k intersect(r+R Z)). BR1 implies

    a_(0,r)-R<=a_(B-1,r)<=...<=a_(1,r)<=a_(0,r).

The endpoints share one residue modulo R, so each of their differences
is either zero or R. Consequently

    |E_(B-1)\E_0|<=R,
    D_k=|E_k\E_0|<=R,
    sum_k D_k<=(B-1)R.                              (BR2)

This discrepancy bound is independent of the actual child conductor,
array length, number of prior passes, and ray-coordinate heights.
For any actual update, if A_k=|E'_k\E_k| then exactly

    A_0-A_k=D_k-D'_k.                               (BR3)

Thus progress in different rays is jointly constrained on the same
real acquired semigroup, rather than assigned independent budgets.
No identity here equates acquired integers with numerical moves.

## Exact paid min-plus updates

For a genuinely new g=kR+B h, 1<=k<B, assume its true2g,3g parents
are held. Then S'=S union(g+S), and for EVERY j simultaneously,

    E'_j=E_j union
         (h+1_{j<k} R+E_(j-k modB)).                 (BR4)

All RHS rays are the OLD rays. The indicator records the carry when
k+(j-k modB)>=B. This is not an independently optimized ray source.
At the nonmatching first valuation block, the child actually holds
g, hence the physical parent holds B g. The exact extension is then

    S'=union_(t=0)^(B-1) (t g+S),

which gives the analogous cyclic min-plus update with every real
power t included. Complete insertion, not an assumed matching pass,
supplies this genuine order acquisition.

## Exact conductor and actual zero-ray compression

Let C_k be the integer conductor of E_k, allowing negative values.
Its Apéry entries modulo e give the exact parent formula

    c(S)=max_(0<=k<B) [kR+B C_k-B+1].                (BR5)

BR1 yields C_(B-1)<=...<=C_0<=C_(B-1)+R. At the initial child
checkpoint all C_k=C_child. The completed window establishes its
actual exact semigroup described in radix-window.md. In particular

    E_0=e N_0 union [ceil(2R/B),infinity),

so C_0<=ceil(2R/B), rather than only the initial bound C_child<=2R.
The same one physical phase has therefore really compressed its zero
ray by a factor of order B. The other ray conductors need not be
positive; for k>=1 their available tail begins near(1-k)R/B.

This genuine multi-ray progress is a possible source of the additive
O(NB) term in the desired phase bound N(B+log d). It must still be
linked to the actual long-chain numerical shifts, their common
rank-records and the paid Gray order. Arithmetic genus decrease is
not numerical fee decrease. In particular BR2 does not license
spending a new NR account at each pass or each rank cut.
