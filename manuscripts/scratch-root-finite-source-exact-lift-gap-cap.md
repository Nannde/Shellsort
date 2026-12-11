# A proved finite lift cap preserves the entire finite input permutation

2026-10-14. Root working alone. Exact finite canonicalization, not a
uniform complexity upper or a polynomial optimizer. New result not
Lean-verified. Uses378's representation and positive-gap constraint
structure. Infinite cones may remain unbounded, as332/377 warn.

## Static finite source and the cap

Fix N>=1,d>=2, a residue permutation p and integer lifts L. Use378's
raw finite keys

    Y_(ad+r)=ad+p_r+dL_r, 0<=ad+r<N.

Let m=ceil(N/d)>=1. Sort the DISTINCT lift levels
ell_0<ell_1<...<ell_(h-1), h<=d. Define new integer levels

    b_0=0,
    b_(j+1)=b_j+min(ell_(j+1)-ell_j,m),
    L'_r=b_j when L_r=ell_j.                            (1)

This costs O(d log d) arithmetic operations, with normal integer bit
costs. The transformed range satisfies

    min L'=0, max L'<=(h-1)m<=(d-1)ceil(N/d)<N+d.       (2)

The map on represented lift values is STRICTLY increasing and
1-Lipschitz. Equal heights remain equal. This strictness matters for
negative full-period gap constraints; a clipping map that merges two
different heights would not suffice.

## Every finite comparison is identical, not just inversion inventory

Take any two actual finite positions ad+r and bd+s. Their periods
a,b lie between0 and m-1. Write Delta=L_r-L_s. If |Delta|<m, no
adjacent height gap between the two levels exceeds m, so the
transformed difference is EXACTLY Delta. Their raw-key difference
therefore does not change.

If Delta>=m, the new difference is also>=m: either nothing was
clipped in that level interval, or an individual clipped gap already
contributes m. In BOTH old and new sources,

    Y_(ad+r)-Y_(bd+s)
      =d(a-b+Delta)+p_r-p_s >0,

because a-b>=-(m-1) and p_r-p_s>=-(d-1). The case Delta<=-m is the
reverse. For r=s, both lifts are the same and period ordering alone
decides. Thus EVERY comparison between finite keys is preserved.

In particular, rank compression of the two finite sources gives
EXACTLY the same ordinary input permutation x, not merely the same
number of inversions. Consequently ALL finite standard insertion
trajectories, successful shifts, comparisons and intermediate rank
arrays agree for every fixed gap word. This is one static
reparameterization of the initial input, not independent rounding of
successive checkpoints. Raw numeric labels can change; they are
irrelevant to comparison-based finite costs once this full rank
equivalence has been proved.

## All initially held infinite positive-gap orders are preserved

For a positive gap g and physical residue r, let s=(r+g) mod d and
w=floor((r+g)/d)>=0. If s=r, the order is automatic. Otherwise378's
exact generic constraint is

    L_r-L_s <= c_(r,g)=w-1{p_s<p_r} >=-1.              (3)

If c>=0, a previously positive difference can only shrink under(1),
and a nonpositive difference remains nonpositive. If c=-1, the
original constraint means L_r<L_s. Strict increase on the distinct
levels keeps L'_r<L'_s, an integer difference<=-1. Therefore EVERY
positive-gap full-period order initially held by the generic source
remains held after canonicalization, even for small g<d and even if
the constraint graph is disconnected. No missing component is
discarded or assigned an unjustified arbitrary cap.

For a common-residue source X_i=i+dF_(i mod d)-sum F, use p_r=r and
L=F before the harmless common key translation. Applying the same
level-gap cap gives a normalized common integer vector F' with
range< N+d, identical finite rank permutation, and all old cone
constraints F_r-F_s<=floor((g-1)/d) preserved. It also preserves
every finite fee of that input for every word.

The generic canonical source may acquire ADDITIONAL infinite orders;
the theorem preserves all imposed ones, not an exact infinite
order-equivalence relation. On the finite restriction the rank
permutation is exactly the same, so finite orders there are identical.

## A genuine complete finite search boundary

For fixed N,d and ANY imposed positive-gap full-period orders E,
every generic source has a canonical representative with

    p a permutation, L in {0,...,(d-1)m}^d, min L=0.    (4)

Every common source has one with the same height bound and identity
residue map (up to an irrelevant common numeric translation). Hence
maximizing finite inversion inventory, actual finite word cost, or
any other objective depending ONLY on the finite initial rank array
over either constrained source class loses NOTHING by imposing(4).
This includes disconnected cones with unbounded infinite component
offsets. Their infinite leading Gini supremum can still be infinite;
it is the finite physical rank representation that has a proved cap.

A brute finite enumeration has at most d! ((d-1)m+1)^d generic states,
or ((d-1)m+1)^d common states, before constraint and translation
reductions. This is a complete boundary, not an efficient algorithm
when d grows. The original difficult common-source compatibility and
all-input gap optimization have not disappeared.

This cap is NOT valid as a restriction on the infinite Gini objective,
infinite displacement, infinite actual history or numerical keys held
fixed for a separate protected-core argument. Those depend on more
than the finite rank array. Canonicalize once for the finite objective;
do not replace a coupled infinite/finite history and assume its old
boundary transport or numeric core is unchanged.

At N=d and L arbitrary, finite rank patterns can be represented with
lift gaps capped at1 while preserving p. This illustrates why giant
infinite heights give no unlimited finite inversion inventory. At
d=N,L=0 generic residue p already represents every input, so the
finite exhaustive formulation still includes the hard original space.

## Relation to379 and next use

379 compares generic static SOURCE certificates to common ones by
shared contraction, paying a constant factor and linear move term,
under the large-gap premise g>=d. The present map is different:
it preserves the finite input EXACTLY, retains generic p, and keeps
ALL imposed positive gaps (including zero-allowance small ones).
It supplies a rigorous finite search cap before either exact377/378
inventory optimization or379's controlled approximation. It does
not assert that the generic p can be deleted exactly.

This justifies bounded optimization on disconnected constraint cones
for finite-source objectives. Earlier warnings against guessing caps
remain correct for infinite objectives and for caps without this proof.
Any future verifier or optimization should specify N,d, the finite
objective and this canonicalization before calling its search complete.

For the user's secondary average TOTAL O(NlogN) question, finite rank
equivalence preserves the cost of each represented input. It does not
make canonical parameters uniform or provide a distribution on rank
permutations with known masses. No average complexity bound follows.

## Independent verification

The standalone verifier checks literal pair orders and exact finite
rank arrays, ALL tested positive-gap full-period constraints, huge
signed lift gaps, common-source reduction, and actual complete word
histories. It explicitly tests a disconnected unbounded infinite cone
and distinguishes additional infinite orders from identical finite
orders. It imports no old verifier, kernel, constructor or laboratory.

Completed independent audit:6688 source configurations,40096 exact
finite rank-array checks,1885888 literal pair-order checks and1660901
residue-constraint implications.196721 held positive-gap checks and
2000 common-source checks include short zero-allowance constraints.
The disconnected unbounded-cone example and acquisition of new
infinite orders are checked separately. Four paired initial sources
(eight full finite histories) have identical rank checkpoints and
identical per-pass fees, totaling17748 moves and23780 comparisons
across56 actual passes. These tests supplement the unbounded gap-cap
proof; the exponential search space is not called efficient.
