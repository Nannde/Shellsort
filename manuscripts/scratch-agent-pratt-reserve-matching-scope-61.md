# Actual Pratt matching capacity and an obstruction to isolated run reserves

2026-10-10. Independent proof and finite audit; shared main unchanged.
The upper below does not rule out a constant-fraction realization of the
static inventory. The run-quotient counter obstructs one concrete shared
reserve construction, not every dynamic rank tree.

## Actual matching capacity, including all cutoff bands

Let H(u) be the full descending Pratt birth gap for endpoint u<B.
Let n_h=|A_h intersect [1,B)|. For q>h smooth, the intersections of A_h
with q-residue chains are contiguous runs; write their lengths L_{h,q,r}.
Define the static edge inventory and the active-run count

    E_B = sum_{h,q>h,r} (L_{h,q,r}-1)_+,
    R_B = sum_{h,q>h,r} 1_{L_{h,q,r}>=2}.

These use the actual finite cutoff. For every birth-compatible input,
the band is autonomous until its birth pass. The current birth pass
has no internal gap-h pairs. Before every earlier gap q, previous 2q
and 3q orders hold (or the absent parent is >=B and has no valid edge).
Consequently all target-chain inversions have distance exactly q, and
two adjacent target edges cannot both be inverted. The input inversions
within a static run of length L are a matching, of size at most floor(L/2).
Complete insertion cost is exactly this inversion count. Thus

    protected cost = sum_h W_h(pi_h)
       <= sum_{h,q>h,r} floor(L_{h,q,r}/2)
       <= E_B/2+R_B/2.                              (C1)

This applies to actual restricted trajectories, not independent random
initial endpoint ranks. It holds after arbitrary earlier routing because
it uses orders preserved by complete gap-sort.

## A summable affine bound on the correction

For one pure-power band A_{p^a}, let ell be the opposite prime and q0
the least ell-power >p^a. Allow any upper cutoff X. Its q0-runs remain
contiguous after cutoff. For a base run of length L, the larger gaps
q0*ell^k split it into ell^k phase chains. The number of chains of length
at least 2 is exactly

    min(ell^k,(L-ell^k)_+).

Summing over k, this is at most ell L/(ell-1). Therefore the total
active-run count for all pure opposite-prime gaps obeys

    R_pure(X) <= [ell/(ell-1)] |A_{p^a} intersect [1,X)|.  (C2)

For a general h=2^A3^D, eligible q split into the disjoint sectors
v2(q)<A,v3(q)>D and v2(q)>A,v3(q)<D. In a sector with d=gcd(h,q),
iterate the exact affine recursion through d to decompose A_h into d
translated copies of d*A_{h/d}. Their truncation cutoffs differ, but their
masses sum exactly to n_h. The reduced band is pure-power and reduced
gaps run over its pure opposite-prime powers. Applying (C2) separately
at each of the A binary sectors and D ternary sectors yields

    R_h(B) <= n_h[(3/2)A+2D].                       (C3)

There is no replacement of the translated cutoffs by a common cutoff.
Every endpoint has exactly one birth, and h<=u<B. Since A+D<=log2 B,

    R_B <= 2(B-1)log2 B.

Hence independently optimized band maxima, which can be simultaneously
embedded by the birth-band theorem, satisfy

    sum_h max_pi W_h(pi)
      <= E_B/2+(B-1)log2 B.                         (C4)

Combining the proved static E_B=Theta(B log B log log B),

    limsup_{B->infinity} [sum_h max W_h]/E_B <= 1/2.  (C5)

This is an actual realizability ceiling. It neither proves a positive
constant-fraction lower nor rules one out; in particular it does not
change the Theta order of the hypothetical realization.

## A4 completion fails before birth, even though its max attains E4

The full band A4={4,10,13,19} has only the earlier internal gaps 9,6,
with two edges each. Its exact maximum restricted cost is 4, equal to
its static inventory. But on its increasing physical support, ranks

    (2,0,3,1) --gap9,0 moves--> (2,0,3,1)
               --gap6,2 moves--> (0,2,1,3).

The birth gap 4 has no internal pair. Therefore this restricted prefix
has not completed the whole band before birth. In the actual global
trajectory the band is autonomous through the birth-pass input. During
the actual birth pass it mixes with old ranks, so this example does not
claim that the band remains unsorted forever afterward. It disproves
using prebirth occupation autonomy alone to assert a completed reserve
window for an arbitrary child split.

For A8={8,17,20,26,29,35,38,47}, brute force over all 8! initial internal
orders gives max W8=12, versus E8=16. Static edges cannot all be paid,
but this finite ratio is not extrapolated to an asymptotic lower.

## A growing two-cycle prevents full-prebirth isolation of the runs

A proposed full-prebirth reserve bridge assigns each q*-run a separate
contiguous rank range and keeps each run's membership fixed throughout
the prebirth trajectory, including both named cross-run passes below.
This construction already fails on A16, and the failure scales. It does
not exclude a shorter window that completes at q*=27 before gap18.

A16 contains 16,34,61,97. Set q*=27. The runs with residues 7 and 16
contain respectively {34,61} and {16,43,70,97}. Earlier internal gaps
include the cross-run edges

    61 --gap36--> 97 : residue 7 -> residue 16,
    16 --gap18--> 34 : residue 16 -> residue 7.       (C6)

If the two runs are disjoint contiguous rank bands and their occupation
is frozen through both passes, gap36 requires every rank in run7 to be
lower than every rank in run16. Gap18 requires the reverse ordering.
Both cannot hold. This is a quotient two-cycle among the desired source
channels, not merely a crossing of independently optimized low masks.

For every d=2^k, the zero branches of the affine recursion put d*A16
inside A_{16d}. Take q*=27d. The corresponding edges 61d->97d of gap36d
and 16d->34d of gap18d lie in opposite q*-residue channels and have
exactly the same contradiction. A cutoff B>97d includes all four
endpoints and all selected gaps; complete A_{16d} fits in a larger
finite cutoff. Thus the obstruction is a growing actual-band family.

The contradiction assumes the proposed channels are full fixed
contiguous rank bands, and that both protection windows extend through
the named passes. It does not exclude partial-channel windows, moving
supports, retree, or an assignment with actual crossing swaps that
pays the disruption. A matching lower for static E cannot require every run to remain isolated
through the entire prebirth word. Short protected windows completing
before a conflicting edge, or routing-aware moving channels, remain
possible; the two-cycle does not exclude them.

## Partial affine branch exchange is not a geometry-preserving relabel

In A8, the binary affine residue branches are the even and odd endpoints.
On reflected physical support in a B=48 block, their position sets are

    even endpoint branch: {9,21,27,39},
    odd endpoint branch:  {0,12,18,30}.

Give the even branch low ranks 0,1,2,3 in physical order and the odd
branch high ranks 4,5,6,7 in physical order. The initial sparse rank word
on support {0,9,12,18,21,27,30,39} is (4,0,5,6,1,2,7,3).
The first touch is gap27; only two pairs swap. The low rank band moves
to {0,9,12,21}, whose gaps are 9,3,9, instead of its original 12,6,12.
It is not a translation of the old affine child support. A child may
remain on the parent birth band, but a fixed logical digit support does
not survive this first ancestor touch. Its subsequent reserve must use
actual updated support and arrival geometry.

## Verification

The independent verifier reconstructs finite birth sets by semigroup DP,
checks q-run contiguity and the matching capacity, verifies (C3) with
all real truncations from the chosen B values, checks actual deterministic
restricted trajectories and their embedding in full birth-compatible
inputs, exhausts A3,A4,A6,A8 orders, and audits the quotient two-cycle
and partial branch exchange. No probability 1/2 assumption at a later
comparator is used, and finite optimization is not treated as asymptotic.

Successful audit: 72 exact cutoffs, 216 actual birth-compatible trajectories,
2,919 full Pratt passes, 41,072 exact internal-order optimizations, nine
scaled quotient two-cycles, and the completion/partial-exchange counters.
The A4 counter was also embedded and checked at the actual global birth-pass
input of a B=20 birth-compatible trajectory.

