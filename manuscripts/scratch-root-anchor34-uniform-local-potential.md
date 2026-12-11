# A five-position potential gives an exact conditional two-pass cost for all lengths

2026-10-14. This is a uniform-length **conditional suffix** result, not a
near-linear full sorting algorithm or a matching bound over all fixed gap
words. It extends the finite-potential experiment of §336–337 to a spatial
local potential with a complete boundary proof. Matching-pass facts reuse
the earlier prefix-hole criterion and the final2,3 path matching theorem.
The finite-state/difference-constraint method is classical; no priority
claim is made. The new exact certificate has not been checked in Lean.

## Exact statement and scope

Let N>=4, and let x be any genuine permutation sorted at both gaps3 and4.
Run complete standard insertion passes (2,1), using that **one input**.
Then the maxima over all such x are

    max W_(2,1) = N-1-1{N mod4=1},
    max C_(2,1) = 3N-6.

Both maxima are attained simultaneously by the explicit family below.
These are fees of the last two passes only. The earlier3/4 passes can cost
quadratically on unrestricted input. The theorem supplies no cheap route
to the anchored domain.

More generally, for d>=1, N>=4d, condition on sorting at gaps3d and4d
(4d-sortedness is vacuous at N=4d). For each residue r modulo d let
L_r=#{i<N:i mod d=r}. Then the exact conditional maxima of (2d,d) are

    max W_(2d,d) = N-d-#{r:L_r mod4=1},
    max C_(2d,d) = 3N-6d.

The final state here is d-sorted. For d>1 this suffix does not finish
global sorting. Each residue class has length>=4, so the scalar theorem
applies. Independent rank sets in the different classes give simultaneous
attainment on one genuine global input.

## Why the actual two-pass fee is local

Before gap2, every chain inversion has distance2 only: distance4 is already
sorted, and distance6 is sorted by3+3; every higher even multiple is a
nonnegative combination of4 and6. Two inverted distance2 edges cannot
share an endpoint because that would invert their distance4 endpoints.
Consequently gap2 exchanges one disjoint matching of these input edges.

Write y=Q_2 x. For each position i its actual output value is

    y_i = x_(i-2) if i>=2 and x_(i-2)>x_i,
          x_(i+2) if i+2<N and x_i>x_(i+2),
          x_i otherwise.

The first two conditions cannot both hold. Both old gaps remain sorted.
Since2 and3 generate all distances>=2, all inversions of y are adjacent
and form a path matching. Hence actual suffix moves are exactly

    W = sum_(i=0)^(N-3) 1{x_i>x_(i+2)}
        +sum_(i=0)^(N-2) 1{y_i>y_(i+1)}.

A final adjacent inversion depends on only six consecutive input
positions, because y_i and y_(i+1) use their distance2 neighbors. This
locality is established on the actual input, not on separately maximized
lag inventories or independently chosen checkpoint laws.

## Exact spatial telescoping certificate

Normalize every five-position window by replacing its numerical keys
with ranks0,...,4. It is one of exactly25 patterns sorted at the legal
local gaps3 and4. Appending a key produces one of exactly61 six-position
patterns sorted at3 and4. Let s,t be its first/last normalized five-key
patterns. With positions0,...,5 in that six-key pattern define

    f = 1{x_3>x_5}+1{y_2>y_3}.

The indicated y_2,y_3 use neighbors0,4 and1,5, so the window determines
them completely. This is the new gap2 inversion and new gap1 inversion
whose endpoints become determined upon appending the last key.

For a five-key pattern z let

    I(z) = sum_(i=0)^2 1{z_i>z_(i+2)}
           +sum_(i=0)^1 1{(Q_2z)_i>(Q_2z)_(i+1)},
    T(z) = 1{(Q_2z)_2>(Q_2z)_3}
           +1{(Q_2z)_3>(Q_2z)_4}.

For any actual N>=5 input, with s_N its last normalized five-key window,
the exact decomposition is

    W = I(s_5)+sum_(j=5)^(N-1) f_j+T(s_N).

The initial fee includes only final inversions whose needed right
neighbors have appeared. The terminal fee includes the last two final
inversions and respects the absent right boundary. Thus there is no
unpaid boundary error or double count.

The certificate assigns four integer potentials h_p(s), p=0,1,2,3, with
p the current prefix length modulo4. It satisfies all61 local edges and
all25 boundary patterns:

    f <= 1+h_p(s)-h_(p+1 mod4)(t),
    I(s)+h_1(s) <= 0,
    T(s)-h_p(s) <= 5-c_p,
    (c_0,c_1,c_2,c_3)=(1,2,1,1).

The displayed table is the complete certificate; its values are integers,
with no unknown future maximum or solver quantity in the definition.

| Pattern | h0 | h1 | h2 | h3 | comparison h |
|---|---:|---:|---:|---:|---:|
| 01234 | 0 | 0 | -1 | -1 | 0 |
| 01243 | 0 | -2 | -3 | -1 | -1 |
| 01324 | 0 | 0 | -1 | -2 | 0 |
| 01423 | -3 | -2 | -2 | -3 | -1 |
| 01342 | -2 | -2 | -3 | -3 | -1 |
| 01432 | -2 | -2 | -3 | -3 | -1 |
| 02134 | -2 | -1 | -1 | -1 | -1 |
| 02143 | -2 | -2 | -3 | -1 | -1 |
| 03124 | -3 | -3 | -2 | -2 | -1 |
| 02314 | -2 | -1 | -1 | -2 | 0 |
| 02413 | -3 | -2 | -2 | -3 | -1 |
| 03214 | -3 | -2 | -1 | -2 | -1 |
| 10234 | 0 | -1 | -1 | 0 | 0 |
| 10243 | 0 | -1 | -3 | 0 | 0 |
| 10324 | 0 | -1 | -1 | -2 | 0 |
| 10423 | -3 | -2 | -2 | -3 | -1 |
| 10342 | -2 | -2 | -3 | -3 | -1 |
| 10432 | -1 | -2 | -3 | -4 | -2 |
| 20134 | -1 | -2 | -2 | -1 | 0 |
| 20143 | -1 | -2 | -2 | -1 | 0 |
| 12034 | -2 | -2 | -1 | -1 | -1 |
| 12043 | -2 | -2 | -1 | -1 | -1 |
| 13024 | -3 | -3 | -2 | -2 | -1 |
| 21034 | -1 | -2 | -1 | -1 | 0 |
| 21043 | -1 | -2 | -3 | 0 | 0 |

Summing the edge inequalities gives

    W <= I(s_5)+(N-5)+h_1(s_5)-h_(N mod4)(s_N)+T(s_N)
       <= N-c_(N mod4).

Only real inputs need define paths in this local graph. The upper proof
does not claim that every graph path is globally realizable; even if a
path overapproximation admits extra combinations, the verified inequalities
still cover every actual input. Attainment is separately proved on an
explicit actual family, not inferred from a cycle or LP circulation.

## Exact comparison transfer with records

Gap2 input chains are increasing lists with disjoint adjacent inversions.
Their only nonroot prefix-minimum record can occur at the second token,
and does so iff the first gap2 edge is inverted. The gap1 input y is an
adjacent-matching permutation; its only possible nonroot record is at
position1, iff y_0>y_1. Thus the combined exact record correction is

    R = 1{x_0>x_2}+1{x_1>x_3}+1{y_0>y_1},
    C = W+(N-2)+(N-1)-R = W+2N-3-R.

All three indicators are determined by the first five-key pattern. The
last column h(s) of the table obeys

    f <= 1+h(s)-h(t),
    I(s)-R(s)+h(s) <= 0,
    T(s)-h(s) <= 2.

The same exact fee decomposition then gives W-R<=N-3, so C<=3N-6.
For N=4, all12 anchored permutations are checked directly, establishing
the stated boundary values Wmax3,Cmax6. The finite local inequalities
cover every N>=5 by the analytic telescoping argument, not by extrapolating
the enumerated maxima.

## One original input attaining both maxima

Take v=(-3,-1,1,3), and raw distinct keys X_i=i+v_((i+r) mod4). Choose
r=2,1,3,3 according as N mod4=0,1,2,3, then rank-compress the finite keys.
Every such input is4-sorted, and3-sorted because 3+v_(a+3)-v_a equals
9 or1. The four key residues modulo4 are distinct, so no ties arise.

Inversions at distance2 occur exactly in two residue classes modulo4;
gap2 swaps them disjointly. Direct residue/boundary count gives

| N mod4 | W2 | W1 | total record R |
|---|---:|---:|---:|
| 0 | N/2 | N/2-1 | 2 |
| 1 | (N-1)/2 | (N-3)/2 | 1 |
| 2 | (N-2)/2 | N/2 | 2 |
| 3 | (N-1)/2 | (N-1)/2 | 2 |

For N>=4 these attain W=N-c and C=3N-6. They are fixed by the anchor
prefix, so the attainment uses one honest original input and both actual
passes. No stagewise maximizers have been combined.

At general d, allocate a consecutive disjoint rank interval to each
residue class, place the corresponding length-L_r optimal input in its
slots, and execute the actual global2d/d passes. They do not cross classes.
The classes' costs add on this single global source, proving the scaled
maxima simultaneously, including unequal class lengths.

## Evidence and remaining obligation

The independent verifier imports no LP/search module. It checks25 patterns,
all61 six-key patterns,305 exact edge inequalities,175 boundary inequalities,
all69899 anchored states at lengths4,...,14,69987 exact fee decompositions,
and140224 literal insertion-pass cost checks. Explicit sources are checked
through N4096;112 scaled cases cover d1,...,16 and unequal class lengths.
The general all-length theorem is established by the local identities and
the finite integer certificate plus analytic attainment formula.

This is a concrete block-stitching mechanism without factorial growth in
N. It also confirms that the two stages' leading cost can be simultaneously
saturated: the conditional moves have leading coefficient1, comparisons3.
It does not create a sub-Pratt all-scale schedule. In this domain both
passes already meet the old all-input matching criterion, whose descending
closure strategy has a Pratt-order mandatory-budget barrier. To advance
the full goal, the method must handle nonmatching transitions and growing
anchor geometry without enumerating a rapidly growing local state alphabet,
and must pay the route into that geometry on the same input.

The separate finite low-order-law search tested five additional words:
N7 (6,5,4,3,2,1), (4,5,3,2,1), (5,2,3,1) and N8 (5,3,2,1),
(7,5,3,2,1). Exact feasible primal costs12,10,13,14,14 matched true maxima
diagnostically; no new relaxation gap was found. These matches alone do
not establish exact relaxation uppers. They remain unregistered experiments.
