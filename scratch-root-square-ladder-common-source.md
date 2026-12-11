# One actual source pays every level of a square-arity geometric ladder

2026-10-11. Root independent continuation. This gives an all-parameter
counterfamily for a concrete implementation of the sparse gate in296.
It does not exclude arbitrary small-anchor prefixes, and does not settle
unrestricted Shellsort. No Lean verification is claimed.

## 1. The proposed ladder and the theorem

Fix r>=2, K=r^2, b=r+1. On an initially K-sorted input, consider the
descending word L_(N,r) containing all gaps b^j and r*b^j less than N.
Because r<b, each complete level has chronological order(rq,q), q=b^j.
Before it, bq-sortedness is retained from the previous level (or vacuous).
Together with K-sortedness, the two passes are exactly the296 router
scaled by q. Thus this is a natural sparse geometric implementation.

Let R>=1 and P=b^R with N>=16r^2P. There is one explicit K-sorted input
of length N, also P-sorted, for which

    W_(L_(N,r)) >= (R/2)(r-1)N.                          (SL1)

All levels above R-1 are literally inert on this input; all R remaining
levels contribute on the SAME chronological execution. The prefix made
of levels j>=1 alone, which establishes b-sortedness before the final
(r,1) router, satisfies

    W_prefix >= ((R-1)/2)(r-1)N.                         (SL2)

In particular this prefix is not cheap at the critical growing arity.
The proof constructs an infinite affine source by reversible blocks,
then pays for the finite boundaries explicitly.

## 2. Two position involutions

For q=b^j, gcd(q,K)=1. For any integer position i define t to be its
residue q^(-1)i mod K, and write t=ra+s with 0<=a,s<r. Set

    alpha(t)=r-1-2s,
    beta(t)=r-1-2*((a-s) mod r),
    A_q(i)=i+q*alpha(t),
    B_q(i)=i+r*q*beta(t).                                (SL3)

A_q reverses contiguous blocks of r sites along each q-chain. Indeed,
along a q-chain t increases by1; alpha is the usual block reversal
displacement with block coordinate s. B_q reverses contiguous blocks
of r sites along each rq-chain: s is fixed, a increases by1, and the
block coordinate is (a-s) mod r. Hence A_q and B_q are involutions,
both commute with translation by K, and their displacements are
multiples of q and rq respectively.

Write H_q=A_q composed with B_q. Since B_q does not change s,

    H_q(i)=i+q*[alpha(t)+r*beta(t)].                       (SL4)

The essential identity is

    H_q(i+bq)-H_q(i)
      =q*(r-1), or q*(2K+r-1),                           (SL5)

so it is always a positive multiple of q.

Here is an all-r derivation. If s<r-1, adding b to t changes (a,s) to
(a+1,s+1), cyclically in a if needed. Thus (a-s) mod r is unchanged,
alpha falls by2, beta is unchanged, and the difference is q*(b-2).
If s=r-1, the new digits are(a+2,0) modulo r; the beta coordinate
u=(a-s) mod r increases by1 modulo r, while alpha rises by2(r-1).
When u<r-1, beta falls by2, giving q*(r-1). When u=r-1, beta rises by
2(r-1), giving q*(2K+r-1). This proves SL5 including all carry cases.

Similarly A_q(i+rq)=A_q(i)+rq, and A_q(i+bq)-A_q(i) is either
q*(r-1) or q*(3r-1), both positive.

## 3. Reverse the complete word, keeping every retained constraint

Begin with X_0(i)=i on all integers. Inductively suppose X_j is an
affine bijection with X_j(i+K)=X_j(i)+K and is q=b^j-sorted. Define

    U_j(i)=X_j(A_q(i)),
    X_(j+1)(i)=U_j(B_q(i))=X_j(H_q(i)).                  (SL6)

All maps in SL6 are affine bijections commuting with translation by K,
so U_j and X_(j+1) remain K-sorted. The identities following SL5 imply
U_j is rq-sorted and bq-sorted. Since X_j is q-sorted and the displacement
in SL5 is a positive multiple of q, X_(j+1) is bq-sorted. This establishes
the induction without fitting coefficients or extrapolating in r.

On X_(j+1), a complete rq pass restores U_j: its chains are increasing
chains of U_j with disjoint r-site blocks reversed. No inversion crosses
one of these blocks. Next the q pass restores X_j by the same argument.
Each pass has exactly choose(r,2) inversions per reversed r-site block,
an infinite interior density of(r-1)/2 per key. Thus each whole level
has interior density r-1, on the same source X_R.

For r=2, the first windows are(0,1,2,3),(3,-2,1,4),(6,7,0,-7), agreeing
with the previous four-chain construction280. The new argument proves
the induction for every r using the two carry cases in SL5.

## 4. A finite-boundary lemma

We use the following elementary locality fact. If an h-chain is both
r-sorted and(r+1)-sorted in chain coordinates, all inversions in it have
chain distance less than F=r(r-1). This follows since every integer
t>=F can be written ar+c with a>=r-1>=c, 0<=c<r, and hence
t=(a-c)r+c(r+1).

The final chain index of a token initially at chain index u is

    u + #{later smaller tokens} - #{earlier larger tokens}.

All tokens counted are within F-1 chain positions of u. The final
displacement has absolute value at most F-1 as well. Consequently if a
finite input and an infinite reference input, both with these retained
orders, agree on[B,N-B), their completed h sorts agree on

    [B+2(F-1)h, N-B-2(F-1)h).                            (SL7)

To see coverage, take a reference output token in the latter interval.
Its reference input position is within(F-1)h; the entire neighborhood
needed to compute its final displacement lies in the agreement interval.
Both displacement counts and the output position therefore coincide.
For the infinite reference these are finite counts, so no choice of an
infinite-order origin or limit is used.

At every actual ladder pass h, the required local r/(r+1) orders hold.
For h=rq, rh=Kq follows from original K-sortedness and(r+1)h=rbq
from the previous bq order. For h=q, rh is the just completed rq order,
while bq remains retained. Thus SL7 applies throughout the finite word.

## 5. Restriction to one finite input and its total cost

Restrict X_R to0,...,N-1, retaining its distinct numerical values or
standardizing them increasingly. It is K/P-sorted. Every ladder gap
at a level j>=R is a multiple of P, so the full higher prefix is inert.

Enumerate the remaining2R gaps as h_1,...,h_(2R) in chronological order,
and put

    B_0=0, B_j=2(F-1)*sum_(ell<=j)h_ell.

By SL7, the finite input before pass j agrees with the infinite one on
[B_(j-1),N-B_(j-1)). Every infinite reversed block that meets the smaller
interval with an additional(r-1)h_j margin is wholly inside this old
agreement interval. The number of positions belonging to complete such
blocks is at least N-2B_(j-1)-2(r-1)h_j. Their inversions are present in
the actual finite input, irrespective of what happens near its ends.
The exact insertion cost therefore obeys

    W_(h_j) >= (r-1)/2 * [N-2B_(j-1)-2(r-1)h_j].         (SL8)

A negative right side is harmless. Set

    S=sum_j h_j=b(P-1)/r.

Summing SL8 and using sum_j B_(j-1)<=4R(F-1)S gives

    W >= R(r-1)N-(r-1)[4R(F-1)+(r-1)]S
      >= R(r-1)[N-8r^2P].                               (SL9)

For the last inequality, S<=(3/2)P, F-1<r², and r-1<=Rr²; the
coefficient is at most(15/2)Rr²<8Rr². Under N>=16r²P this proves SL1.
The same argument applied just to the first2(R-1) noninert passes gives
SL2: use their smaller gap sum and R-1 in the same bound. When R=1 the
statement is vacuous. This explicitly bounds the cost BEFORE achieving
the small anchor b and does not rely solely on the completing router.

## 6. Consequences and limits

Taking R=floor(log_b(N/(16r²))) whenever this is positive gives an
actual merger lower bound of order

    N r log_(r+1)(N/r²).

For r²=Theta(log N/loglog N), the geometric small-anchor prefix alone
costs Omega(N(log N/loglog N)^(3/2)), exceeding the desired merger cost
O(N log N/loglog N) by an unbounded factor. Therefore repeatedly using
the sparse gate296 in this geometric ladder does not achieve the goal.

More generally, in an equal-child completed-barrier recursion with
K(n)=r(n)²=Theta((log n)^a), a>0 fixed, this ladder as the local merger
forces, for total length N=2^H,

    Omega(N H^(2+a/2)/(log H)^2).                         (SL10)

Indeed the top half of the exponent range contains Omega(H/log H)
barrier levels, each local ladder costs at least a constant times
n H^(1+a/2)/log H, and each level's local lengths sum to N. The usual
increasing relabeling of completed child outputs makes all selected
local lower inputs compatible with one original input. Restrict to
square power-of-two arities to have equal integer children; rounding
does not alter the estimates. At K~H/log H the same argument gives
Omega(N(H/log H)^(5/2)).

These are lower bounds for the specified ladder and its completed-barrier
assembly. They do not exclude a different prefix generating b-sortedness,
nongeometric interleaving, or a construction which avoids these barriers.
The lower comes from actual moves; comparisons are at least as large.
The unrestricted matching complexity remains unresolved.
