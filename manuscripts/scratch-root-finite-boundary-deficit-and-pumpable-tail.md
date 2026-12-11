# Exact finite-boundary deficits: a full sorting tail whose density no finite input attains

2026-10-16. Root alone, continuing457's optimized retained-image tail
exit. New not Lean-verified. Reuses430's exact actual rank graph,
439's real periodic-cycle interpretation,442's finite upper/density
relation and443's record acquisition bound. Nonnegative reduced-cost
shortest paths, product automata and pumping a real cycle are classical;
no priority claim. The new interface retains the ACTUAL finite input
endpoint and decides finite density attainment, with ordinary-array
witnesses. It does not solve the growing-image price or original
optimal Shellsort complexity.

## Why an optimized tail needs its finite endpoint

457's scan barrier depended on a dense terminal architecture. Replacing
that terminal by an optimized suffix is allowed, but then432/441's
conditional minimax problem retains the original unknown difficulty.
It is not valid to treat a small block's observed worst density as
the whole long-array price. Here even the strong entrance “ALL gaps
at leastq are held” does not make that exact compression true.

There are two different finite questions: whether a SPECIFIC length
hasB_Q(N)/N equal to the spectral price, and whether ANY finite positive
length does. The second can also fail. A small-period affine source
does not imply that its ordinary finite restriction attains the same
density: completing the actual bottom/top rank boundaries costs a
nonzero deficit. The construction below measures exactly that deficit.

## A general exact boundary lower-potential certificate

Fix a cofinite retained classS and a whole fixed suffixQ. Use430's
normalized rank-count graphG, retained modulusq, source vertexs and
finite terminalt_r for array lengthsN congruentr moduloq. Edges are
REAL adjacent-numeric-rank transitions with actual smaller-endpoint
whole-Q move feew_e. A path of lengthN froms tot_(N modq) corresponds
to an ordinary retained input; conversely every such input gives a
path. This is the actual finite-capacity constraint, not an arbitrary
graph walk chosen separately at each algorithm stage.

Let the exact maximum cycle mean be rho=u/v and let integerH be a
certified all-edge potential from430. Define nonnegative reduced costs

    a_e=u+H(head e)-H(tail e)-v w_e >=0.                (1)

On EVERY real finite pathgamma, telescoping gives

    rho N-W_Q(x_gamma)
       =[sum_gamma a_e-H(t_r)+H(s)]/v.                (2)

All sums concern the SAME whole suffix and original numeric rank path.
Changing the gaugeH changes neither side nor the terminal-adjusted
minima below.

Letd_+(z) be the minimum reduced cost of a NONEMPTY path froms toz.
The nonempty condition matters whenz=s: the empty walk cannot stand
for a positive ordinary input length. Compute it by a product state
(vertex,hasTakenEdge) and standard nonnegative shortest paths. Define

    delta_r=[d_+(t_r)-H(t_r)+H(s)]/v.                  (3)

Every path tot_r automatically has length congruentr moduloq: raw
rank-count sums increase by1 and normalization subtracts multiplesq.
Thus(3) is EXACTLY

    delta_r=min_(N>=1,N=r modq) [rho N-B_Q(N)],
    B_Q(N)<=rho N-delta_(N modq) for EVERYN>=1.         (4)

The minimum is attained by a real ordinary finite input, constructed
from the shortest path. It is nonnegative: repeating any finite input
in consecutive ordered rank blocks retainsS and adds its whole-word
moves exactly432; the resulting density cannot exceedrho. This is
also442's upperB_Q(N)<=rhoN.

Consequently

    SOME finite ordinary input attains move densityrho
      IFF min_r delta_r=0.                            (5)

This is a finite decision for an exact fixed retained graph; no bound
on the original growing-parameter optimum follows just by running it.

The returned distance labels are independently checkable. For every
edgez->z', d_+(z')<=d_+(z)+a_e, and for every first edge froms,
d_+(head)<=a_e. These inequalities telescope on any nonempty path to
prove its lower bound. An explicit path at each terminal attains that
label. We do not trust shortest-path output values without these
all-edge and actual-path checks.

## Actual pumpable sources preserve every ordinary finite boundary

Take one certified REAL tight cycleGamma of lengthp, so all its
reduced costs are0 and its total move feerhop is an integer. Its
length is a multiple ofq. Augment the graph with length modulop,
hasTakenEdge, and hasVisitedAVertexOfGamma. Shortest paths in this
finite product yield, for each phasea modulo p, an ordinary finite
pathgamma_a whose lengthn_a congruenta and which visitsGamma.

At the visited vertex insert any numbert of copies of the SAME real
cycle, rotated to start there. This is still one consecutive legal
rank path froms to the correct FINITE terminal. It gives an ordinary
input on lengthn_a+tp, with

    W_Q(x_(a,t))=rho(n_a+tp)-epsilon_a.                (6)

All retained orders hold. Numerical labels are assigned directly at
the real rank-event sitesr+q*counts_r; the final terminal ensures they
fill exactly0,...,N-1. This does not replace a finite pass by an
unbounded affine output or paste independent bad stage inputs.

Usuallyepsilon_a>=delta_(a modq). The tool does NOT assert equality
for every graph or that one critical component gives every finite
optimum. If equality holds for every phase, the global bound(4) and
these real lower witnesses DO prove the exact affine formula at all
lengths beyond the explicitly returned bases. Other critical cycles
or phase refinements may be needed otherwise.

## Strong-cutoff example: all gaps>=6 held, complete suffixQ=(4,1)

LetS={6,7,8,...}, generated by6,...,11. There are192 exact normalized
rank states and672 real rank edges. The checked all-edge dual plus
a tight6-edge cycle give

    rho_(S,(4,1))=11/6.                               (7)

The suffix contains gap1 and sorts EVERY ordinary input in the
entrance class. At tinyN omit its vacuous gaps>=N to keep every
actual schedule gap legal; their insertion costs were0 already.

Independent nonempty distance labels give the EXACT terminal deficits

| N mod6 | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| delta_r | 1 | 11/6 | 2/3 | 5/2 | 4/3 | 13/6 |
| shortest global witness length | 6 | 1 | 8 | 3 | 4 | 5 |
| pumpable base length | 6 | 7 | 8 | 9 | 10 | 11 |

The scaled terminal potentials are allH(t_r)=H(s)=0 and their
nonempty shortest reduced costs are6,11,4,15,8,13. Thus every
positive-length finite path has a strictly positive terminal deficit:

    B_Q(N)<=11N/6-2/3 <11N/6 for EVERYN>=1.             (8)

This is NOT just a failure to attainrho atN=6 or12. NO finite ordinary
input, at ANY length, attainsrho as its cost per input key.

The six pumpable base paths have lengths6,...,11 and EXACTLY the
corresponding globaldelta values. Inserting the true tight6-cycle
proves the lower at everyN>=6. Independent ordinary enumeration
checks the few smaller lengths. The resulting exact ALL-N maximum is

    B_Q(N)=11N/6-delta_(N mod6), N>=1,N!=2,
    B_Q(2)=1.                                        (9)

Every expression in(9) is an integer at its stated residue. This is
an all-size dual/path proof, not an extrapolation of a finite recurrence.
For example B_Q(6)=10,B_Q(8)=14,B_Q(12)=21, while the spectral
values at those lengths are11,44/3,22 respectively.

A raw affine spatial witness has primitive period6 and one window
(3,-2,6,5,2,1), withX_(i+6)=X_i+6. Its actual infinite(4,1) pass
density is11/6, consistent with439. Its finite ordinary restriction
must retain the positive boundary correction; it is not a finite
ordinary6-key block with11 moves. The new pump paths give legal
finite inputs directly and never use that invalid replacement.

## Exact error of EVERY finite-window maximum-density surrogate

For a finite window capL, define

    beta_L=max_(1<=N<=L) B_Q(N)/N.

For every finiteL, beta_L<11/6. More precisely forL>=8 let
n_L=6 floor((L-2)/6)+2, the largest admissible length congruent2.
Then(9) gives the exact expression

    beta_L=11/6-2/(3n_L).                             (10)

For each residue, its positive deficit is fixed and its ratio is
largest at the largest length in that residue. Comparing the six
entries of the table shows residue2 wins for n_L>=8; the smallest
case has a tie at length12. TinyL<8 are checked directly from(9).

In particular the maximum density from EVERY ordinary input of
EVERY length at most2q=12 is7/4, still below11/6 by1/12. Enlarging
to any other fixed finite cap never makes the surrogate EXACT.
The missed value isTheta(1/L), with an explicit sign and constant.
Thus strong retained cutoff, short actual gaps and a small primitive
period do not justify deleting the finite-boundary term from a
uniform spectral or tail-regeneration certificate.

This does not contradict442/443's uniform additive-error windows.
Those already retain hole-mass error and become accurate as lengths
grow. Nor does this small fixed example estimate the still unknown
optimal price over ALL suffixes or images with growingq. Its role
is to reject an exact finite-block substitution and provide a general
method for keeping the missing endpoint energy.

## Actual prefix and comparison transfer stay on the same input

Any preceding wordP whose gaps belong toS fixes EVERY ordinary
source just constructed. Its successful moves are0 and its actual
comparisons are sum_(g inP)(N-g)_+. In particular the retained
generators6,...,11 can be executed as a genuinely completed prefix,
with all legal scans paid. The final(4,1) suffix really sorts the
same array; there is no independently attained acquisition maximum.

For comparisons do NOT feed the capped absolute-record graph into
the move-only shortest-path interface: its finite terminal depends
on absolute prefix level, not only length moduloq. The implementation
explicitly rejects that different model. A correct simple transfer
uses443's actual record bound instead.

Initially4 has first retained return2*4=8. After its true acquisition,
the first retained multiple of1 is4. Hence the complete(4,1) record
sum is at most8+4=12 on EVERY actual retained entry. Therefore

    W_Q(x)+2N-12<=C_Q(x)<=W_Q(x)+2N,
    B_W,Q(N)+2N-12<=B_C,Q(N)<=B_W,Q(N)+2N.             (11)

Thus the comparison leading price is23/6, but no exact finite maximum
comparison formula is asserted here. On a prefix-fixed source the
whole completed word also has the lower

    C_(P,Q)>=Scan_P+B_W,Q(N)+2N-12                     (12)

by selecting the SAME ordinary move-maximizing suffix source. All
prefix costs and finite endpoint deficits stay visible. These fixed-
image prices are not unrestricted Shellsort optima or INPUT averages.

## Reproducible implementation and independent certificate audit

`scratch_root_finite_boundary_deficit.py` has no writes. It provides:

- `finite_boundary_deficits`: exact nonempty shortest-distance labels,
  all residue-classdelta minima, ordinary paths, and finite-density
  attainment decision for a certified move graph;
- `pumpable_boundary_witnesses`: actual cycle-phase/visited product
  distances and complete ordinary boundary paths;
- `rank_path_ordinary_input` and `pumped_ordinary_source`: concrete
  distinct-rank arrays with retained orders and exact whole-Q fees;
- the certified special ALL-N formula(9) and finite-window law(10).

Explicit graph/output limits return UNKNOWN without deficits, prices
or source arrays. Invalid all-edge potentials and comparison-boundary
graphs are rejected. These are finite research oracles, potentially
exponential through the underlying retained rank graph, not efficient
new sorting algorithms.

`scratch-root-finite-boundary-deficit-certificate.json` stores the
ENTIRE192-state graph, exact all-edge cycle dual, nonempty lower
distance labels, all product labels, and the ordinary boundary/pump
paths. Independent checks validate every inequality and each actual
witness, not just a claimed optimum printed by a solver.

The independent reference for finite maxima uses raw PHYSICAL LOW
subsets with the rule “all sites<=z-6 must already be LOW”, builds
one compatible numeric rank path, and computes its marked fees by
literal ternary gapped insertion. It does not use normalized rank
automaton transitions, maxplus powers or the closed(9) formula to
optimize the input. Complete ordinary small-input enumeration checks
that separate raw DP too.

Final audit:7 retained graphs;1187 all-edge nonempty lower-potential
checks and1187 literal numeric smaller-rank edge fees;26 ordinary
global deficit witnesses;3461 complete pump-product distance edge
inequalities;276 truly paid prefix/pumped-whole-suffix histories;
11793 ALL tiny strong-cutoff ordinary inputs/8 independent finite
maxima;31710 independent raw physical ideal states/109521 rank edges,
48 finite lengths checked against(9);24 larger ordinary extremal
arrays across all residues;1000 exact finite-window gap checks;
18 hugeN integer calibrations;4 UNKNOWN-without-answer/2 distinct
invalid-model/dual rejections;11822 actual record-cutoff and completed
prefix comparison transfers, including5 literal affine finite restrictions.
All passed. No old frozen verifier/audit
was modified or run mutating. New not Lean-verified.

An UNREGISTERED exploratory test first compared a SPECIFIC length2q
withrho, then the maximum over ALL lengths<=2q. These are different
questions. It found the strong-cutoff6/(4,1) example used above.
An exploratory print incorrectly called cycleLength/q a spatial
period; the actual439 cycle-to-spatial construction gives period and
primitive period6 here. No such incorrect period label is in the
registered theorem or certificate. All exploratory processes finished.

The main next gate is still a uniform actual whole-prefix/whole-tail
budget when the retained class grows, or a new global joint occupation
estimate. Exact fixed-image boundary certification makes such proposed
bounds checkable; it cannot supply their missing asymptotic size by
itself. Original ALL-schedules matching, rank-residue/all-divisor
congestion, optimal all-N construction and secondary uniform-original-
INPUT expected TOTALNlogN remain OPEN/ACTIVE. Audited Poonen lower,
Pratt upper and independent move-only optimum are unchanged.
