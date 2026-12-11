# A nonzero residue class survives the large-gcd filter

2026-10-28. Full-prefix lower for SOME words in the GF filtered support.
This does not invalidate its mean bound or prove a lower for every word.
It shows that the maximum over its support still has order N^(3/2).
All inputs below are ordinary finite permutations, ranked only once.

## SC1. Target calendar and a different residue class

Use the GF production K=2^16,H_f=2^480, calendar and conditional rule
gcd(previous_anchor,q)^3<=h. For sufficiently large N, choose D to be
the largest power of two at most sqrt(N/(1024K)), with D>=H_f. Then

    1024K D²<=N<4096K D²,
    D>=sqrt N/(64sqrt K).                            (SC1)

Let t be the first index with h_t<=64KD. The actual cooling gives

    32KD<h_t<=64KD, h_t>=H_f.                        (SC2)

Let c be the least multiple of5D such that c-3>=h_t. The candidate
q_t=c-3 belongs to J(h_t): c-3<h_t+5D, whereas that band has width
at least32D. Its companion is g=c-5. In particular c<2h_t<=128KD
and N>=4Dg. Every quantity here is fixed by N before the word draw.

The event now sought is that every earlier anchor belongs to the NONZERO
class q congruent -3 mod D, and the target anchor is exactly c-3.
Such anchors are odd and coprime to D. The gcd filter does not directly
exclude this class. The next two sections prove there are enough legal
choices along EVERY preceding history in that class.

## SC2. Nearby coset anchors automatically have small gcd at the lower scales

For consecutive temperatures u,h with h=floor(Ku/(K+1))-2, a previous
anchor p satisfies p<u(1+1/K), and a current candidate q>=h. Since
u<(1+1/K)(h+3), K>=4 and h is in the production range,

    0<p-q<4h/K.                                    (SC3)

If p,q are both -3 mod D, their difference is a multiple of D. Also
gcd(p,D)=1 because p is odd and D is a power of two. Consequently

    gcd(p,q) divides (p-q)/D,
    gcd(p,q)<=4h/(KD).                              (SC4)

Thus EVERY candidate of this class passes the filter whenever

    64h²<=(KD)^3.                                  (SC5)

This condition includes the target region h<=64KD, since KD>=2^496
and SC5 there needs only KD>=2^18. In particular the predetermined
target c-3 passes the filter after EVERY allowed coset prefix.

## SC3. At the higher scales, at least half of the coset candidates pass

Let M_C be the number of q congruent -3 mod D in J(h). At every stage
through the target, h>32KD, so elementary interval counting gives

    M_C>=h/(KD)-2>=h/(2KD).                         (SC6)

If a candidate is rejected, a divisor d of p with d>h^(1/3) divides q.
Since p is odd and D is a power of two, every such d is coprime to D.
Divisibility by d has period d in the ordered arithmetic progression
Dm-3. The existing proved divisor bound tau(p)<=2^24 p^(1/4), with
p<4h, therefore bounds the rejected fraction WITHIN this coset by

    2^25 h^(-1/12)+2^26 KD h^(-3/4).                 (SC7)

In the range not covered by SC5, h>(KD)^(3/2)/8. Substitution into SC7
bounds it by

    2^30(KD)^(-1/8)<=2^(-32)<1/2.                  (SC8)

Hence at every stage either ALL coset candidates are allowed (SC5), or
at least half are allowed (SC8). The first anchor has no gcd restriction
and trivially satisfies the same lower count. This proves full-prefix
feasibility for arbitrary production sizes, not merely sampled cases.

## SC4. One fixed original holds all these previous nondivisor passes

Write A=c/5, which is an even multiple of D. For every integer i put

    j_i=(-i) mod D, 0<=j_i<D,
    Y_i=i-A*j_i+A(D-1)/2.                            (SC9)

These keys are distinct integers: modulo D their residues equal i plus
a common constant, and Y_(i+D)=Y_i+D. Restrict to positions0,...,N-1
and rank these original keys once, producing the ordinary permutation x.

For a physical lag ell congruent -s mod D, with s=3 or5, the phase
advances by s. The raw key difference is ell-A*s unless the phase
wraps, in which case it has the additional positive term AD.

All earlier anchors are Dm-3 and exceed the target c-3. They therefore
exceed it by at least D. Their companions Dm-5 exceed c because D>5.
For anchors the required slope is3A; for companions it is5A=c. Both
types are strictly ordered in the SAME original x. The target anchor
c-3 is also ordered, since (c-3)-3A=2A-3>0.

Consequently the actual complete prefix, INCLUDING the target anchor,
fixes x exactly. Its moves are zero, while comparisons and scans are
paid. No current image is installed after the prefix and no condition
is inferred from gcd1 alone.

At the target companion g=c-5, whenever j_i+5k<D,

    Y_(i+kg)-Y_i=-5k<0.                              (SC10)

These remain ordinary rank inversions after the single initial ranking.
They are simultaneously realized by all applicable physical pairs.

## SC5. The charged pass and the sharp maximum over the filtered support

Take M=floor((N-Dg)/D) complete D-blocks of starting sites. Since
N>=4Dg, M>=N/(2D). For each block, use all D/2 phases j<D/2 and
1<=k<=floor(D/10). Then j+5k<D, and all endpoints stay in the finite
array. Because D>=H_f>20, this supplies at least D²/40 inversions per
block. Thus the actual complete g-pass pays

    W_g>=ND/80.                                     (SC11)

Every later legal sorting suffix retains this already paid cost. By
SC1 it is Omega(N^(3/2)). SC2--3 prove the specified event has positive
probability, so such a word genuinely belongs to the GF support.
Combining with GF's inherited O(N^(3/2)) ceiling, for all sufficiently
large N,

    max_(w in GF support) max_x J(w,x)=Theta(N^(3/2)),
    J=W,C,TOTAL.                                    (SC12)

Scans separately remain Theta(NlogN). SC12 is a MAXIMUM over supported
words, not a lower bound on each supported word. It does NOT determine
the minimum over the support, the cost of the offline mean-minimizing
member, or the unrestricted optimum. The original GF construction and
its pointwise mean proof remain valid.

## SC6. A growing-order risk obstruction also survives

The original x depends only on N,D,c, not on previous random choices.
Condition on any earlier history whose anchors remain in the coset.
By SC6--8 the number of allowed coset candidates is at least h/(4KD).
The total number of allowed band candidates is no more than the total
odd band count, at most h/K. Thus the actual CONDITIONAL probability
of continuing the coset is at least1/(4D).

At target, every coset candidate is allowed and its prescribed anchor
has probability at least1/(33D), since |J(h_t)|<=32D+1. With r=t+1,
the chain rule, NOT independence of GF anchors, gives

    Pr(E_N)>=(4D)^(-t)/(33D)>=(33D)^(-r).            (SC13)

The unchanged calendar gives r=Theta_K(log N). For the integer
p_N=2r, the SAME original therefore has

    ||TOTAL(w,x)||_(p_N)
       >=(ND/80)/sqrt(33D)
       =Omega_K(N^(5/4)).                           (SC14)

Hence the unchanged filtered law cannot satisfy a uniform
O(p_N N log N) bound at these growing orders. This does not exclude
NlogN moments at every fixed order. It also does not contradict the
fixed-d L-infinity theorem: here d=D grows like sqrt N.

## SC7. Verification and resulting construction obligation

The independent audit creates three finite originals and ranks each
once. It executes99 held complete prefix passes,3 charged passes, and
one entire completion. Target moves are independently checked by the
exact finite phase-lag count, not by the sorting routine itself. The
largest calibration has N1,048,576 and charges2,798,742 successful shifts
at its target. Its larger suffix is not reported as executed.

It also checks223 genuinely adjacent production-scale block instances,
113 in the automatic low regime and110 in the high regime, plus the
exact integer constants ensuring the two-regime proof. These are local
schedule/count checks; the whole production-size prefix existence is
the analytic induction SC2--3. No astronomical arrays are claimed to
have been run. All checks pass.

The filter eliminates common divisors of anchors but not their coherent
nonzero residue classes. A stronger construction must control those
classes or pay the resulting joint ordinary-rank history. Merely citing
small pairwise gcd is insufficient. The full all-schedule matching
objective remains active and unresolved.
