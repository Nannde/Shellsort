# Complete-sort contraction classifies continuous span-only kernels

Root continuation, 2026-10-11. This is an all-finite-numerical-input theorem.
It concerns a fixed, continuous, translation-invariant key-distance kernel;
it is not a classification of general two-endpoint, rank-node, temporal,
or history-dependent potentials. It is not Lean verified.

Let phi:[0,infinity)->[0,infinity) be continuous with phi(0)=0. Define

    F_L^phi(x) = sum_{0<=i<i+L<N} phi((x_i-x_(i+L))_+),
    Phi_d^phi(x) = sum_{k>=1} F_(kd)^phi(x).

Then the following are equivalent:

1. For every finite numerical x and all positive d,q,
   Phi_d^phi(Q_q x)<=Phi_d^phi(x).
2. phi is convex.

If (2) holds, the stronger separate physical-lag statement
F_L^phi(Q_q x)<=F_L^phi(x) holds for every L,q.

## Necessity: one seven-site midpoint template

For u>=0,t>0, use

    x=[u+t,-1,t,u+2t,u+3t,0,u+4t], d=2, q=3.

The q chains at residues zero and one are already increasing. The only
q inversion exchanges sites 2 and 5, with keys t and zero. Before the
pass, the only d-chain descents have spans u and u+2t. Afterwards they
have spans u+t and u+t. Consequently

    Phi_2^phi(x)=phi(u)+phi(u+2t),
    Phi_2^phi(Q_3x)=2phi(u+t).

Universal complete-pass contraction forces midpoint convexity at every
nonnegative interval. Continuity turns midpoint convexity into convexity.
Ties when u=0 cause no difficulty because phi(0)=0.

The seven-site argument also explains the concave-weight births: the
pass balances two unequal positive spans while preserving their sum.
A strictly concave kernel increases under this balance. This derivation
is analytic and does not depend on random or exhaustive discovery.

## Sufficiency: Monge rearrangement with translated active intervals

A nonnegative convex phi with phi(0)=0 is nondecreasing: for 0<a<b,
phi(a)<=a phi(b)/b<=phi(b). Therefore psi(z)=phi(max(z,0)) is convex on
the real line. The oriented kernel K(a,b)=psi(a-b) is submodular/Monge:
for a<=a' and b<=b',

    K(a,b)+K(a',b') <= K(a,b')+K(a',b).

For example, this follows by comparing equal-length increments of the
convex function psi at ordered locations. Repeated uncrossing implies
that, for any two equally long numerical vectors A,B, pairing their
increasing rearrangements minimizes sum K(A_i,B_i) over all pairings.
Sorting A and B simultaneously thus cannot increase that sum.

For a fixed finite x, choose numerical padding keys ell<min(x) and
U>max(x); extend x to Z by ell on the left and U on the right. Complete
q sorting on this padded sequence is well defined: on each chain the
finite active keys sit between sorted padding keys, and sorting only
those active keys gives the ordinary finite q-sort on [0,N). Outside
that active interval the padded output stays unchanged.

Let T_Lx at site i be x_(i+L), with its ACTIVE INTERVAL also translated
to [-L,N-L). Padded complete sorting commutes with this translation.
Use a sufficiently large common finite interval W containing both
active intervals. Sorting the restrictions of x and T_Lx independently
inside each common q-residue chain agrees, at every site of W, with
their intrinsic padded outputs: sorted ell and U entries bracket all
active values in both sequences.

On each q-residue chain in W, apply simultaneous Monge rearrangement to
the paired endpoint vectors x_i and (T_Lx)_i. Summing gives

    sum_(i in W) K(Q_qx_i,Q_q(T_Lx)_i)
       <= sum_(i in W) K(x_i,(T_Lx)_i).

Translation commutation identifies the left side as the fixed-lag
functional of Q_qx. Ordered padding creates no additional descent at
any i outside [0,N-L): x_i is ell if i<0, or x_(i+L) is U if i+L>=N.
Hence both sums are exactly their finite F_L functionals. This proves
separate lag contraction. Sum the finitely many kd lags to prove (1).

This argument is about COMPLETE sorts; arbitrary individual q-adjacent
swaps need not contract the same lag functional.

## Capacity consequence for unit-payment normalization

Suppose phi(1)>=c>0. Convexity and phi(0)=0 give phi(k)>=ck for every
integer k>=1. On the reverse rank permutation x_i=N-1-i,

    Phi_d^phi(x) >= c sum_(1<=k<=floor((N-1)/d)) (N-kd)kd.

For 1<=d<=N/2, restrict to K=floor(N/(2d)) terms. Since K>=N/(4d),

    Phi_d^phi(x) >= c N^3/(64d).

Linear phi attains O(N^3/d), so within this universal monotone span-only
class, convex normalization cannot reduce the cubic initial rank-span
capacity while giving a fixed positive value to an adjacent-rank pair.

This is a restricted capacity obstruction. It does not rule out changing
kernels over time, charge budgets rather than pure monotonicity, nonlinear
rank-node states, exterior mixed terms, actual lineage, or a better gap
word. No optimal Shellsort bound follows from it.


## A broader necessary capacity condition for fixed endpoint kernels

Let K(a,b)>=0 be a fixed numerical endpoint kernel, with K(a,b)=0 for
a<=b. No translation invariance or continuity is assumed. Suppose
sum_(d|j-i) K(x_i,x_j) contracts under every complete q-sort for every
finite numerical array, INCLUDING arrays with ties.

For ell<a<b<c<U<U2, use the seven-site input

    x=[b,ell,b,c,U,a,U2], d=2,q=3.

The only q inversion exchanges sites 2 and 5. The only initial d-chain
inversion has weight K(c,a). Afterwards there are precisely two, of
weights K(b,a) and K(c,b). Thus universal contraction forces

    K(c,a)>=K(b,a)+K(c,b).

Inducting along integer keys gives K(j,i)>=sum_(r=i)^(j-1) K(r+1,r).
If all adjacent integer pairs have weight at least c0>0, the same reverse
rank lower capacity c0 N^3/(64d) follows for 1<=d<=N/2.

The tied-array premise is essential to this exact proof. For a continuous
K, distinct-key inputs approaching the tied gadget recover the condition
by a limit. Arbitrary discontinuous kernels that are defined only on
rank-compressed distinct permutations, or depend on N/current rank nodes,
are not classified by this argument. A fixed kernel that is required to
handle tied numerical inputs is covered even when it is discontinuous.
This is a necessary condition, not a full general-K characterization.
