# A sparse, fully paid compiler for iterated 2/3-ready closure

2026-10-27. Continued from PD. This gives an explicit all-size word for a
bounded number of complete ready-closure layers, including every real
pass and scan. Its O(2^k) price can buy a polynomial-in-log(H) conductor
contraction cheaply. It does not yet buy a fixed exponent contraction at
a subquadratic-logarithmic fee.

Priority: numerical-semigroup quotients and fundamental gaps are standard;
see Elizeche--Tripathi (2021),
https://web.iitd.ac.in/~atripath/publications/FGaps.pdf , especially the
definition, Lemma1 and the two-generator Theorem3 (crediting Rosales2005).
No novelty claim is made for the quotient operation or its iteration.
The balanced staircase calculation below is derived here for the paid
compiler. A comprehensive priority claim for that calculation is not made.

## IR1. The abstract state, separated from its physical acquisition

For a true retained semigroup S, include 0 and define

    T(S)={x>=0:2x,3x belong to S}=S/2 intersection S/3.

This is an additive semigroup containing S. Induction gives

    T^k(S)= intersection_(a=0..k) S/(2^a3^(k-a)).       (IR1)

If S has conductor C, T^k(S) has conductor at most ceil(C/2^k), because
every multiplier on the right is at least 2^k. IR1 is an abstract state
identity, not a license to add its elements without real passes.

Start from the actual original S_0=<H,H+1>, H>=2. Let b=H+1, and set

    M_k={2^a3^(k-a):0<=a<=k},
    f_k(t)=min_(m in M_k) floor(mt)/m.

We use f_0(t)=floor(t) and f_k(t+1)=f_k(t)+1. The exact Apéry minimum
of T^k(S_0) in residue r modulo H, 0<=r<H, is

    w^k_r=b r-H floor(b f_k(r/H)).                    (IR2)

Proof. Write an integer in that residue as x=b r-Hq. For a multiplier m,

    mx=b(mr mod H)+H[b floor(mr/H)-mq].

The first term is the exact original Apéry representative of its
residue. Therefore mx belongs to S_0 if and only if
q<=floor(b floor(mr/H)/m). Minimizing these integer upper bounds over m
gives floor(b f_k(r/H)). This proves IR2, including r=0.

## IR2. Exact binary recursion of the floor envelope

For k>=1, write N=3^k and g_k(t)=f_(k-1)(2t)/2. For 0<=t<1,

    f_k(t)=g_k(t), except on
    [1/2, 1/2+1/(2*3^k)), where
    f_k(t)=1/2-1/(2*3^k).                            (IR3)

In particular f_k has exactly

    J_k=2^(k+1)-2                                  (IR4)

distinct jumps in (0,1). All their rational positions and values can be
constructed recursively with O(2^k) arithmetic and no H-sized array.

Proof of IR3. The even multipliers in M_k give exactly g_k, and its one
remaining multiplier gives floor(Nt)/N. In the cell
n/N<=t<(n+1)/N, the even constraint indexed by a>=1 is everywhere at
most n/N whenever

    (2^a n mod 3^a)<=3^a-2^a.                       (IR5)

Indeed the largest integer floor(2^a t N/3^a) in that half-open cell is
ceil(2^a(n+1)/3^a)-1, which is at most floor(2^a n/3^a) exactly under
IR5. Divide by the actual multiplier 2^a N/3^a.

The only n modulo 3^k for which IR5 fails for EVERY a=1,...,k is

    n=(3^k-1)/2.                                   (IR6)

For induction, failure through a-1 forces n to be the central residue
modulo 3^(a-1). Among its three lifts modulo 3^a, the central lift has
remainder 3^a-2^(a-1) after multiplying by 2^a, which is above the
threshold 3^a-2^a. The other two remainders are
3^(a-1)-2^(a-1) and 2*3^(a-1)-2^(a-1), both at or below that threshold.
The a=1 assertion is immediate. This proves IR6.

Outside the central cell, IR5 supplies an even constraint no larger than
the odd one, so the latter is redundant. Within the central cell but
below t=1/2, the smallest even multiplier gives
g_k(t)<=1/2-1/2^k<=1/2-1/(2N), again making the odd constraint redundant.
On the remaining half-cell, all even constraints are at least 1/2 and
the 2^k constraint is exactly 1/2, so g_k(t)=1/2, while the odd constraint
is 1/2-1/(2N). This proves precisely IR3.

For IR4, scaling the two periods of f_(k-1) gives 2J_(k-1) old jumps
and the period-boundary jump at 1/2. IR3 changes the value of that
boundary jump and adds one additional jump at 1/2+1/(2N). There are no
other old jumps inside this latter interval: the first positive jump
of f_(k-1) is at 1/2^(k-1), inductively. Thus
J_k=2J_(k-1)+2, J_0=0, proving IR4.

## IR3. Convert every staircase layer to an actual matching word

Suppose the actual current retained semigroup is exactly T^(k-1)(S_0).
Form the finite index set

    R_k={ceil(H*t): t is a jump of f_k, ceil(H*t)<H}.

Repeated indices are retained once. For each r in R_k, request the actual
positive gap w^k_r from IR2. Skip it only if it belongs to the CURRENT
true semigroup; otherwise execute one complete-insertion pass and retain
it. Every such gap belongs to T^k(S_0), so its genuine double and triple
belong to T^(k-1)(S_0) and are held before the pass. Every executed pass
is therefore matching and costs TOTAL<=3n, scans<=n.

After this finite word, the retained semigroup is EXACTLY T^k(S_0).
For proof, between successive indices in R_k the value
floor(b f_k(r/H)) is constant. IR2 then shows that each intervening
Apéry minimum is a nonnegative (H+1) translate of the preceding selected
minimum. Before the first jump it is simply b*r, already held from the
original entry. Adding nonnegative H multiples covers the whole target
semigroup. Conversely every added gap lies in T^k(S_0), which is already
an additive semigroup, so the result contains no gap outside it.

This implements the abstract iteration by a literal fixed word. All
indices, gaps and membership omissions are arithmetic decisions fixed
before seeing numeric input. The first acquisition of Fix(H,H+1)
remains the actual outer sorter's separately paid entry.

There are at most J_k physical passes in layer k. Consequently after K
layers the full conditional word has

    P_K<=sum_(k=1..K)(2^(k+1)-2)=2^(K+2)-2K-4,
    TOTAL<=3n P_K, scans<=n P_K,
    conductor<=ceil(H(H-1)/2^K).                     (IR7)

No free near-H table, signed physical gap, or unexecuted parent appears.
All semigroup equalities concern the actual completed word.

## IR4. Quantitative use and the remaining rate problem

For any fixed A>0 take K=ceil(A log_2 h), H=2^h. IR7 gives a true
O(n h^A) conditional fee and a conductor at most

    H(H-1)/h^A+1.

In particular a linear-logarithmic paid preprocessing can reduce the
PST entry's conductor by a factor of order h. This is a uniform
all-size bound, not an empirical speedup. It may be prepended to RK or
variable-base positive acquisition: its real final semigroup only makes
their old positive witnesses more available.

For the needed fixed output exponent alpha<2, however, merely applying
IR7 until its displayed bound reaches H^alpha requires
2^K of order H^(2-alpha). The proved fee then grows as a positive power
of H. This does not prove a lower bound on better selective layers or
on general ready schedules; it states the limitation of this particular
complete-layer price theorem. A successful next step must select a
small subset of its translates with a stronger root/output certificate,
or use this actual preconditioned state to lower the subsequent joint
RK fee. No final subquadratic-logarithmic rate is asserted.

## IR5. The physical scale of a shallow preprocessing block

Every positive jump of f_k has deficit

    t-f_k(t)=1/(2^d3^l),  d+l=k+1, d>=1,l>=1.

This follows directly from IR3: its two new central jumps have d=1,l=k,
and a scaled inherited jump increases d by1. Between jumps the deficit
only increases. Before the first positive jump, IR2 gives the old held
multiple b*r. It follows that every NEW gap of T^k(S_0) has physical size

    x>=H(H+1)/(2*3^k).                             (IR8)

Indeed first apply IR2 to a new Apéry minimum, using
w_r=Hb(r/H-f_k(r/H))+H*frac(b f_k(r/H)); every other new element is a
nonnegative H translate. If k=O(log h), IR8 is H^2/poly(h).

Consequently adjoining this shallow complete block cannot change
positive membership at distances below IR8. In particular it cannot
directly certify the 2- or 3-parent of a target g with
3g<H(H+1)/(2*3^k). A later smaller-gap acquisition must still execute a
real descent chain; the shallow preprocessing can help its larger
ancestors but is not itself a small-gap first table. This is a scale
statement for this specific IR block, not a lower bound on other
chronologies or on the eventual cost of a selective new construction.
