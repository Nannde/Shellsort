# Exact residue-atom feasibility with retained orders and real frozen background

2026-10-16. Root alone, continuing453 toward ALL-atom compatibility
with the actually retained prefix. New not Lean-verified. Additive
position-order closure, induced posets, linear extensions, gcd arithmetic
and monotone min/max preservation are classical; no priority claim.
Uses Reports01/03 preservation/additive image constraints and453's
literal macro atom restriction. No global matching or generic cost
upper is claimed. Rejected isolated sources do not exclude general
trajectories with active off-atom traffic.

## Entry class and the specific atom

Work first on N=2H. Let A be ANY finite set of positive retained gap
orders and S its positive additive closure, truncated below2H when
testing membership. S need not be cofinite or have gcd1. All A orders
are genuinely required at entry; old gaps>=2H are vacuous on this
array. The atom stride q>=1 is NOT assumed to be held, nor to divideH.

Choose0<=r<q and m>=1 with q(m-1)+r<H. The participants are

    L_u at physical position q*u,
    R_v at position H+q*v+r, 0<=u,v<m.

Their available macro comparisons have u<=v, local diagonal d=v-u
and real gapH+r+q*d. Require EVERY other available H-band edge,
i.e. every non-participant-pair edge of span>=H, to be initially
ordered. Such off-atom edges stay ordered forever because fixed
left values only decrease and right values only increase. No actual
off-atom move is deleted from the analysis: the entry assumption
makes each of those real gates a genuine no-op.

The question is exact and conditional: which relative numeric inputs
z on the2m participants can coexist with these frozen-background
orders AND the retained orders S? Extreme low/high dummy fill453
is sufficient without S but can fail after a real retained prefix.
That failure alone does not mean no other ordinary dummy fill exists.

## The full position poset and its exact induced participant order

Form a forward position DAG P by adding

1. every retained generator edge i->i+a for a inA, when it fits;
2. every off-atom available macro edge i->j, j-i>=H.

Reachability gives exactly the forced numerical comparisons. All
forward paths using retained edges alone have difference inS,
and every such difference has a retained-generator path. Define

    h_q=min{s in S : q does not divide s},

with infinity if no such s. If A is given as generators, this is just
the smallest generator not divisible byq: any nonmultiple sum must
contain a nonmultiple generator, no larger than the sum.

The restriction of P's reachability to participant positions is EXACTLY
the following comparisons:

    L_u < L_v and R_u < R_v   iff u<v and q(v-u) inS;

    L_u < R_v iff
       H+r+q(v-u) inS
       OR r+q(v-u)>=h_q.                                (1)

There are no R->L comparisons. All physical left sites precede all
right sites, regardless of the participants' relative numeric ranks.
The second condition in(1) is false whenh_q=infinity. It automatically
requires a nonnegative enough local offset; it is not an absolute
value or a symmetric residue-distance condition.

## Why the nonmultiple threshold is exact

A forward path inside either half uses only retained edges, proving
the same-half part of(1). A cross-side path can contain at most ONE
macro edge: two steps of length>=H do not fit inside2H sites. If it
contains no macro edge, its total difference belongs toS, proving
the first cross condition.

Otherwise write its retained displacement before/after the off-atom
macro edge as s_L,s_R inS union{0}. The macro edge can fit only if

    s_L+s_R <= c,   c=r+q(v-u).                          (2)

If both s_L and s_R are multiples ofq, its endpoints are participant
sites. Indeed (2),0<=r<q imply the shifted left index lies betweenu
andv, and the shifted right index lies between them as well. That
edge is an atom edge, excluded from the frozen-background edges ofP.
Therefore at least one displacement is a nonmultiple ofq, hence
s_L+s_R>=h_q. Every off-atom path forcesc>=h_q.

Conversely ifc>=h_q, first travel by the retained displacementh_q
from L_u to positionq*u+h_q. It lies in the left half since
q*u+h_q<=q*v+r<H. It is not a participant becauseh_q is not divisible
byq. Its direct edge toR_v has spanH+c-h_q>=H and is genuinely
off-atom. This constructs the required forward path. This proves
both directions of(1), including positive gcd, noncofinite S and
q not dividingH.

The threshold is a real ordered path involving a real background
gate. It is not a free comparison between two independently chosen
local models. It quantifies exactly how an old nonmultiple gap can
block an isolated atom even if no retained direct cross gap is present.

## Feasibility is necessary AND sufficient, with an ordinary input

Take ANY distinct-rank base input z on2m participant sites. There is
an ordinary full permutation x holdingA and all frozen off-atom orders,
with this participant relative order, IFF z respects every comparison
in(1).

Necessity is immediate from the forced position paths. For sufficiency
add a chain ordering the participant positions in increasing order
of their prescribed base numeric values. The augmented position graph
has no directed cycle: any old path between participants increases
their base order by the assumed consistency, as does every new chain
edge. A cycle using new edges would therefore strictly increase that
order around a loop; a cycle using only old edges is impossible
because old edges move forward in physical positions. A topological
ordering assigns every physical position one distinct rank0,...,2H-1.
It is the required ordinary numeric input.

On this input all off-atom gates stay genuinely inert throughout ANY
parent band word. Participants keep their key set. Restricting to the
real colorsr+q*d therefore reproduces the ENTIRE actual base trajectory
from453, not just a lower matching count. Complete gap-sort preservation
also retainsA throughout. No output distribution or image uniformity
is asserted.

If a real earlier word P uses gaps inS, this SAME input is fixed by
EVERY prefix pass. That prefix has zero moves and comparisons
sum_(g inP)(2H-g)_+. Its order and repetitions do not change the
entry. Thus a feasible witness is truly reachable through the specified
retained prefix with all scans paid; it is not justified by pretending
the retained state could be acquired for free on arbitrary inputs.

## Exact maximum width of an isolated descending D_m atom

For the descending parity sourceD_m, both halves decrease with index,
and L_u>R_v exactly whenu<=v. Thus(1) is consistent withD_m IFF

    q*k notinS for1<=k<=m-1;                            (3a)
    H+r+q*k notinS for0<=k<=m-1;                        (3b)
    r+q(m-1)<h_q.                                     (3c)

Cross pairsu>v are already ordered inD_m and cause no obstruction.
Define infinity for empty minima,

    p_q=min{k>=1 : q*k inS},
    c_(H,q,r)=min{k>=0 : H+r+q*k inS},
    M_phys=max(0,1+floor((H-1-r)/q)).

Then the maximum possible width in this ISOLATED source class is

    M=max(0,min(M_phys,p_q,c_(H,q,r),
                         ceil((h_q-r)/q))),             (4)

where the h_q term is infinity ifh_q=infinity. A finite window need
only search minima up toM_phys; missing ones cannot reduceM.
This is exact feasibility, not merely an upper on a witness generator.

For example atH8/q2/r0:

| retained A | physical width | exact surviving D_m width |
|---|---:|---:|
| none | 4 | 4 |
| {3} | 4 | 2 |
| {6,9} | 4 | 2 |
| {5,7} | 4 | 1 |
| {9,11} | 4 | 4 |
| {2} | 4 | 0 |

The new construction may place dummy keys between participant values;
unlike453 it does not insist on extreme dummy ranks. It checks the
real retained orders rather than inferring failure from one particular
dummy arrangement.

Equation(4) does NOT bound the maximum cost of general retained
inputs. A rejected isolated D_m may be replaced by a different source,
multiple interacting atoms or active off-atom traffic. Likewise largeM
is a lower opportunity, not a sum of independent rank or atom maxima.

## One retained divisor has an ALL-size arithmetic formula

ForS=<g>, letd=gcd(g,q),p=g/d. Then

    p_q=p,
    h_q=g if q does not divideg, otherwise infinity.

The cross minimum is absent when d does not divideH+r. Otherwise
it is the least nonnegative solution

    k_0 = -((H+r)/d) * (q/d)^(-1) modp,                 (5)

withk_0=0 whenp=1. Substitute these in(4). This computes the exact
isolated width using integer gcd/inversion/floors, without building
arrays or cofinite state graphs. A retainedg need not divideH orq.
The formula does not count its acquisition as free in a global upper.

## A completed coprime prefix still permits a quadratic atom family

For everyt>=2 take

    H=4t, N=8t, q=2,r=0, retainedg=2t-1.

The old gapg is coprime toH. Formula(5) gives

    p_q=2t-1, h_q=2t-1,
    ceil(h_q/2)=t, k_0=2t-2, M_phys=2t,

so the exact isolated capacity isM=t. The linear-extension theorem
therefore supplies an ordinary input x_t holdingg and all off-atom
macro orders, whose participant relative input isD_t.

Execute the actual prefix gapg. It is a genuine zero-move pass with
comparisonsN-g. Next execute453's fixed P_H dyadic-priority band word.
Its atom colors2d lie in the final valuation-zero ASCENDING level.
All off-atom passes are truly inert by the entry construction, so

    W_band(x_t)=t(t+1)/2=N²/128+N/16.                  (6)

Append gap1, or any other actual sorting suffix. The entire word sorts,
and its moves are at least(6); suffix fees are nonnegative actual fees.
Thus this particular completed schedule family has a quadratic
worst-move lower EVEN AFTER a genuinely completed coprime retained
gap. No claim is made that all schedules or all coprime prefixes fail.
The full band already pays comparisonsH(H+1)/2, so this is a real
move obstruction, not a novel comparison lower from scans.

More generally any prefix with retained closureS, followed by a parent
band word whose restriction to this atom is ascending, has a same-input
lowerM(M+1)/2 whenever(4) givesM>=1. Every prefix gap inS fixes the
constructed input and pays its scans. Appending a sorting suffix
preserves the lower. This is a checkable sufficient lower mechanism
for a class of WHOLE schedules, not a universal minimax theorem.

## Larger arrays and genuinely held old long gaps

Append increasing larger ranks to any constructed2H input, obtaining
ANYN>=2H. RetainedA remains held, cross-core/tail comparisons are
ordered, and all inversions still have span<2H. Every old gap>=2H
is now a genuinely ordered complete pass, zero moves with scans paid.
Complete H-band insertions reproduce the original core swaps; later
keys never shift. Band comparisons areN-(H+d) per pass. This retains
the actual long-chain history and does not truncate away background
costs. A later small-gap suffix still requires its own actual analysis.

## Reproducible oracle, blocked paths and independent checks

`scratch_root_retained_residue_atom_poset.py` is pure/no writes:

- `retained_atom_restriction` returns exactly(1), with reasons;
- `descending_atom_cap` returns the exact finite capacity(4);
- `single_retained_divisor_cap` implements(5) at arbitrary integer size;
- `retained_residue_atom_input` builds the literal full-position graph,
  checks its participant reachability, and returns an ordinary
  linear-extension input or a conflicting physical path certificate.
- `ascending_atom_band_lower` uses that capacity and a given parent
  word's first-occurrence order to construct an actual retained-prefix,
  band and arbitrary-suffix lower witness. NOT_APPLICABLE reports only
  that this sufficient lower certificate was absent, never a schedule
  upper. Repeated completed colors are genuinely inert.

The constructor does not rely on the closed restriction formula to
decide feasibility. A blocked result is labelled NOT_APPLICABLE for
this isolated source only. Explicit site limits return UNKNOWN without
an input, feasibility value, poset or claimed capacity. The generic
constructor is finite and potentially quadratic/cubic in array size;
it is a research oracle, not an asymptotic sorting algorithm.

The independent verifier builds edges by inspecting every physical
pair and uses ordinary queue graph traversal. It compares that exact
reachability to(1), the constructor and(4); then runs literal standard
insertion on the constructed full array, paying acquisition and all
off-atom scans, and compares participant trajectories to base sorts.

Final checks:7344 independent position-reachability/restriction and
ALL-physical-width capacity checks;2709 exact maximum capacities;
5656 ordinary linear-extension checks/5312 independent blocked-path
certificates;3624 ALL small base numeric arrangements;503 genuinely
paid fixed-point prefixes and arbitrary parent-word transfers/2910
complete-pass projections/1646 true off-atom no-op passes;6 explicit
larger-N/paid-oldgap lower witnesses;224 ALL tiny ordinary retained
entries and50 independent extension equivalences;44550 single-divisor
arithmetic/divisibility capacities and4 huge integer calibrations;
32 coprime-prefix, band and actual final1 whole sorting families;
399 certified whole-word lower-oracle actual sorting histories/551
certificate absences,4 UNKNOWN-without-answer and5 invalid-model
rejections. All passed.
No old frozen verifier/audit was modified or rerun. New not Lean-verified.

The main payoff is a precise interaction interface: old retained
orders can block an atom internally, across the gap, or through a
real frozen-background connector. None of those mechanisms may be
replaced by gcd alone, nor may failure of the isolated class become
an all-input energy upper. Actual joint occupation with active exports,
paid retained acquisition on general inputs, all-atom/rank-residue
congestion, deterministic ALL-input word selection, allN and comparisons
transfer remain to be proved. The original matching goal and secondary
uniform-original-INPUT expected TOTAL NlogN stay OPEN/ACTIVE; the
audited Poonen lower/Pratt upper and independent move-only problem
are unchanged.
