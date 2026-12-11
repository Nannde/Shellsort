# Poonen sparse-interval sources: an obstruction to direct nesting and a payable flag

2026-10-10. Independent proof note; shared manuscript unchanged. This
addresses the remaining log-log gap and moves/comparisons separation,
not the already excluded near-linear worst-comparison target.

## What Lemma 18 and Section 10 actually supply

All citations in this note are to the supplied extraction
`tmp/pdfs/poonen-1993-extracted-61.txt`, PDF pages 13--16.
Lemma 18: for a_1>=r^(9r), 2<=ell<=a_1^(1+1/r)/2, and N>=ell,
there is an a_i-ordered list, also h-ordered for every h>=ell,
with at least c N ell/r^2 ordinary inversions, c=2^(-17).
Its construction repeats an ell-bit Frobenius subpattern in physical
blocks, raising all entries by 10 between successive blocks.

Section 10 chooses one interval [beta,beta_next) with r increments,
ell=ceil(beta_next). Every selected increment >=beta fixes the input,
so all successful swaps have gap g<beta. Proposition 5 gives ordinary
inversion decrease <2g per swap, hence

    moves >= c N ell/(2 beta r^2).                    (P1)

This is an initial-inversion reserve paid over a whole tail. It is not
a target-pass Green charge and does not identify distinct swaps for
different choices of beta. The r^-2 density loss and the r^(9r)
applicability condition remain separate analytical obstacles even if
multiple reserves could be combined.

## Proposition 1: a quantitative source incompatibility

Suppose one common distinct-rank input retains the physical block
barrier used by a fine Lemma-18 construction: it is partitioned into
consecutive physical blocks of size at most ell_min, and every rank
in an earlier block is smaller than every rank in a later block.
Then its entire ordinary inversion inventory is at most

    Inv(x) <= sum_blocks binom(|block|,2)
           <= N(ell_min-1)/2.                       (P2)

Therefore it cannot simultaneously supply the coarse Lemma-18 reserve
c N ell_coarse/r_coarse^2 when

    ell_coarse > 2^16 r_coarse^2 (ell_min-1).         (P3)

Proof: cross-block pairs are ordered; count all pairs in each block.
This applies to arbitrary refinements inside the fine pattern's equal
values and inside its rank bands. It is an actual source incompatibility,
not merely a mismatch of independently optimized low masks.

Even without the literal fine block barrier, if one keeps the fine
lemma's stronger property of being h-ordered for *all* h>=ell_min,
then every inversion has physical span <ell_min, and

    Inv(x) <= sum_{d=1}^{ell_min-1} (N-d)
           <= N(ell_min-1).                         (P4)

This makes the coarse reserve impossible once
ell_coarse>2^17 r_coarse^2(ell_min-1). Shellsort preserves every previous
h-order, so this universal long-gap protection persists during the
actual orbit. It cannot be dismissed as an expensive-entry issue.

The proposition does not say that selected-gap fixed images admit no
multiscale witness. A new construction can discard the artificial
all-h>=ell protection and/or the fine physical block barrier. Neither
property is necessary just to satisfy the selected schedule prefix.
The proposition identifies exactly which properties cannot be retained
unchanged while superimposing arbitrarily separated Poonen reserves.

## Proposition 2: disjoint copies pay a mass-weighted maximum

A safe alternative places interval-j witnesses in disjoint consecutive
physical blocks with increasing disjoint rank ranges. They are autonomous
under every gap-sort: cross-block comparisons are ordered, and each
block undergoes the restricted trajectory of the same whole gap word.
Let N_j be the total lengths allocated to interval j, and let

    A_j = c ell_j/(2 beta_j r_j^2)

be its per-position lower certificate from (P1). Then the sum supplied
by this direct-sum construction is sum_j N_j A_j, with sum_j N_j<=N.
Consequently

    sum_j N_j A_j <= N max_j A_j.                   (P5)

This is an upper bound on the numerical lower certificate supplied by
this construction, not an upper bound on actual Shellsort cost. It
shows that simply distributing physical space among intervals cannot
turn (P1) into N sum_j A_j. Remainders and minimum legal block lengths
only reduce the available certificate. To accumulate full N mass at
several scales, positions must be reused through a protected laminar
rank structure, rather than consumed by disjoint spatial copies.

## Proposition 3: a multiwindow binary-reserve flag that really adds

Fix one actual distinct-rank input and its actual complete gap-sort
trajectory. Fix a binary tree on its ordered ranks; every node B is a
contiguous rank interval and its two children are consecutive subintervals.
For selected internal nodes u, specify a window of complete passes
[s_u,t_u], and let q_u be the largest gap used in that window. More generally,
q_u may be any proved upper bound on the gaps of successful swaps
across this node's child split; no-op passes need not enlarge it.
Assume:

* During its window, no successful swap has exactly one endpoint rank
  in B_u. Thus the physical support P_u of B_u is constant in the window.
* At the window entry, the low-child/high-child binary word on P_u has
  J_u high-before-low ordinary inversions.
* At the window exit, that binary word is completely sorted on P_u.

Then, on this one actual trajectory,

    total moves >= sum_u J_u/q_u.                  (P6)

The windows may overlap and nodes may be nested. No independence,
input maximization, or expectation is used in (P6).

Proof: on the fixed physical support, a swap inside one child changes
no binary labels. A high-low swap across the two children removes
exactly the number of B_u positions in (i,j], where its physical gap
is g=j-i. This is at most g<=q_u. Every inversion J_u must be exhausted
before exit; thus at least J_u/q_u swaps across this node's child split
occur in its window. Each such successful swap has rank-tree LCA=u.
A swap has one unique LCA, so the node payments are disjoint even when
windows overlap. This proves (P6).

If P_u is an arithmetic progression of mesh d_u, the same proof yields

    total moves >= sum_u d_u J_u/q_u,               (P7)

since the exact binary decrease is g/d_u. Internal swaps automatically
have g divisible by d_u. Formula (P7) is the concrete flag condition
for applying logical-index Frobenius patterns on nonunit supports;
relabeling an arbitrary sparse support as consecutive indices is unsafe.

## Making the hypotheses static and checkable

No-outside-swaps can be certified by two global numerical thresholds,
at the lower and upper boundaries of B_u, whose initial low masks are
q-sorted for every pass through t_u. Threshold projection commutes with
gap-sort, so both masks remain fixed and B_u remains on P_u.
The entry J_u can likewise be read from its initial binary word if the
global threshold between the two children is sorted for every pass
before s_u. Those passes preserve this mask and both parent boundaries.
For arithmetic-progression support, a complete pass of gap d_u inside
the window sorts the whole B_u subsequence, proving the exit condition.
All these conditions refer to the same globally nested numerical cuts
and one initial rank assignment.

This supplies a usable sufficient condition, but not a construction of
such flags for arbitrary schedules. In particular a node's initial
inversion reserve may not be charged unless it is exhausted while its
parent boundaries are protected. Merely having every source mask be an
initial prefix ideal at some separately selected scale does not suffice.
A later ancestor swap can move node tokens across other node tokens and
change their inversion inventory without being charged to the node.

For example, from ranks (1,2,0), the inverted gap-2 swap gives (0,2,1).
The rank band {1,2} acquires one inversion despite having none initially.
Conversely (2,1,0) becomes (0,1,2) under the inverted gap-2 swap; its
{1,2}-band inversion disappears through an outside-band swap.
For the complete word (2,1) on (2,1,0), unprotected multiwindow addition
already fails numerically: root split {0}|{1,2} has J=2, the child split
{1}|{2} has J=1, q_max=2 for both, so their claimed reserve sum would be
3/2, while the actual total is only one successful swap. This is why
fixed parent boundaries are required in (P6)--(P7).

## Proposition 4: the Lemma-18 binary sources improve the constant

For the same sparse interval and hypotheses used in Section 10, standard
Shellsort insertion moves satisfy the strengthened bound

    moves >= 2^(-17) N ell/(beta r^2).               (P8)

This doubles the direct inversion-drop lower (P1); it does not remove
any logarithmic loss.

Proof: refine each equal-valued pattern group into distinct increasing
physical-order ranks, retaining the increasing rank offset between
physical ell-blocks. This yields a distinct-rank permutation preserving
all initially required a_i-orders and every h-order for h>=ell.
The blocks are autonomous for the entire trajectory. In each full
block, the binary pattern supplies at least 2^(-16)ell^2/r^2 inversions
across the low/high group split. That binary projection is unchanged
by every selected increment >=beta, by the same order-preservation
argument as Poonen's Lemma 1. All its successful crossing swaps have
gap <beta. The final sorted output exhausts its binary reserve.
Apply (P6) to the disjoint block nodes, with q_u=beta. There are
floor(N/ell)>=N/(2ell) full blocks, proving (P8).

The improvement uses the binary source, whose crossing inversion count
falls by at most g per swap, instead of all ordinary rank inversions,
whose decrease can approach 2g. It applies to standard complete gap sorts
(and to the stated Shellsort-type model when its passes preserve orders
and its operations are ordinary compare-exchanges at the specified gap).
It is a source-specific improvement, not a better general inversion-drop
bound for distinct-rank swaps. The finite example (2,1,0)->(0,1,2)
at gap 2 decreases ordinary inversions by 3 but any one binary threshold
by at most 2, illustrating the distinction.

## The interface's exact current scope

Chronological Green/first-violation packing certifies selected target
chain inversions at protected cuts. Poonen's reserve is different: an
ordinary inversion inventory spread across many target chains and
paid over the entire short-gap suffix. It can be inserted into a
laminar shared-input theorem via (P6)/(P7), provided protection and
completion windows are proved. Initial cut nesting alone supplies
neither completion nor a private payer for each scale.

The fine-copy obstruction (P2)--(P4), the mass bound (P5), and the
multiwindow flag (P6)--(P7) are concrete analytic conclusions. They do
not close the universal log-log gap. A successful upgrade must produce
one rank flag with large summed protected reserves, without the fine
all-large-gaps barrier, and prove their completion before ancestor
routing begins. It must also address the r^-2 Frobenius-density loss
and/or the r^(9r) threshold if those remain in its local input lemmas.


## Verification

The independent verifier verify_agent_poonen_reserve_flags_61.py checks
actual elementary insertion exchanges, full rank-tree binary reserves,
all protected windows, the local exact binary inversion decrease,
mesh-strengthened summation, block capacity, the unprotected counter,
and an explicit gcd branch of the Lemma-18 binary construction with
hypotheses a_1>=r^(9r) satisfied. Finite audits verify the algebra and
scope conditions; no asymptotic pattern is inferred from numerical data.

Successful audit: 3,838 actual rank-tree trajectories, 20,657 protected
reserve windows, 496 fine block capacity checks, 396 applicable Lemma-18
gcd-branch constructions, and the explicit unprotected-window counterexample.

