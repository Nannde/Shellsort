# Equal old chains admit exact block extremizers for static gap-inversion energies

2026-10-15. Root alone. This resolves the equal-chain case of the
single-next-pass block question left open in316/317. It does NOT
revive block compression of a whole sequential suffix. The argument is
a common-height averaging/interval counting proof; no priority claim
for the general extremal method. Not Lean-verified.

## One common entry, not independently maximized states

Let N=hL with integers h,L>=1. An h-sorted ordinary permutation x has
h increasing physical lists

    A_r(k)=x_(kh+r),       0<=r<h, 0<=k<L.

For arbitrary fixed nonnegative distance weights lambda_d,1<=d<N,
define the STATIC entry energy

    E_lambda(x)=sum_(i<j) lambda_(j-i) [x_i>x_j].

One actual next gap g has W_g(x)=E_lambda(x) for
lambda_d=[g divides d]. A nonnegative weighted sum of several
W_g(x) also has this form, but ALL those W_g are evaluated at the
SAME x, not successive outputs. Comparisons include extra record costs
and are not asserted to equal this energy.

For each height k, order the h old lists by their distinct representatives
A_r(k). Replace x by the whole-list rank-block input b^(k): if list r
is the j-th lowest representative, set

    b^(k)_(uh+r)=jL+u,       0<=u<L.

It is an ordinary h-sorted permutation. The all-entry rounding inequality is

    E_lambda(x) <= (1/L) sum_(k=0)^(L-1) E_lambda(b^(k)).    (1)

In particular at least ONE of these h-block inputs costs at least x for
the chosen energy. Thus the exact maximum over ALL h-sorted entries is
attained among the h! possible whole-list block orders. The same k/order
is used for all terms of the chosen weighted objective; there is no
independent source selected per position, pair or target gap.

## The interval proof, including both physical pair directions

For two distinct increasing lists A,B of equal length L and an integer
c with0<=c<L, let

    S={u:A(u)>B(u)},
    n_c=#{i:0<=i<L-c, A(i)>B(i+c)}.

Each shifted inversion at i forces EVERY u in[i,i+c] into S, since
A(u)>=A(i)>B(i+c)>=B(u). Decompose S into consecutive runs of lengths
ell_j. Therefore

    n_c <= sum_j(ell_j-c)_+
        <= sum_j ((L-c)/L)ell_j
         =(L-c)|S|/L.                              (2)

The middle inequality uses ell_j<=L, and holds also at c=0.
Reversing A,B gives the same inequality for the opposite direction.
No independence between same-height comparisons is used.

For residues r<s, physical ordered pairs with first point in r and
second in s have row offset c>=0 and distance ch+s-r. There are L-c
candidate pairs at that distance. In a rank-block input b^(k), ALL
of them are inverted iff A_r(k)>A_s(k). Formula(2) shows their
average over k dominates the corresponding actual inversions of x.
Pairs in the opposite physical direction have offset c>=1 and
distance ch-(s-r), and the reversed-list version of(2) applies.
Pairs within the same old list are ordered in x and every b^(k).
Multiply these bounds by lambda at their distance and sum. All
weights are nonnegative and all averages use the SAME height k,
proving(1). This bypasses the invalid local run-merging step in316.

## Exact finite linear-ordering representation and a certified bounded oracle

Let M_rs be the weighted count of physical pairs whose FIRST position
is in old list r and SECOND position in list s. Set M_rr=0, since
within-list inversions are impossible. Explicitly, for r<s,

    M_rs=sum_(c=0)^(L-1) (L-c) lambda_(ch+s-r),
    M_sr=sum_(c=1)^(L-1) (L-c) lambda_(ch-(s-r)).

For a block order pi from lowest to highest rank, its exact energy is

    sum_(a<b) M_(pi_b,pi_a).

Consequently the exact ALL-entry maximum has the subset recurrence

    V(empty)=0,
    V(U)=max_(r in U)[sum_(s in U minus r) M_sr+V(U minus r)].   (3)

Here r is the next lowest block. This is a maximum weighted linear
ordering problem, not a polynomial-time optimization theorem. The
bounded exact-integer oracle enumerates2^h subsets, returning a value
and a compact ordinary block witness only when its explicit chain,
state and operation limits permit completion. UNKNOWN returns no value
or claimed maximizing order. The implementation needs O(h^2 2^h)
arithmetic work and O(2^h+h^2) memory; integer bit costs are additional.
Matrix construction uses at most h times the number of nonzero distance
weights. Huge N with compact weights need not allocate an N-key input.

This supplies an EXACT conditional next-pass move maximum at N=hL,
instead of317's sandwich. It does not claim a closed-form formula for
all h,g, and it does not prove424's q-major source optimal at every
parameter without either an analytic ordering proof or the bounded DP.

## Actually paid first pass and a safe comparison consequence

For this paid-prefix statement assume h<N (equivalently L>=2), so
the first h-pass is legal. Let M_g=max_(x h-sorted) W_g(x), obtained
by(1)--(3). Put
U_h=h binom(L,2), the maximum first-pass shifts/comparisons. For each
chosen block attainer x, reverse its keys inside EACH old h-chain to
form one original z. A complete h-pass costs W=C=U_h and outputs x.
Therefore the SAME-source exact two-pass maximum is

    max_z W_(h,g)(z)=U_h+M_g.                        (4)

This reverse-chain compatibility is already the mechanism in271/317;
it is not being assumed at arbitrary later checkpoints. For comparisons
one may safely use only the enclosure

    U_h+M_g <= max_z C_(h,g)(z) <= U_h+M_g+(N-g).

The upper uses C_h<=U_h and C_g<=W_g+N-g. It does NOT assert that the
block maximizing moves also maximizes comparison records.

If an earlier prefix has further retained gap constraints, its image
is a SUBSET of Fix(h). The theorem still supplies an upper by relaxation,
but its block witness can violate those extra orders. It cannot be
used to claim sharpness or freely reinitialize that stronger entry.

## Unequal chain lengths have an explicit paid padding boundary

For any N>=h, put N'=h ceil(N/h) and delta=N'-N<h. Pad an h-sorted
ordinary input x with the delta largest keys in increasing order. The
result x' is h-sorted with equal chain lengths. Extend the distance
weights nonnegatively to distances below N' (zero on new distances is
always permitted). Then E(x')=E(x), because every pair involving an
appended key is ordered.

Apply(1) at length N'. Remove the appended physical positions from each
rounded block input and rank-compress the survivors. This gives an
ordinary rank-block input on the original N positions; its old lists
have their correct unequal lengths. Every removed weighted inversion
has its SECOND endpoint j>=N. Therefore, writing T_N for the largest
energy of any such original-length block input and M_N for the true
maximum over ALL original-length h-sorted entries, one obtains

    T_N <= M_N <= T_N + A_padding,
    A_padding=sum_(j=N)^(N'-1) sum_(i=0)^(j-1) lambda_(j-i).   (5)

This argument charges all possible removed edges, including those
between two appended positions. It does not assert these all invert
simultaneously. All internal original-position comparisons and their
weights survive rank compression exactly.

For the SINGLE actual target gap g<N, use its same divisibility weights
at the new distances. The explicit boundary simplifies to

    A_padding=sum_(j=N)^(N'-1) floor(j/g)
             <=delta floor((N'-1)/g).                 (6)

Thus the finite block optimization gives an all-N conditional enclosure,
and is exact when delta=0. No dummy positions or padding cost occur in
the actual Shellsort word: this is a static upper-bound proof with an
explicit error. It does not produce an exact unequal-chain extremizer.
At g comparable to h and h<=N the error is O(N), even when h grows.

## Boundaries that matter for the long-term goal

1. Exact block attainment requires N=hL. Unequal chain lengths currently
   have the explicit enclosure(5)--(6), not an exact block theorem.
2. The weights depend only on physical distance and must be nonnegative.
   Arbitrary location-specific or signed fees are not covered.
3. Several static W_g at the SAME entry can be combined with nonnegative
   weights. A sequence W_g(x)+W_f(T_gx) is a different objective.
4. Comparisons require their actual records. No exact comparison
   compression follows merely from an inversion-energy rounding.
5. Maxima are worst-entry values, not uniform-INPUT averages, probability
   fibers or exponential moments. The averaging over k constructs a
   deterministic input witness; it is not random WORD selection.

The distinction in3 is unavoidable even with equal old chains. At N=6,
h=2, the complete suffix(3,1) has block-input move maximum4, while the
ordinary2-sorted x=(2,0,4,1,5,3) costs5. This is316's explicit sequential
counterexample, unchanged by the present positive static theorem.

The new result reduces the EXACT static conditional acquisition problem
in an unbounded family, but does not bound accumulated stage maxima
sharply enough for whole Shellsort. Section343 already warns that even
exact stage maxima can overprice a candidate because their witnesses
differ. Actual paid prefix/residual traffic and one fixed ALL-input
word remain the final obligations. Main and secondary goals ACTIVE.
