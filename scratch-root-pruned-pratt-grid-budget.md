# A whole-word consequence of the existing 3/4 cubic certificate

This note combines OLD UC6 with a standard two-base product-grid schedule.
It is not a new logarithmic-order upper or a novelty claim about these gaps.
It answers the concrete follow-up to the single-exchange probe: a systematic
deletion can improve a fully paid upper certificate across all scales.

For every N>=2 execute all gaps 4^a 3^b<N in descending numerical order,
once each; for N<=1 use the empty word. This deletes precisely the gaps
2^a 3^b having odd a from descending Pratt. The final gap1 sorts all inputs.
Before every actual g-pass, 3g and4g have been executed or are vacuous.
Complete insertion preserves both inherited orders. No auxiliary prefix
or current-state reset is introduced.

Write N=qg+r, 0<=r<g. On each g-runner, the actual entry is both3- and
4-sorted. The OLD all-length cubic theorem UC6 therefore bounds that
runner's inversion count by floor(4l/3). Including the elementary pair cap,
define

    f(l)=min(l(l-1)/2, floor(4l/3)),
    U_N(g)=r f(q+1)+(g-r)f(q).

For EVERY original input on the ONE complete history,

    W_g<=U_N(g),  C_g<=N-g+U_N(g),  B_g=N-g.

Thus with P=number of retained gaps, B=sum_g(N-g), U=sum_g U_N(g),

    W<=U<=4NP/3,  C<=B+U,  TOTAL<=2B+2U.                 (PP1)

These are uniform bounds including unequal runners, comparisons ending at
roots, all prefix costs, and the real terminal pass. Individual per-pass
maxima need not be compatible: only upper bounds are being summed.

## Leading certificate and the objective tradeoff

For any fixed coprime A,B>=2, the lattice triangle count and geometric sums
give

    P_AB(N)=(ln N)^2/(2 ln A ln B)+O(ln N),
    sum_(g in G_AB) g=O(N ln N).

For completeness, sum over b<=ln N/ln B: each column contains
ln(N/B^b)/ln A+O(1) exponents; summing the arithmetic progression proves
the first formula. The sum of the A-powers in each column is O(N),
and there are O(ln N) columns, proving the second. Constants depend only
on the fixed bases. Consequently B=NP+O(N ln N).

For the3/4 grid, PP1 implies

    TOTAL <= [7/(6 ln2 ln3)] N(ln N)^2 +O(N ln N),
    C     <= [7/(12 ln2 ln3)]N(ln N)^2 +O(N ln N),
    W     <= [1/(3 ln2 ln3)] N(ln N)^2 +O(N ln N).

Descending Pratt's OLD matching certificates have coefficients respectively
3/(2 ln2 ln3), 3/(4 ln2 ln3), and1/(4 ln2 ln3). Therefore the comparison
and TOTAL UPPER CERTIFICATE coefficients improve by factor7/9; the move
upper coefficient becomes4/3 as large. Scans have half the leading term.
This is not a7/9 ratio of actual worst costs or pointwise domination:
comparing two upper bounds alone cannot establish either assertion.

Pointwise domination is in fact false already at N4: on the SAME input
(0,3,2,1), Pratt's word(3,2,1) has(W,C,B,TOTAL)=(1,6,6,13), whereas the
pruned word(3,1) has(3,7,4,14). At N3, input(2,1,0) has TOTAL7 versus8.
These literal witnesses are saved in the independent audit; they do not
negate the asymptotic upper-certificate improvement just proved.

The retained scans themselves are Theta(N log^2 N), so every input still
has comparisons and TOTAL of that order. This construction cannot close
the unrestricted optimum. The existing product-grid rectangle lower also
applies to its worst moves, but is not needed for PP1 and is not re-proved
here. The target remains a better logarithmic order, with arbitrary
non-grid schedules still in scope.

## Why simply increasing the consecutive bases does not improve this certificate

More generally the descending k^a(k+1)^b grid uses the OLD sharp local
coefficient (k^2-1)/6. The analogous TOTAL leading upper is

    F(k)=(k^2+5)/(6 ln k ln(k+1)).

Among integer k>=2 this certificate is minimized at k=3. For real k>=4,

    d ln F/dk =2k/(k^2+5)-1/(k ln k)-1/((k+1)ln(k+1))>0,

because the last two terms sum to at most2/(k ln k), and
k^2(ln k-1)>5 at k=4 and increases thereafter. This uses no numerical
logarithm approximation: ln4>4/3>21/16 follows from
ln2>2/3, for example by strict midpoint Jensen on its integral. The
remaining discrete comparisons
are F(3)<F(2) and F(3)<F(4); the first is exactly14<18, and the second
reduces to (k=3,4) 14 ln5<21 ln3, equivalently5^2<3^3.
Thus k=3 is optimal only for this stated upper-certificate family. This
is not optimality among product grids' actual costs or all Shellsort words.

Run python verify_root_pruned_pratt_grid.py. The independent literal audit
checks all permutations through N8, larger varied original inputs, actual
3g/4g premises, exact C=B+W-R, and the finite PP1 bill. Large arithmetic
rows check the exact support deletion and finite bounds up to N=2^256;
they are not executions on arrays of those sizes. The analytic argument
above supplies the all-N conclusion.

Sources reused: scratch-root-uniform-cubic-consecutive-potential.md (UC6);
scratch-root-oct28-product-grid-rectangle-extraction.md (separate lower).
The original unrestricted matching-asymptotic goal remains ACTIVE/OPEN.
