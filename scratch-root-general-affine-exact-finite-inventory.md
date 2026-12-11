# Arbitrary residue maps: exact finite affine inventory without height truncation

2026-10-14. Root alone. Extends377's finite inventory from a common
numeric residue shift to ANY affine residue permutation. Classical
affine inversion length/ordering dominance are explicitly reused from
332; new finite truncation accounting is analytic, not Lean-verified.
No final matching bound or efficient all-word optimizer is claimed.

## Why the residue permutation must be retained

Take a permutation p of residues0,...,d-1 and arbitrary integers L_r.
Define an infinite affine bijection and its finite restriction by

    Y_(ad+r)=ad+p_r+dL_r, a in Z,0<=r<d,
    x=rank compression of Y_0,...,Y_(N-1).              (1)

A common numeric residue shift is a special case; this larger class
includes the actual periodic checkpoints after any complete insertion
pass on an affine source. The mean displacement need not be zero;
a common key translation has no effect on cost or order.

The smaller common-residue class is NOT preserved by actual passes.
Example: d=4, initial keys in one period(-1,4,1,2), from common-residue
F=(0,1,0,0), after the infinite complete gap2 pass become(-1,2,1,4).
Its displacement residues are now(-1,1,-1,1) mod4, no longer common.
Keeping just F while pretending that its residue map is unchanged
would discard actual motion. Earlier332's general affine pass formula
already handles such changes; here finite inventory also handles them.

## Exact ALL-length pair count, including missing residues

Write N=qd+b,0<=b<d and n_r=q+1{r<b}; n_r is the actual number of
positions of residue r, and can be0 when N<d. For r<s define

    z_(r,s)=floor((p_s+dL_s-p_r-dL_r)/d)
           =L_s-L_r-1{p_s<p_r}.                        (2)

The numerical residue distinctness makes the raw difference a strict
nonmultiple of d. If z<0, the higher residue-root is physically earlier
at r, and its inverse partners at s have period offsets k=0,...,-z-1.
Since n_r>=n_s, their exact finite count is

    t=min(-z,n_s),   I_(r,s)=n_s t-t(t-1)/2.            (3a)

If z>=0, the higher root is at s and partners at r have offsets
k=1,...,z. Here n_r-n_s is either0 or1, so for every k>=1 the active
root bound is n_r-k. The exact finite count is

    t=min(z,max(n_r-1,0)), I_(r,s)=n_r t-t(t+1)/2.       (3b)

Then

    Inv(x)=sum_(r<s) I_(r,s).                           (4)

There are no within-residue inversions. Formula(4) is valid at EVERY
N,d,p,L, with no range/amplitude/boundary-margin assumption. It takes
O(d^2) arithmetic operations as written, independent of astronomical
N and lift magnitudes. One cannot omit these truncations when a
periodic inventory exceeds the physical finite input capacity.

For d=N and all L_r=0, arbitrary p is precisely an arbitrary ordinary
permutation. Formula(4) reduces to its actual inverse-pair count.
Thus broadening the residue map makes the source representation fully
general at the finite length, but also retains the original hard rank
assignment problem. Representation universality does not prove a
useful uniform complexity bound.

## Fast whole-period identity and its paid boundary

When N=qd and q>=max_(r<s)|z_(r,s)|, truncation is inactive (a last
zero-cost partner may be included). Hence

    Inv(x)=q A(p,L)-B(p,L),
    A(p,L)=sum_(r<s)|z_(r,s)|,
    B(p,L)=1/2 sum_(r<s) z_(r,s)(z_(r,s)+1).             (5)

B is nonnegative integral. This is finite inversion inventory, not
an assertion that a finite actual pass has periodic cost density.
For p_r=r and L=F it reduces exactly to377. For general p,
letting epsilon=1{p_s<p_r} gives

    A=G(L)+Inv(p)-2 #{r<s:L_r<L_s and p_r>p_s},         (6)
    2B=d sum L_r^2-(sum L_r)^2
          +sum_r(2r-d+1)L_r
          -2 sum_(r<s,p_r>p_s)(L_s-L_r).               (7)

Formula(6) is the affine pair-length/dominance decomposition already
used in332. It can be computed by ordering divide-and-conquer and
Fenwick trees in O(d log^2 d). The weighted inversion sum in(7) uses
two Fenwick sums (count and lift sum) and takes O(d log d). Thus the
whole-period finite formula can be evaluated rapidly without a
quadratic pair enumeration. Integer bit costs remain explicit.

For arbitrary N, Inv(x)<=ceil(N/d) A is safe. A lower close to
floor(N/d)A needs the correct truncation bound, not merely range(L):
the residue-permutation term can add1 to |z| even when L is constant.
If Z=max|z|, one safe bound is (floor(N/d)-Z)_+ A<=Inv(x). Formula(4)
is the exact alternative. We do not call either formula an actual
whole-word move oracle.

## Full large-gap orders with the moving residue map

For a gap g write s=(r+g) mod d and w=floor((r+g)/d). If s differs
from r, the EXACT full-period order constraint is

    L_r-L_s <= w-1{p_s<p_r}.                           (8)

If s=r, the gap is a positive multiple of d and is always sorted.
Unlike377's common-residue cone, costs in(8) depend on the physical
residue r and the chosen numeric residue permutation. For g<d they
can be negative. There is no unjustified Cayley translation symmetry
for a general moving p. These constraints must be checked for ALL
gaps in the entire large support when using372's order-free source.

Once(8) holds for all g>M, the finite source has those orders and
classical preservation gives W_Q(x)>=Inv(x)/(2M-1), using(4) or(5).
Any ordering/repetitions are covered and all small active fees paid.
One may compare different sources by MAX, not add their inventories.

At d=N,L=0, for any finite g<N the wrapped arcs are automatically
sorted (the next rank block is larger). Unwrapped arcs in(8) are
exactly p_r<p_(r+g). Thus the full-source fixed-order class becomes
the position poset's linear extensions, already investigated earlier
in the project. No universal lower has been obtained merely by
rewriting that exact optimization in periodic language.

## Actual affine histories and finite-boundary caution

Infinite complete passes preserve Y_(i+d)=Y_i+d, numerical bijection
and the actual total period displacement. Hence checkpoints retain
a residue permutation and integer lifts as in(1), allowing(4)-(7)
to measure finite restrictions of a shared actual affine history.

But the true finite pass on a restriction need not be that restricted
infinite pass. Even if formula(4) is exact for each affine checkpoint
restriction, one cannot telescope those restrictions and call them
the finite trajectory. Example d2, period keys(2,-1), restrict N2:
finite gap1 gives(-1,2), while infinite gap1 gives period(0,1).
Its periodic mean is0 whereas the two finite raw keys sum1.
Rank compression does not authorize discarding the raw-key boundary
transport or treating the two output restrictions as the same history.
Use345/348's protected-core/boundary-budget mechanisms or an explicit
new transfer proof when coupling infinite actual histories to finite
actual costs. The present exact inventory avoids source-boundary
errors but does not silently solve this separate history-boundary issue.

The example also shows the F-only common-residue representation is
too small for actual evolution, while a generic residue representation
is structurally closed. No actual arrays are reinitialized between
passes in the independent history checks.

## Scope and verification

The general finite source identity expands non-triangle testing and
keeps residue traffic explicit. All-input construction, simultaneous
multi-scale source optimization and actual joint budget remain open.
Exceptional-source lower bounds give no average-time lower for the
secondary uniform-input direction.

The independent verifier checks all-length truncation, large-lift
finite counts, rapid ordering formulas, exact order constraints and
actual full histories, with a direct boundary counterexample. It
imports no previous affine kernel or frozen verifier.

Completed independent run:19624 all-length exact inventory checks,
2839 fast whole-period identities,2252 rapid dominance/boundary
comparisons and144756 exact residue-dependent gap constraints. All5912
ordinary permutations through N=7 are recovered by d=N,L=0;100 huge
lift cases verify physical finite truncation. Both closure/boundary
counterexamples are actual checks. Three real finite whole histories
pay37170 shifts and63371 comparisons over39 passes, with21 inert large
passes and234 held-order checks. A draft fixture's large-gap test was
corrected to evaluate the infinite residue formula rather than indexing
beyond a finite array; the source/count identities were unchanged.
