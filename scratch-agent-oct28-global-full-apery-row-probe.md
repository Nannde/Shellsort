# Full-prefix Apéry rows and a conditional constant-fee bulk lemma

2026-10-28. Investigation of the concrete fixed-R2,rho7 target

    W_row <=C N(m+B^c),

with absolute constants. No proof or counterexample to that target is
established here. AR's one-low-digit lower does not refute this additive
target; the probe below uses the ENTIRE H-residue semigroup instead.

## FA1. A genuine full-prefix source, not a substituted intermediate row

Take B=2^t,H=B^m, current unit c=1 and lambda=7-B. At actual older
physical depth a>=1 use the canonical true modulus 2^aH and unit
lambda^a modulo that modulus. Include every old place B^j<H, at its
actual gap

    G_(a,j)=2^aH+(lambda^a B^j mod 2^aH).

All old places B^j>=H and all anchors have zero H-residue. Let S contain
the complete old family and H. Dijkstra computes its exact Apéry cost

    A(r)=min{s in S:s==r modulo H}.

The original affine-periodic array X(i)=i+A(-i modulo H) holds EVERY
true older generator: A(r)<=G+A(r-G) is exactly the required old-order
inequality. Thus its real earlier prefix and current H-anchor are inert.
Each case includes depths through h+3, where H=2^h, and certifies
max A<2^(h+4)H. Every omitted older physical gap is larger than that
maximum and cannot improve any Apéry value. No old frame is omitted
merely because the current target is convenient.

The checker next executes ALL current offsets H+B^j, descending j,
on this ONE evolving source. It counts every entry inversion, including
carried ORIGINAL-index raw ties, and uses the exact real destination
i+g(R_i-L_i). It verifies destination bijectivity, zero mean raw-height
change, zero original-index flux and the actual acquired g-order at each
pass. It never refreshes the source at a lower digit.

The finite ordinary interpretation uses a sufficiently long restriction
of this one original, original-index tie refinement and one rank-
standardization. Its earlier requests remain inert. Bounded periodic
height gives the usual common-bulk endpoint realization of the actual
current complete passes. The JSON reports exact per-period integer
move counts; it does not assert an unexecuted finite worst-case bound.

## FA2. Completed exact probes

Twenty-four cases cover B=8,...,256 and true periods through 2^21.
The C++ program and JSON are
`scratch-agent-oct28-global-full-apery-row-probe.cpp` and
`scratch-agent-oct28-global-full-apery-row-probe-audit.json`.

Selected actual per-key current-pass fees, from highest digit to lowest:

| B | m | Entire row | Actual per-digit fees |
|---:|---:|---:|---|
| 8 | 7 | 17.3550 | 2.3472,2.4271,2.5063,2.5124,2.5151,2.5138,2.5330 |
| 16 | 5 | 13.0497 | 2.6452,2.4759,2.4175,2.4850,3.0261 |
| 32 | 4 | 10.8167 | 3.1772,2.2782,2.5523,2.8090 |
| 64 | 3 | 11.2728 | 3.9017,3.1387,4.2324 |
| 128 | 3 | 15.7489 | 6.0461,4.7302,4.9725 |
| 256 | 2 | 14.7818 | 8.6332,6.1486 |

All completed checks exit zero. The small-B deeper rows have roughly
constant middle-digit traffic, while the larger-B cases do not have
enough digits to separate a possible O(log B) boundary tail from bulk.
These observations are compatible with the proposed additive target;
they neither prove it nor establish its negation on arbitrary inputs.

## FA3. An exact conditional bulk bound without a variance shortcut

The following lemma explains one concrete gate an upper proof could use.
It is NOT a claim that arbitrary full-prefix images satisfy its premise.

Before a current j-pass, j>=1, suppose the actual affine-H-periodic
height F is independent of ALL lower j encoded full digits. Suppose all
true old orders remain held and the actual higher current offsets have
already executed. Put g=H+(c B^j modH), with arbitrary odd unit c.

The true old same-place generator G and the held current farther target
g_far give coordinate +7 (in units B^j) at height-drop budget

    P=G+g_far=7g-C H, C>=2.                    FA1

This is the actual RP parent identity, retaining both physical prices.
For coordinate -1 use the old generator at place j-1: its shift is
7B^(j-1)-B^j. Choose the lower digit's no-wrap phase, which exists when
B>7. Because F is independent of ALL lower j digits, that lower-phase
change has no effect on F. The actual old order therefore supplies
coordinate -1 at budget

    Q=G_(1,j-1)<4H.                            FA2

Both inequalities hold pointwise at every encoded higher state.
For an actual g-runner partner at distance ell=7q+r:

* If r=0, repeated FA1 gives height drop at most qP<ell*g, so there is
  NO inversion.
* If 1<=r<=6, write ell=7(q+1)-(7-r). Repeated FA1--2 give height drop
  at most (q+1)P+(7-r)Q. For an inversion this must exceed ell*g, hence

    (q+1)C H <(7-r)(g+Q)<36H.

Since C>=2, q<=16 and ell<=118. Thus every actual entry inversion has
runner distance at most118, and the real complete pass pays

    W_j<=118N,  C_j<=119N.                     FA3

No Gaussian-to-fee implication is used. This is an actual inversion
cutoff under a specific pointwise conditional premise.

Fresh certificate checks are in
`scratch-agent-oct28-global-conditional-bulk-certificate.py` and JSON.
They construct twelve NONTRIVIAL actual sources satisfying the premise,
with B=8,16,32, j=1 or2 and three odd units per geometry. The source
is an exact quotient Apéry potential: each true old gap contributes
every possible carry into the encoded higher quotient at its REAL
physical price; the actual acquired higher targets are also included.
The omitted-depth cutoff is checked against the resulting height range.
The target passes have positive fees from0.59375 to2.671875 per key,
and maximal inverted runner distances3 through16, all below118.
There are82752 exact entry-partner checks, all passing.

A literal once-ranked N=262144,B=8,H=512,j=1,c=285 original executes
all56 real prior/higher requests from a vacuous top boundary with ZERO
moves, then the actual target pass. It pays447003 actual target shifts,
11191819 comparisons and10745816 scans over this entire tested history.
The exact quotient predictor matches raw values AND carried original
identities at131072 common-bulk target endpoints. All checks exit zero.
This verifies the conditional fee lemma on actual ordinary keys;
the unrestricted lower-phase premise is not inferred from those tests.

## FA4. The exact missing premise

For a general height F, the old lower generator simultaneously changes
the lower phase by +7 and the higher coordinate by -1. It does NOT
give FA2 at the same conditional profile. Replacing F by its conditional
mean uses Jensen in the wrong direction for an upper on inversion fees.
The phase variation must be transferred or charged through the actual
history. HT shows that deleting it with one cheap global low-bit Kendall
projection is not available.

There is a related conditional face identity for periodic fields: summing
the retained old-lower inequality over a full lower digit produces an
averaged high-coordinate difference plus a boundary face of relative
size7/B. This may suggest a bulk/tail decomposition, but it supplies no
actual inversion fee bound by itself. On arbitrary nonperiodic ordinary
inputs the real old gap also changes a macro-runner coordinate; dropping
that coordinate would be an unpaid periodic projection.

Thus the requested N(m+B^c) bound remains OPEN. The useful concrete
conclusion here is FA3 and its exact missing phase-independence premise,
together with a faithful full-prefix probe which does not amplify AR
by summing independently maximizing digits.
