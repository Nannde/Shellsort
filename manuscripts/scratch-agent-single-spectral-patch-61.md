# One spectral anchor grafted onto a conductor bridge: actual upper and obstruction

Date: 2026-10-10. Independent research scratch. Shared main laboratory unchanged.

The positive obligation is still an O(D log D)-cost legal prefix producing
section 108's relaxed footrule entry. This note finds a concrete mixed
spectral/arithmetic architecture with a stronger certified actual upper
than pure Hibbard, and locates an actual-orbit obstruction that survives
even if the spectral block's cost were improved. The results are not a
claim of a new classical Shellsort complexity order.

Put L=ceil(log_2 D). Use the section 108 parameters t,m with
`t 2^t<=L`, maximal t, and m=2^t. Let p0 be the smallest Hibbard gap
strictly greater than `3m/2`. Then

    p0=2m-1 (for m>=4),  3m/2 < p0 < 2m,
    p0=Theta(L/log L).

Let M be a sufficiently large odd prime, with

    2p0 < M <= D/5.

Choose the deterministic Report 74 expander seed P_M, namely

    P_M={M} union {M+a,2M-a:a in B_M},
    |P_M|=1+2 ceil(16 log M)=O(log M),
    P_M subset [M,2M),
    F_D^*(P_M)<3DM.

Define E_(D,M) as the strictly decreasing, deduplicated union of

    all legal Hibbard gaps at least p0,
    P_M.

After E_(D,M), append section 108's digit block Q_m and its dyadic tail.
All stitching is legal: the minimum early gap is p0>3m/2; all spectral
gaps lie above p0. Duplicate gaps may be deleted because preservation
makes a repeat pass a zero-move pass. Overall pass count is O(log D).

## 1. Exact combined actual-cost upper

### Theorem 1 (single spectral patch plus Hibbard bridge)

Uniformly over the above parameters and every input,

    M_(early) = O(D^2 log M/M + D sqrt M),              (1)
    C_(full) = O(D^2 log M/M + D sqrt M + D L).         (2)

The early prefix output meets the section 108 relaxed entry radius.

#### Cost above and inside the spectral band

For every gap h,

    kappa_h <= sum_{k>=1,kh<D}(D-kh) <= D^2/(2h).      (3)

All passes until P_M has finished have h>=M. The Hibbard reciprocals
in that range sum to O(1/M), so their total moves are O(D^2/M).
The O(log M) spectral gaps each cost at most D^2/(2M). Thus the
whole pre-anchor portion, including the full spectral block, costs

    O(D^2 log M/M).                                  (4)

This remains a per-pass capacity upper, not an actual lower or a claim
that every spectral pass pays that much on the same input.

#### Cost after the spectral anchor

After the gap M has completed, preservation and Report 74 give
`F<=3DM` for every output. Footrule is nonincreasing, so every later
Hibbard gap h<M obeys

    kappa_h <= 2F/h <= 6DM/h.                         (5)

Its earlier Hibbard gaps include a=2h+1 and b=4h+3. Because M<=D/5,
these generators are legal for large D; they are in the retained word.
Their conductor is 8h^2+4h, giving the second independent upper

    kappa_h <= D(8h+3).                              (6)

Therefore the useful combined estimate is

    kappa_h <= min{6DM/h, D(8h+3), D^2/(2h)}.         (7)

Sum (6) for h<=sqrt M and (5) for h>sqrt M. Hibbard gaps and their
reciprocals have geometric sums, so the total is O(D sqrt M).
The additive O(D log D) portion from (6) is absorbed: in this regime
there are O(log M) later gaps, and log M=O(sqrt M).

#### Footrule entry and finishing

At the end, both p0 and 2p0+1 have completed. Their gcd is one and
conductor is 2p0(p0-1); their genus is p0(p0-1). Hence the final
semigroup has genus at most p0(p0-1)<4m^2, and section 98 yields

    F_entry < 4D m^2.                               (8)

The digit block then costs at most
`2(t+1)F_entry/m < 8D(t+1)m = O(DL)`, and the certified dyadic tail
also costs O(DL). Its comparisons overhead is O(D log L); all earlier
passes add O(DL) comparisons overhead. This proves (1)--(2) and the
relaxed-radius statement.

### Corollary 1.1 (a tight upper at a concrete balanced scale)

Use Bertrand's postulate to select a prime M within a fixed factor of

    (D log D)^(2/3).

For sufficiently large D it meets 2p0<M<=D/5. Then (2) gives

    C_full = O(D^(4/3)(log D)^(1/3)).                 (9)

Section 2 below supplies a matching actual moves lower for this chosen
scale, so the explicit family has worst moves and comparisons

    Theta(D^(4/3)(log D)^(1/3)).                      (10)

This application combines already proved spectral softness and the
classical Hibbard conductor bridge. It is not presented as a new best
known Shellsort bound; classical schedules already have stronger known
upper orders. Its use here is to establish what this particular
single-anchor mixed certificate genuinely buys.

## 2. Latent fine-scale constraints have an exact visibility cutoff

### Lemma 2 (large-gap invisibility to the lower Hibbard witness)

Suppose M/p0^2 tends to infinity. The same early prefix E_(D,M) has a
single legitimate input with

    M_(early) >= c D sqrt M                           (11)

for an absolute c>0. This remains true if P_M is replaced or augmented
by **any** set of gaps all at least M, regardless of their number,
phases, spectral properties, or the cost of executing them.

#### Proof

Choose p as the largest Hibbard gap at most sqrt(M/2). For large D,

    p=Theta(sqrt M),
    p>p0,
    B=p^2<M,
    B<=D.

The section 97 lower witness uses a block of length B, with a state
fixed by the earlier Hibbard prefix and target Green cost

    Gamma_p(S;B)>=p^3/4096.

Every new spectral/large gap is at least M>B, so it creates **no edge
inside that block**. Its phase cannot change the block's local position
poset. Take floor(D/B) copies of the block witness, assign increasing
contiguous rank bands to successive physical blocks, and fill the
remainder with the largest ranks in sorted order.

Every earlier Hibbard pass is a no-op: within each block its state is
prefix-fixed; pairs crossing physical blocks have increasing rank bands.
Every additional gap at least M is also a no-op: it never connects two
positions in one block, and all its cross-block pairs are sorted.
Thus the same actual input survives **all** earlier passes unchanged.

At target p, the within-block inversions contribute at least

    floor(D/p^2) p^3/4096 >= Dp/8192 = Omega(D sqrt M).

Inter-block pairs are sorted and cannot erase this lower. QED.

This argument is about a concrete actual orbit, not merely a failure of
the upper certificate. It pinpoints why top-anchor residue phases cannot
repair the unchanged Hibbard bridge: the protected physical blocks are
shorter than every anchor gap.

### Corollary 2.1 (M=D/log D does not complete the positive route)

For M=Theta(D/L), even a hypothetical proof that the entire spectral
anchor costs only O(DL) would leave the later actual lower

    Omega(D sqrt(D/L)) = Omega(D^(3/2)/sqrt L).

The first-anchor block's genuine worst cost may be better than (4);
that issue remains open in this note. Improving it alone cannot make
this unchanged Hibbard bridge near-linear.

### Corollary 2.2 (one patch fails at every scale, even if its cost is free)

Uniformly for 2p0<M<=D/5, the full patched family has worst moves at
least Omega(D^(5/4)). To see this, split into two scale ranges.

If M<=sqrt D/8, choose the largest Hibbard p<=sqrt D. For sufficiently
large D, p>2M. All P_M gaps are below p, so none has executed before
that target. Its prefix is exactly pure Hibbard and section 97 gives
Omega(D^(3/2)) moves.

If M>sqrt D/8, then M/p0^2 tends to infinity uniformly; Lemma 2 gives
Omega(D sqrt M)>=c' D^(5/4).

Thus placing one band of spectral connectors higher leaves a protected
lower hard window; placing it lower lets the original sqrt-D hard window
occur before the anchor. This is a two-window actual-orbit obstruction,
not the already known complete soft-flag pass-count argument.

## 3. What optimizing the scalar upper proves, and what it does not

The cost expression certified here is

    U(M)=D^2 log M/M+D sqrt M+DL.

For M between D^(1/2) and D/5, log M=Theta(log D), and minimizing
`D^2 log D/M+D sqrt M` yields
`M=Theta((D log D)^(2/3))` and `U_min=Theta(D^(4/3)(log D)^(1/3))`.
For smaller M, the capacity term is larger than that minimum. This is
the optimum of this **certified upper expression**, not an assertion
that the actual spectral-band cost always attains its capacity sum.

The distinction matters. The actual no-go is (11) and Corollary 2.2;
these do not use the capacity term as a lower. The balanced family has
matching actual lower because its D sqrt M term already matches U(M).

Using a prior large-gap-sorted state can sometimes reduce capacity
cost via conductor or an already proved footrule bound. Equation (7)
implements exactly that strategy: it combines an earlier spectral
softness certificate with the local Hibbard conductor rather than
using universal D^2/h throughout. The new obstacle is that the minimum
of these two bounds peaks at h=Theta(sqrt M), and that peak corresponds
to a genuine input fixed by all earlier added large gaps.

## 4. Remaining positive requirement

A further correlated connector family must enter the protected physical
blocks at the dangerous descendant scale, before its Hibbard target,
and it must change their local prefix poset/routing enough to eliminate
the section 97 witness. Reusing only gaps above the old M cannot do so,
even if their residues form an arbitrarily good spectral graph.

This need not mean establishing F=O(Dh) at every scale: section 112
already rules out that full flag under the O(log D) comparison budget.
A viable redesign would need some weaker local exclusion / nonlinear
rank-allocation constraint at the dangerous windows, with an actual
aggregate move certificate. No such redesign is proved here.

The results do not constitute a general Shellsort lower. They apply to
one spectral band grafted onto an otherwise unchanged Hibbard bridge,
and identify both the achievable mixed upper and its precise cost floor.

