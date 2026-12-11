# Every rank-separable uniform envelope costs Omega(H log H)

2026-10-14. Root alone. All-size methodological barrier extending393.
Not Lean-verified. This is not a whole-input Omega(H log H) lower bound.

## Translate the active graph; add only truly isolated low sinks

Fix m>=1,H>=m²+1 and0<=k<=H−1−m². Translate393's source coordinates
to k,...,k+m−1 and sink coordinates to k+m,k+2m,...,k+m².
Their colors are still m(j+1)−i, each of1,...,m² exactly once.
The right coordinates0,...,k−1 are isolated from EVERY active source,
since each is smaller than every source coordinate. Fill these k right
slots with low ranks, instead of393's high dummy ranks.

A literal distinct-key realization is:

- active left: ranks H+k,...,H+k+m−1, with marker a=H+k at source k;
- active right: ranks H−m+k,...,H+k−1;
- all H−m dummy left slots: ranks0,...,H−m−1;
- the k isolated right slots: ranks H−m,...,H−m+k−1;
- remaining right slots: ranks H+k+m,...,2H−1.

Each set is assigned once in increasing coordinate order. All ranks
0,...,2H−1 appear once. Dummy left keys lie below all active and
isolated right keys; high dummy right keys lie above all active keys.
An isolated low right key has no gate to an active left slot, even
after a swap: coordinates are fixed and active keys remain active.
Thus ALL dummy and isolated keys are numerically inert forever.
Only the translated active complete graph moves, with exactly the
same uniform random-edge restriction as393.

Consequently the marker at rank a=H+k has E alpha=(1+h_m)/2, while
the SAME ordinary whole input has E W=2m−h_m. This holds uniformly
for every k in the stated range; no eligible background is frozen.

## Reflect to the lower half of the rank range

Map position r to2H−1−r and numeric value v to2H−1−v. A macro gate
Li,Rj maps to L_(H−1−j),R_(H−1−i), preserving color j−i, every
successful numerical comparison, and the full actual move count
under the SAME word. The marker's alpha and beta are exchanged.
The original balanced complete matching always sends a left marker
to the right, so alpha−beta=1 for each word. Therefore the reflected
input at rank a'=H−1−k has E alpha=(h_m−1)/2 and E W=2m−h_m.
This is positive and unbounded with m, although it is zero at m=1.

At fixed H, this constructs separate attaining inputs for EVERY rank

    m²<=a<=H−1:       E alpha_a=(h_m−1)/2,
    H<=a<=2H−1−m²:    E alpha_a=(h_m+1)/2.

These inputs generally DIFFER with a. They are not checkpoints of
one input execution and cannot be added as simultaneous cost.

## The exact quantifier barrier

Let

    U_H(a)=sup_(ordinary inputs x) E_WORD alpha_a(x).

There are H−m² ranks in each interval above, so the valid statement is

    sum_(a=0)^(2H−1) U_H(a) >= (H−m²) h_m.

For EVERY H>=3 choose m=floor(sqrt((H−1)/2)). Then m²< H/2, and
as H tends to infinity the right side is Omega(H log H). Therefore
ANY family of individually valid uniform per-rank upper bounds u_H(a)
must have sum_a u_H(a)>=Omega(H log H). Merely making a per-rank
constant depend on the GLOBAL numeric rank cannot restore a linear
sum. A putative global-rank-distance envelope that summed to O(H)
is disproved, even if it allowed a logarithmic central peak.

The order of quantifiers is essential:

    sum_a sup_x E alpha_a(x) >= Omega(H log H),

NOT

    sup_x sum_a E alpha_a(x) >= Omega(H log H).

Indeed EACH displayed witness input has whole expected cost2m−h_m,
only O(sqrt H) in the chosen scaling. The general maximum over inputs
may still be linear in H; this proof neither establishes nor rejects
that claim. It proves that a successful linear analysis must retain
some SAME-input dependence among ranks, a joint potential, or another
nonseparable amortization.

One geometric implication is that global pool imbalance a−H from391
can be arbitrarily large while the active balanced matching law and
its logarithmic marker credit stay unchanged. Truly isolated sinks
inflate the global imbalance without reducing local competition.
Any prospective rank/deficiency potential must resolve active geometry
or keep that distinction through its amortization.

## Verification and next scope

The verifier directly constructs ordinary translated inputs and their
reflections, checks every rank once, every dummy numeric ordering,
and every active color multiplicity. It compares full standard
insertion macro histories to the SAME restricted active word,
including marker routes, larger/smaller credits and whole costs.
392's frozen DP is used only as a separate exact algorithm crosscheck.
No frozen verifier or mutating driver is rerun.

Completed audit:73 ordinary translated geometry cases;1752 same-word
numeric translated/reflected histories;106 exact translated/reflected
DP checks;86 exhaustively covered rank instances;38 complete small
color words;998 integer all-H parameter checks. These checks support
the implementation; the all-size barrier follows from the explicit
numeric isolation, translation, reflection and quantifier calculation.

This rules out a METHOD, not the main or secondary final conjecture.
WORD expectation remains distinct from uniform-INPUT average total
time; all full macro words have H(H+1)/2 key comparisons. Continue
with joint rank-path amortization, retaining391 background depletion
and392 exact threshold coupling. Main/secondary goals remain ACTIVE.
