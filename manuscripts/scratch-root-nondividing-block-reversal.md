# Alternating amplitudes persist through nondividing repunit chains

2026-10-11. Root independent continuation. Section299 showed that one
connector destroys a particular amplitude; this note constructs a different
amplitude for a complete nondividing history. It rules out a specified
merger implementation, not arbitrary fixed-word Shellsort. No literature
priority or Lean verification is claimed.

## 1. A whole family of nondividing gap chains

Let r>=2 and choose integers q_0,...,q_L satisfying

    q_0=1, q_j=1 mod r,
    2q_j+1 <= q_(j+1) <= (r+1)q_j,       0<=j<L.          (NB1)

Put P=q_L. For N>=20r^2P, there is one explicit input in Fix(r)
intersect Fix(P), hence in Fix(r^2), for which the chronological word
q_(L-1),...,q_0 has

    W >= L N(r-1)/4.                                    (NB2)

Before its final q_0=1 pass it has already paid at least
(L-1)N(r-1)/4. Arbitrarily interspersed r-multiple passes are inert
on this source. Any gaps at least P and congruent to1 modulo r are
also initially inert, since their differences from P are nonnegative
multiples of r. Duplicate or nondecreasing congruence-1 passes after
a smaller completed gap are inert for the same reason.

The explicit recurrence q_(j+1)=r q_j+1 is included for every r>=2.
These are the base-r repunits q_j=(r^(j+1)-1)/(r-1). Their successive
ratios need not be integers; theorem298 therefore does not supply NB2.

## 2. The original input is one alternating-amplitude affine map

Write c=(r-1)/2, allowing a half-integer when r is even. Define

    a_0=0, a_(j+1)=2q_j-a_j,
    X_j(i)=i+a_j(c-(i mod r)).                            (NB3)

All a_j are even, so the keys are integers for even r as well.
Induction using NB1 gives 0<=a_j<q_j and 0<a_(j+1)<=2q_j.
Modulo r, a_j alternates between0 and2. The residue map of X_j is
therefore s -> (1-a_j)s+a_j c mod r, with slope1 or-1, and is a
permutation. Hence each X_j is an affine bijection of all integers,
X_j(i+r)=X_j(i)+r, with mean displacement zero.

For a positive gap h=1 mod r, the value increase is h-a_j at a
nonwrap residue, and h+(r-1)a_j at the wrap. Thus X_j is q_j-sorted.
In particular the original X_L is both r-sorted and P-sorted.

## 3. Every actual pass restores its predecessor by block reversal

At q=q_j define the position involution

    T_q(i)=i+q(r-1-2s), s=i mod r.                       (NB4)

Since q=1 mod r, its output residue is r-1-s. Along each q-chain,
the residues increase by1, so T_q reverses disjoint blocks of r
consecutive chain positions. It is an involution commuting with
translation r. Substitution in NB3 gives the exact identity

    X_(j+1)(i)=X_j(T_q(i)).                              (NB5)

Because X_j is q-sorted, each q-chain in X_(j+1) consists of reversed
consecutive r-site blocks of an increasing chain. No inversion crosses
between blocks. The complete q sort therefore restores X_j, making
choose(r,2) successful shifts per full block. Its infinite interior
density is exactly(r-1)/2 per key, at EVERY level on the same original
input. This proves compatibility without summing fresh worst cases.

For example at r=3 the repunit gaps begin1,4,13,40 and the amplitudes
are0,2,6,20. The finite windows of X_j are(a_j,1,2-a_j). A source
whose amplitude is20 first restores amplitude6 at gap13, then2 at
gap4, then0 at gap1. One source survives the complete sequence.

## 4. Finite boundaries and actual costs

Restrict X_L to0,...,N-1. At each actual pass q_j, r-sortedness is
retained from the input, and q_(j+1)-sortedness is retained from the
preceding pass or the initial entry. By NB1, the distance

    (r+1)q_j-q_(j+1)

is nonnegative and divisible by r. Thus (r+1)q_j is a retained
semigroup direction. Each q_j-chain is locally r/(r+1)-sorted.
Set F=r(r-1). Every inversion in such a chain has lag below F.

The finite-locality lemma proved in297 applies: if the finite and
infinite states agree on[D,N-D), after a q pass they agree on
[D+2(F-1)q,N-D-2(F-1)q). The lemma follows from the exact final-index
formula using the earlier-larger and later-smaller token counts,
all within F-1 chain positions of that token.

Since each next anchor exceeds twice its predecessor,

    S=sum_(j=0)^(L-1)q_j < P.

At every stage the old agreement margin D is therefore at most
2(F-1)P. Every full reversed block contained in that agreement interval
still has its original choose(r,2) inversions. The number of positions
covered by such blocks is at least N-2D-2(r-1)q_j. Consequently

    W_(q_j) >= (r-1)/2 [N-2D-2(r-1)q_j]
             >= (r-1)/2 [N-5r^2P].                     (NB6)

The last coefficient follows from
4(F-1)+2(r-1)=4r^2-2r-6<5r². For N>=20r²P, NB6 is stronger
than N(r-1)/4. Summing gives NB2, and summing just the nonterminal
passes gives the prefix version. The bound explicitly pays the finite
boundary; infinite periodic identities alone are not the lower proof.

The actual first pass has an elementary uniform bound from287,
W_q<=floor[N(r²-1)/6], as do later passes. NB2 does not claim to attain
that larger quadratic-in-r coefficient: a linear-in-r lower suffices
to exclude the desired local target.

## 5. Consequence for the proposed repunit merger

For q_j=(r^(j+1)-1)/(r-1), choose the largest L with
q_L<=N/(20r²). When r is polylogarithmic in N,

    L=Theta(log N/log r).

The full descending repunit word includes the selected suffix. All
larger repunit gaps are initially inert on X_L, since they differ from
P by a multiple of r. It follows that its actual worst moves on
Fix(r²), and even on Fix(r), satisfy

    W >= Omega(N r log N/log r).                         (NB7)

The same lower holds for the prefix ending at q_1=r+1, up to losing
one stage. At the critical arity r²=Theta(logN/loglogN), that prefix
alone costs

    Omega(N(logN/loglogN)^(3/2)),                         (NB8)

larger than the required O(NlogN/loglogN) merger budget. Replacing
that prefix's final gap1 by the296 suffix(r,1) cannot erase its cost;
the inserted gap r is inert on this r-sorted witness.

In the previously specified completed-child recursion, the same
increasing relabeling of independent child outputs supplies one
original input realizing the local lower sources. At critical arity
the resulting global lower is Omega(N(logN/loglogN)^(5/2)). This is
only for that barrier assembly, not every standalone global word.

The generic hypothesis NB1 also allows varying, noninteger ratios
between slightly more than2 and r+1. It does not cover arbitrarily
dense successive gaps, gap residues other than1 modulo r, or an
arbitrary insertion of other useful nondivisor passes. These are real
remaining possibilities, not silently included cases. The new lesson
is that an amplitude which defeats an isolated connector can be
changed to one that persists through the whole repunit chain.

## 6. Verification

The independent checker constructs the finite arrays directly from
NB3, checks the integer affine residue permutations, reverses blocks
through literal gapped insertion, and checks core agreement and the
per-pass lower bounds. It includes even r, variable admissible ratios,
ordered higher prefixes and inert r-multiple insertions. Parameter
generality follows from NB3--NB6, not extrapolation from these checks.
