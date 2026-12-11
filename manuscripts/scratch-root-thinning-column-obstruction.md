# Skipping arbitrary levels cannot rescue a divisor-plus-power column

2026-10-11. Root independent continuation. The previous square-ladder
construction only covered its full geometric ordering. Here exact
per-pass worst densities are compatible on one actual input for every
thinned column. This rules out the proposed cheap merger implementation
under arbitrary omissions and reorderings within a broader specified
alphabet. It does not exclude all Shellsort words, or prove that every
standalone sorting word in this alphabet misses the global target.
No Lean verification is claimed.

## 1. Exact finite-chain setup

Let r>=2. Choose positive integers

    q_0<q_1<...<q_L=P,
    gcd(q_0,r)=1, B_j=q_(j+1)/q_j an integer,
    B_j=1 mod r and B_j>1.                               (TC1)

Start on Fix(r) intersect Fix(P), and execute q_(L-1),...,q_0. Define

    lambda_j=(B_j-1)(r^2-1)/(6r), Lambda=sum_j lambda_j.

The upper from theorem290 applies to every actual q_j-chain: global
r-sortedness implies rq_j-sortedness, and the preceding q_(j+1) sort
supplies B_j-sortedness in that chain. Hence

    max W <= N Lambda.                                  (TC2)

There is an explicit single original input on which

    W >= [N-5rP] Lambda.                                (TC3)

The same bound holds separately for every pass with its lambda_j.
Negative right sides are harmless. Therefore for each fixed finite
chain the exact asymptotic worst move density is Lambda. Inserting any
passes whose gaps are multiples of r does not change moves on this
entry class, since all such passes are always inert.

## 2. An inverse pass with any admissible jump ratio

For a step(q,B), put t=(B-1)/r and

    C=(B-1)(r-1)/2,
    s=q^(-1)i mod r,
    T_(q,B)(i)=i+q[C-(B-1)s].                            (TC4)

C is an integer: r(r-1) is even. The map commutes with translation r.
On each q-chain its chain-index form is

    z -> z+C-(B-1)((z+c) mod r),

where c is fixed for that chain. Since B-1 is a multiple of r, modulo r
this is a translation by C; on each residue it is an integer translation.
It is consequently a bijection on the chain, and on all positions.

For a chain phase s, the number of later smaller values in this map and
the number of earlier larger values are exactly

    L_s=t(r-1-s)(r-s)/2,
    R_s=t s(s+1)/2.                                     (TC5)

Indeed, a later phase s+d without wrap contributes inversions at chain
lags ar+d, a=0,...,td-1; a wrapped phase contributes none. Counting the
earlier phases gives the second formula. Their difference is

    L_s-R_s=C-(B-1)s.

Thus the ordinary insertion rank-displacement formula sends each token
from index z to T(z). If a reference array X is q-sorted, then sorting
X composed with T_(q,B) at gap q restores exactly X. This is a finite
inversion calculation at each token, not an unspecified infinite sort.
The inversion density of this inverse pass is

    (1/r) sum_s L_s=t(r^2-1)/6=lambda(q,B).               (TC6)

Moreover T(i+Bq)-T(i) is q when s<r-1 and q[1+r(B-1)] when s=r-1.
Both are positive multiples of q. Therefore X composed with T is
Bq-sorted whenever X is q-sorted.

## 3. One source for all passes, with controlled finite boundaries

Start with X_0(i)=i on all integers. For j=0,...,L-1 set

    X_(j+1)=X_j composed with T_(q_j,B_j).

Inductively X_j is q_j-sorted and an affine bijection with period r;
X_(j+1) is q_(j+1)-sorted. The descending actual passes restore these
arrays in reverse order. Every stage realizes TC6 on this same source.
Restrict X_L to0,...,N-1 and optionally standardize its distinct keys.

At the q_j pass, retained local r and B_j imply that every chain
inversion has lag below

    F_j=(r-1)(B_j-1).

This conductor follows directly from B_j=tr+1: for an integer ar+d,
0<=d<r, represent it as dB_j+(a-td)r whenever a>=td. The largest missing
integer is F_j-1. Thus the finite locality argument of297 gives an
agreement loss of at most2(F_j-1)q_j at each end of that pass.

The key point is that these losses telescope even when levels are
skipped:

    sum_j F_j q_j=(r-1)sum_j(q_(j+1)-q_j)
                 =(r-1)(P-q_0).                        (TC7)

Before any stage the agreement margin D is at most2(r-1)P. In the
reference array the outgoing q_j-inversion count is periodic in the
physical start position with period r, with mean lambda_j; its longest
span is less than F_j q_j. Restrict starts to
[D,N-D-F_j q_j), so all counted inversions lie in the agreement region.
Dropping at most one period at the end bounds the actual cost below by

    W_(q_j) >= lambda_j[N-2D-F_j q_j-r]
             >= lambda_j[N-5rP].                        (TC8)

For the last inequality one may use the sharper stage-specific margin
D<=2(r-1)(P-q_(j+1)) and F_jq_j<=(r-1)q_(j+1).
This gives 2D+F_jq_j+r<=4(r-1)P+r<=5rP. Summing proves TC3.
Every cost here belongs to the actual successive finite states.

For a fixed chain, comparisons have exact asymptotic worst density
Lambda+L. In a q-chain of an r-sorted input, each of the r residue
subsequences is increasing. After the first occurrence of a residue,
no later member can be a new strict minimum. Hence there are at most
r-1 nonroot minimum records per q-chain. Using the exact insertion
comparison correction yields

    W_q+N-rq <= C_q <= W_q+N-q

when q<N. The O(sum rq) correction is independent of N for a fixed
chain, proving the asserted density. Extra inserted inert passes still
add their own scan costs and do not improve this conclusion.

## 4. Arbitrary thinning of powers cannot reduce the asymptotic density

Set b=r+1, q_0=1, P=b^M. Let selected exponents be
0=e_0<e_1<...<e_L=M, with jumps d_j=e_(j+1)-e_j. Then

    Lambda=(r^2-1)/(6r) sum_j(b^(d_j)-1)
            >= M(r^2-1)/6.                              (TC9)

This follows from b^d-1>=dr; deleting a level strictly increases the
move-density contribution across that interval. This compares the
exact asymptotic worst densities, since both TC2 and TC3 hold.

Thinning does not improve comparison density either. Replacing d unit
jumps by one d-jump changes its density by

    Delta=(r^2-1)/(6r)[b^d-1-dr]-(d-1).

For d>=2, the binomial expansion bounds this below by
(d-1)[d r(r^2-1)/12-1]>=0. Equality occurs only at r=2,d=2;
otherwise the deletion is strictly worse. At fixed top anchor P, the
full power column thus minimizes the leading comparison coefficient
among its thinnings, with only these r=2 two-level ties.

When r is odd and q_0=1, an additional simplification holds: C is a
multiple of r, all q_j equal1 mod r, and each lift preserves the physical
residue. The entire source is independent of the thinning:

    X_L(i)=i+(P-1)[(r-1)/2-(i mod r)].                   (TC10)

Thus for odd r the same affine input simultaneously gives all these
leading thinning costs. For even r the constructed source may depend
on the chosen word, which is allowed in a worst-case lower bound.

## 5. An arbitrary-order alphabet obstruction

Consider ANY fixed word whose gaps belong to

    {positive multiples of r} union {b^j:j>=0}, b=r+1,

and which contains gap1. It need not have decreasing order, and may
repeat gaps or insert any number of r-multiple passes. Fix an integer
M>=1 such that P=b^M<=N/(10r).

On our r-sorted source, all r-multiple passes are inert forever.
A power b^e which is not a new strict minimum among previous power
passes is also inert: it is a multiple of a previously completed gap,
whose sortedness is preserved. All powers at least P are initially
inert as well. The effective word therefore consists exactly of a
descending selection of powers below P, ending at1. Introduce P as
the top entry anchor and apply TC3 and TC9. This proves

    max_(Fix(r^2)) W_word >= N(r^2-1)M/12.               (TC11)

The source actually lies in the smaller class Fix(r), hence also in
Fix(r²). The result allows arbitrary omissions and reordering within
the alphabet. It also lower-bounds comparisons.

For a word required only to produce b-sortedness on all Fix(r²) inputs,
the corresponding lower is N(r²-1)(M-1)/12. Such a word must contain
b or1. Otherwise every power gap is at least b², and the mean-centered
affine map TC4 with q=1,B=b² is fixed by every allowed pass (it is r/b²
sorted) but is not b-sorted. Its finite restriction exhibits the
failure once the relevant positions fit. The actual input lengths
under P<=N/(10r),M>=2 are more than sufficient. If b or1 occurs,
truncate at the first new minimum power at most b and apply the same
proof with bottom anchor b or1. The rest of the word cannot erase
already incurred work.

At r²=Theta(logN/loglogN), TC11 has order
N(logN/loglogN)^2 already for this restricted-input merger or its
small-anchor prefix. It is therefore too large for the desired local
merger cost NlogN/loglogN. Under the completed-child recursive assembly
with this critical arity, costs can be sewn on one input and give
Omega(N(logN/loglogN)^3). For K=r²=Theta((logN)^a), a>0, the analogous
global bound is Omega(N(logN)^(a+2)/(loglogN)^2).

The alphabet restriction is essential. In particular this theorem
does not exclude a prefix using useful increments which are neither
multiples of r nor powers of r+1; nor does it exclude arbitrary
nondivisor histories or resolve the all-word goal. It identifies what
must change after deleting and reordering the old columns fail.
