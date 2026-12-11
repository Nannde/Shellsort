# Arbitrary-N actual band histories have a retained-residue window budget

2026-10-16. Root alone, continuing455 toward actual block stitching
and comparison transfer. New not Lean-verified. Reuses387's paid
long-span barrier/fixed-role full-insertion reduction,455's sorted
residue reflection potential, and397/409's covered complete-block
potential with real external losses and matching rebates. Classical
conditional expectation, finite partition and monotone-order arguments
are not claimed as new. This is an ALL-N conditional band theorem,
not a final optimal Shellsort matching result.

## The actual entrance and its paid provenance

Let N>=2H,1<=q<=H. The ordinary distinct-key entry x genuinely holds
gapq and every inversion has physical span<2H. A preceding actual
word can establish this by completing q and every gap>=2H; all its
fees remain part of the algorithm. The theorem does not bound that
acquisition or replace it by a uniform retained-image distribution.

Execute every band gapg=H,...,2H-1 once in a uniform GLOBAL order.
The array can be arbitrarily long and g-chains can contain many keys.
387 proves, at every real full-pass checkpoint and microstep:

- the span barrier persists;
- each complete g-insertion pass swaps exactly its entry inverted
  pairs(i,i+g), which form a physical matching;
- all successful band edges lie in one fixed INITIAL inverse graph;
- its source positions only decrease, its sink positions only increase,
  and no position has both roles; unused sites never move.

This identifies actual successful shifts, while every additional
comparison remains paid. It does not truncate the insertion chains.

For analysis pad to M=H ceil(N/H) sites with larger increasing keys.
The q-order and span barrier remain true. No added key ever moves,
so actual moves and original-position histories agree exactly with
the N-site execution. Added failed comparisons are not charged to the
original array: we use its actual N-g scans in the comparison transfer.

## Fixed H-cells partition every possible success into two types

Partition the padded array into B=M/H contiguous cells of lengthH.
A band edge of span[H,2H) either joins cellb tocellb+1 orcellb+2.
There is no within-cell edge and no edge across three or more cells.
We will pay ALL successful edges exactly once by these two types.
The potentials can share physical sites, but their internal fees
partition actual swaps; no independent maximizers or random words
are added.

For adjacent cells b,b+1, every available edge is the usual triangular
macro relationi<=j in their two local index sets. On their fixed
q-residue lists use the trimmed equal-width sorted blocks and reflection
energiesF_ab from455. LetA_b be the sum for that two-cell window.
The actual full q-order guarantees sorted side lists at each complete
pass checkpoint, even if H is not divisible byq.

For cellsb,b+2, use only the fixed global SOURCE sitesU_b in the first
cell and fixed global SINK sitesV_b in the second. Any missing physical
edge across these sets has span>=2H, so is numerically ordered by the
true span barrier. Every cross inversion is therefore an available
band edge: this is409's genuine local inversion-cover premise.
Define the complete-block energy

    C_b(x)=sum_(p,j) 1_{L_p>R_j}/max(p,j),              (1)

where the current actual values inU_b are sorted decreasing and those
inV_b increasing. The sets stay fixed even as keys enter or leave.
Let

    Psi(x)=sum_adjacent_windows A_b(x)+sum_far_windows C_b(x). (2)

There are no cofinite assumptions or endpoint rank resets.

## A new robustness lemma handles windows whose roles disagree

One subtlety prevents simply quoting455 on overlapping windows.
A right endpoint of one window can be a global SOURCE and therefore
decrease through an external swap; a left endpoint can be a global
SINK and increase. Those are the opposite directions from the local
left-min/right-max convention. The actual fixed roles supply exactly
the extra information needed, rather than permitting a free monotonicity
claim.

For equal-width sorted-side reflection energyF, a cross-order change
betweenL_i andR_j, when those two ranks become adjacent in the merge
word, changes F by the weight

    f_(j-i)-f_(j-i-1).

It is zero wheni>j because both heights are negative. Thus a coordinate
may change in EITHER direction without affectingF through crossings
that involve ONLY unavailable pairsi>j. In particular:

    a locally left coordinate with NO available inverse in its row,
    or a locally right coordinate with NO available inverse in its
    column, can move in the wrong direction without increasing F,
    provided that row/column stays ordered throughout the interpolation.

Here that proviso is actual. A global SINK has no outgoing band
inversion initially or later; a global SOURCE has no incoming band
inversion initially or later. Therefore every opposite-role row or
column of every adjacent triangular window is permanently ordered.

For a real color, analytically execute only the internal swaps of one
sorted residue block first. That matching is precisely its own local
diagonal when the color belongs to it; otherwise it does nothing.
This intermediate pair of side lists is sorted by the old sorted-half
reflection fact. The real final lists are also sorted by complete
q-order preservation. Internal and external SUCCESSFUL swaps have
disjoint endpoints, by387. Moving between intermediate and final
lists keeps the permanently ordered opposite-role rows/columns
ordered: the constraints are linear inequalities, so coordinatewise
linear interpolation preserves them and the side sort orders.

Every merge-order crossing in the ordinary monotone direction decreases
F by455's nonnegative Green weight. A wrong-direction crossing can
only be at an unavailable pair and has zero weight. Resolving simultaneous
ties by a limiting generic interpolation gives the same finite rank
word endpoint result. Consequently, for EVERY real full pass,

    D_adj,d = sum_adjacent_residue_blocks
                    [F(after own internal swaps)-F(actual final)] >=0. (3)

This is robust to keys entering/leaving windows and to opposite-role
external updates. It is not an assertion that every arbitrary update
is monotone. The forever-inactive available row/column is essential.

## Far windows retain real matching rebates and external exports

In a fixed far block(U_b,V_b), internal successful swaps of one color
are a matching. Execute them first analytically, then the disjoint
external successful swaps. All block left values are global sources
and only decrease; all block right values are global sinks and only
increase. The completePhi energy(1) is monotone under those real
external updates, by its sorted-order-statistic definition.

Let B_far,d be397's nonnegative internal matching rebate: the combined
internal energy drop minus the sum of drops from doing each internal
swap separately from the SAME prestate. LetX_far,d be the further
nonnegative energy decrease from actual external updates, after the
internal matching. These are real same-history quantities, not
independently resampled local protocols. 409 gives the exact colored
conditional budget for its internal fee,C_b and B_far+X_far.

Because the current complete inversions are all available and unprocessed,
the complete single-edge Bellman sums precisely over the true remaining
global colors. Initially ordered missing long edges stay ordered.
No graph-completion fictitious fee is added.

## ONE global clock gives an exact entire-band identity

Set

    D_d=D_adj,d+B_far,d+X_far,d >=0.                    (4)

For each adjacent block, its own local Bellman identity from455 remains
valid with processed own colors removed: those internal edges are
permanently ordered and contribute0. Equation(3) accounts for its
ALL real external updates. For each far block use the complete-cover
Bellman with its actual rebate and external drop.

Sum both kinds of blocks over the SAME true remaining GLOBAL color
listR, using ONE denominator|R|. Their internal fees together count
every actual successful shift exactly once, because every band edge
joins adjacent or distance-two cells. Therefore

    E[fee_d+Psi(x_next)-Psi(x)+D_d | actual prefix]=0.   (5)

Equivalently W_t+Psi(x_t)+sum_exposed D_d is a martingale. At FULL
band completion every available band edge is ordered; the retained
long edges already are. All adjacent reflection blocks and all far
complete-inversion blocks consequently have zero terminal energy.
Thus on ONE ordinary actual input,

    E_WORD W_band + E_WORD sum_actual_events D_d=Psi(x_entry). (6)

The value Psi has an independent finite entry upper below. This is
not a cost identity with an unbounded oracle future value in place
of the missing estimate. No independence between windows, residues,
ranks or stages is assumed.

## The entry budget is linear in N for fixed retained q

455 givesA_b<=2H(q-1) on each adjacent two-cell window. There are
B-1 such windows, so

    sum_b A_b <=2(M-H)(q-1)<=2N(q-1).                 (7)

Each nonempty far block has C_b<|U_b|+|V_b|. A global source belongs
toU_b for at most ONE far window, and a global sink belongs toV_b
for at most ONE. The roles are disjoint, and padded dummy sites are
never roles. Hence

    sum_b(|U_b|+|V_b|)<=N,
    sum_b C_b<=N.                                      (8)

The more precise bound records the actual far endpoint countN_far:

    Psi_entry<=2(M-H)(q-1)+N_far <=(2q-1)N,
    E_WORD W_band <=Psi_entry <=(2q-1)N.               (9)

Forq=1 the array is already sorted andPsi=W=0. Forq=2 this gives
an ALL-N band mean upper3N with the real completed-long-span entrance,
extending455's two-half class without assuming every insertion chain
has length2. It is an upper, not claimed sharp or attained.

The harmonic general-role bound387 remains valid as an independent
alternative; one may take the smaller of its bound and(9). The new
bound is useful when a SMALL retained q was actually acquired. It
does not establish an input-independent cheap prefix for arbitrary
original inputs or a q-independent linear upper whenq grows.

The actual numeric rank-by-physical-edge matrix from449/451 still has
wordwise squared norm2W here: every successful physical edge occurs
once and contributes+1 at the high endpoint rank and-1 at the low.
Thus its shared-WORD isometry gives the additional arbitrary-N joint
bound

    staticRootTrace+E jointInnovation
       =2EW<=2Psi_entry<=2(2q-1)N.                     (9a)

All ranks use the SAME full-array history. This extends the joint
energy interface through real long insertion chains under the stated
barrier; it does not justify independent threshold or window maxima.

## Actual comparisons and the whole-prefix transfer

Report30's standard per-pass comparison transfer applies to the real
N-site insertion execution, including unequal and long chains:

    C_g<=W_g+(N-g).

All H band gaps are legal sinceN>=2H, so conditional on the actual
paid entry,

    E C_band <=Psi_entry+sum_(g=H)^(2H-1)(N-g)
              =Psi_entry+HN-H(3H-1)/2.                (10)

Nothing is charged using the padded M-site scan count. The prefix
cost remains its actual W_prefix,C_prefix. If the next band's law
is sampled independently of the earlier word/input, conditional
expectation gives the legitimate SAME-input whole-history bounds

    E W_(prefix,band)<=E W_prefix+E Psi(actual entry),
    E C_(prefix,band)<=E C_prefix+E Psi(actual entry)
                       +HN-H(3H-1)/2.                 (11)

This closes an arbitrary-N block-stitching/comparison-transfer obligation
for this CONDITIONAL random-full-band interface. It does not close
the unrestricted objective's all-N optimal schedule construction.
The dense band scan can still dominate quadratically; random-WORD
moves do not imply uniform-original-INPUT expected TOTAL time or
one deterministic schedule good for ALL inputs.

## Implementation and independent verification

`scratch_root_full_history_residue_window_budget.py` is pure/no writes.
The model checks actual q-order and the full span barrier, constructs
the real initial source/sink roles, and adds only truly inert high
padding. Its energy is the fixed adjacent reflection plus far complete
Phi. Events compute the exact initial-inversion matching, separate
internal own swaps from real external updates, and retain both far
matching rebates and external losses. Conditional sums use the true
remaining global gap list. Active omitted colors, lost roles, new band
inversions, missing span/q premises and resource limits are explicitly
rejected or UNKNOWN; no unsupported cost upper is returned at limits.

The independent verifier runs ordinary gapped insertion on the ORIGINAL
N-site array, logs successful shifts and comparisons, and compares
every full-pass checkpoint with the padded fixed-role model. For
small windows it computes reflection prices by independently enumerating
literal local insertion words rather than calling the closed formula.
It separately computes far completePhi and matching rebates from the
actual endpoint values. Old long passes and the q-prefix are actually
executed with all costs retained. It checks nonmultiple lengths,
many cells, long insertion chains and opposite-role endpoint updates.

Final audit:873 ALL small ordinary q-sorted/span-held entrances;894
actual entry cases/5188 SAME-input whole-band histories;885 exact
expected move-plus-dissipation identities and885 ALL-N joint static/
innovation budgets/5188 whole numeric rank-edge matrix norm checks;
15530 ONE-global-remaining
conditional budgets;15804 actual long-chain fixed-role pass checks,
including15674 nonmultiple-length padding projections and5888 passes
with insertion chains longer than2;184704 independently priced own/
external reflection windows and3414 far covered/rebate blocks;4058
real opposite-orientation inactive endpoint updates;21 fully paid
prefix+band transfers and28 growing many-cell2-sorted histories;
2 entry-premise rejections/1 active-omitted-color rejection/2 UNKNOWN
without cost or energy,1 current-history-domain rejection/2 invalid
model rejections. All final checks passed. No earlier frozen
verifier/audit was modified or run mutating. New not Lean-verified.

## Remaining research gate

The fixed-window argument shows the two-half reflection interface
can survive actual whole-array feedback and pay comparison transfer
under a genuinely acquired barrier. The unresolved factor is still
growingq and its acquisition: either prove substantial cumulative
actual loss, find a better joint residue potential, or use a different
paid schedule architecture. Static morphology alone does not prove
that loss. The initial sparse-interaction direction motivated this
turn but was not promoted into an unproved cumulative bound.

Original matching worst moves/comparisons over ALL legal schedules,
all-divisor/rank-residue congestion, deterministic ALL-input word
selection, complete optimal all-N construction, and secondary
uniform-original-INPUT expected TOTAL NlogN remain OPEN/ACTIVE.
The audited Poonen comparison lower/Pratt upper and independent
move-only question are unchanged. This conditional interface is
concrete progress, not a replacement definition of the final goal.
