# Actual ascending-macro output: a bridge law and quadratic residual inversions

2026-10-15. Root alone. Continues436's exact uniform-ORIGINAL-INPUT
Catalan law. Fixed word, no random colors, no reset to a uniform image.
Uses436's proved causal/stack description and standard reflection,
order-statistic symmetry and local independence of iid continuous keys.
No priority claim for those tools. Not Lean-verified. This excludes
specified direct-completion plans, not all average-case Shellsort words.

## Setup and exact median misplacement distribution

First let N=2H and use the SAME fixed ascending macro word
Q=(H,H+1,...,2H-1). Write y=Q(x), for original x uniform on S_(2H).
At the threshold of the H smallest ranks, let c be the number of HIGH
keys remaining in the left half. There are also c LOW keys in the right.
This is the ACTUAL output of the binary stack process436, not an
independent uniformly sampled retained-sorted array.

Interleave the original sites L_0,R_0,L_1,R_1,...,L_(H-1),R_(H-1), and
write Z_t for the simple walk with step+1 at HIGH and-1 at LOW. Its
2H steps are uniform among balanced bridges. At the end of i cells the
active parenthesis balance in436 is

    S_i=#HIGH left in those cells-#LOW right in those cells=Z_(2i)/2.

Its minimum occurs after closes at cell ends. Stack matching leaves
exactly -min_i S_i unmatched closes and the same number of unmatched
opens. Thus

    c=-min_(0<=i<=H)Z_(2i)/2,
    P(c>=k)=binom(2H,H-2k)/binom(2H,H), 1<=k<=floor(H/2). (1)

An empty binomial numerator is0. To see the reflection count, reaching
level-2k occurs at an even time, so the even-time minimum condition is
equivalent to the whole simple bridge hitting-2k. Reflect its prefix
through the first hit to count the bridges with the shifted endpoint.
There is no independence assumption between adjacent cuts/thresholds.

Summing the tails and using that each binomial-row parity sums to
2^(2H-1) gives the EXACT mean

    E c=4^(H-1)/binom(2H,H)-1/2
        =(sqrt(pi H))/4+O(1).                    (2)

The elementary bound binom(2H,H)>=4^H/(2sqrt H) implies
E c<=(sqrt H-1)/2. This binomial lower follows by induction: its
normalized ratio from H to H+1 has square
(2H+1)^2/[4H(H+1)]>=1, starting with equality at H=1.
Thus the band nearly separates the median threshold in expectation,
with only O(sqrt H) wrong-side keys. That is NOT near total sortedness.

## Internal inversions after a short actual prefix

Let J(a)=Inv(a_left)+Inv(a_right). Let x^(M) be the ACTUAL checkpoint
after the first M colors,0,...,M-1, with1<=M<=H. Then

    |E J(x^(M))-H(H-1)/2|<=2H(M-1).             (3)

Proof: realize the original uniform permutation by iid continuous keys;
every comparison/outcome has the same relative-rank law. A left slot
L_i with i<=H-M depends on exactly the M cells i,...,i+M-1, using the
same translated causal algorithm. Two such left slots whose separation
is at least M have disjoint iid causal sets, hence identically distributed
independent continuous output values. Their inversion probability is
exactly1/2. The right slots j>=M-1 have the reversed interval version
of the same fact. These statements concern same-side marginals, not
independence of all output slots or a uniform output permutation.

In each half at most H(M-1) pairs touch its boundary exception and at
most H(M-1) other pairs have separation<M. Every exceptional pair
differs from1/2 by at most1/2. Across both halves this proves(3),
also when the crude pair-count bound exceeds the total number of pairs.

## Late gates change the internal inversion inventory very little

At color d, the gate's causal participants have size2n, n=d+1. By436
success swaps their adjacent local median ranks. The event depends
only on their relative permutation, independent of their uniformly
chosen subset of global ranks. The expected GLOBAL rank gap between
their local medians is(2H+1)/(2n+1). Consequently

 E[1{gate succeeds}*(global rank span-1)]
    = [1/(2(2d+1))]*(2H-2d-2)/(2d+3).           (4)

This weights actual successful exchanges, with their original global
rank labels. It does not assume the other CURRENT positions have
uniform independent values. A swap of left A>right B can change a
same-half inversion only with a third key strictly between B and A.
Each such key contributes at most one affected internal pair. Thus
for EVERY actual gate,

    |Delta J|<=global rank span-1.

Sum(4) over all gates with d>=M. No separate-stage maxima appear:

 E|J(y)-J(x^(M))|
  <=T_H(M):=sum_(d=M)^(H-1)
                  (H-d)(H-d-1)/[(2d+1)(2d+3)]
  <=H^2/[2(2M+1)].                              (5)

The last bound uses the telescoping reciprocal difference
1/[(2d+1)(2d+3)]=(1/(2d+1)-1/(2d+3))/2. Together with(3),

 |E J(y)-H(H-1)/2|
    <=A_H(M):=2H(M-1)+H^2/[2(2M+1)].            (6)

Taking M=ceil(sqrt H) gives E J(y)=H^2/2+O(H^(3/2)). This is a
uniform estimate for the ACTUAL postmacro output. It proves that
almost separating the median does not order either half internally.

## Total residual, all-N completion costs, and a paid sparse-prefix boundary

Let K(y) be the inversions between the two halves. A cross inversion
must involve a wrong-side HIGH on the left or a wrong-side LOW on the
right, since a left LOW/right HIGH pair is ordered. Hence pointwise
K(y)<=2Hc, and(2) gives E K(y)=O(H^(3/2)). With(6),

 H(H-1)/2-A_H(M) <= E Inv(y)
    <=H(H-1)/2+A_H(M)+2H E c,
 E Inv(y)=H^2/2+O(H^(3/2)).                      (7)

For odd N=2H+1,436's macro leaves the middle position untouched and
acts on exactly2H participants. Their relative input ranks are uniform;
all these proofs apply to their relative order. Inversions involving
the untouched key contribute at most2H. Thus for ALL N,

    E_INPUT Inv(Q_up x)=N^2/8+O(N^(3/2)).         (8)

Appending one genuine standard gap1 pass costs EXACTLY this residual
many moves.436's band mean is only O(NlogN), so the complete sorting word
has

    E W_(Q_up,1)=N^2/8+O(N^(3/2)),
    E C_(Q_up,1)=N^2/4+O(N^(3/2)).               (9)

For comparisons, the band has deterministic H(H+1)/2 and final1 has
C_1=Inv(y)+N-R(y), with0<=N-R(y)<=N-1. Its correction is explicitly
retained; C_1 is not replaced by moves plus a fixed scan equality.

There is also a boundary for an affordable PREFIX of this order. By(3),
even WITHOUT executing the rest of the macro,

    E W_(first M colors,1)
       >=H(H-1)/2-2H(M-1).                      (10)

If its macro-prefix comparison budget is O(NlogN),436 forces
M=O(logN). Thus direct1 completion still has expected Omega(N^2)
moves on the ORIGINAL uniform input law. This excludes this precise
paid-prefix-plus1 plan, not a plan using other smaller gaps or a
different sparse order. A nontrivial smaller-gap suffix must now pay
for the surviving internal disorder rather than assume it is absent.

## Proof boundary and remaining goal

The new independent standalone audit enumerates66196 original median-
threshold masks and29 reflection tail counts,46232 ordinary original
input permutations,438200 actual per-gate internal drift bounds,
30 exact weighted rank-span means,30 disjoint-cone half-probabilities
and16 finite prefix/tail residual bounds. It additionally checks105
larger actual output/completion histories and1000 exact bridge-mean/
drift-sum identities. All pass. Earlier frozen verifiers/algorithms
are neither imported nor modified. The all-size residual proof is
the disjoint-cone estimate plus the order-statistic tail drift bound,
not extrapolation from exact small or sampled larger inputs.

The new bridge law is an exact pushforward statistic and(8) a rigorous
residual-inventory estimate, on the real uniform INPUT trajectory.
Neither is a worst-case lower against arbitrary schedules. It also
does not show that a different sparse band or preprocessing step
cannot achieve the secondary expected TOTAL goal. Full-band scans
were already quadratic; the new conclusion independently rules out
cheap direct completion even after only an affordable initial segment.

Main whole-tail structured duals/regeneration payments, all-divisor-atom
Green/Carleson occupation, initial acquisition, arbitrary-n stitching
and matching worst moves/comparisons remain unresolved. The secondary
uniform-INPUT expected TOTAL question remains OPEN. No Lean verification
or global asymptotic improvement is claimed.
