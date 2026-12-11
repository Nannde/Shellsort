# An order-free universal move/support/scan tradeoff

2026-10-14. Root working alone. Analytic deduction from sections 370/372;
not Lean-verified. Its asymptotic comparison and logarithmic-pass
consequences recover classical Poonen-order obstructions. No priority
claim and no matching solution of the unrestricted movement problem.

## Exact local necessary condition

Let Q be any fixed legal sorting word on N distinct keys, and S its
entire support. Gaps may occur in arbitrary order and repeat. Suppose
the uniform worst-case successful-shift bound is W_Q^* <= N U, U>=1.
Put A=ceil(32768 U), an integer >=32768.

For every integer d>=16 with dA<=N, apply section372 with M=d-1 and
E={g in S:g>=d}. The only possible zero-allowance gap is g=d, which
leaves k=gcd(d,d)=d; absence also gives k=d. All g>=d floor(A/2)+1
are height-free. Active gaps are exactly

    H(d) = S intersect (d, d floor(A/2)].

One may remove the exact-phase multiples of d, as allowed in section370:

    H_*(d) = {g in H(d): d does not divide g},
    L_*(d) = product over H_*(d) ceil(A / floor((g-1)/d)).

The sufficient common-source condition is d>=16 L_*(d). If it held,
section372 would give one actual input with

    W_Q(x)/N >= dA/[8192(2d-3)] > A/16384 >= 2U,

a contradiction. Thus, simultaneously for EVERY such d,

    L_*(d) > d/16.                                      (1)

Every factor is an integer at most A. With r_*(d)=|H_*(d)|, condition(1)
implies

    A^r_*(d) > d/16,
    r_*(d) > log(d/16)/log A.                            (2)

The weaker version counting all H(d) is also valid. Multiples of d do
not help supply this necessary constraint. This is a sufficient-source
contrapositive; failure of a certificate does not prove a move upper.
There is no separated-cut or descending-order assumption.

## Disjoint windows: count constraints, not costs of different inputs

Let L be the largest nonnegative integer with 16 A^L<=N. When N<16,
define L=0. If L=0 the following count is vacuous. For j=0,...,L-1,
choose d_j=16 A^j. Each d_j A<=N. Formula(2) gives

    |H_*(d_j)| >= j+1.

These windows are disjoint: the jth upper endpoint is
d_j floor(A/2) < d_j A=d_(j+1), and the lower endpoint is open.
Moreover, every gap counted lies <=d_(L-1) A/2=8A^L<=N/2.
Consequently, if s=|S intersect {1,...,floor(N/2)}|,

    s >= sum_(j=0)^(L-1) (j+1) = L(L+1)/2.              (3)

This sums requirements on ONE fixed support resulting from ONE
uniform all-input cost bound. The witnesses at different d may be
different; their move costs are NOT summed. Arbitrary early small
passes, repetitions, and later large passes were already paid in372.

## Deterministic scan payment and exact inversion of the tradeoff

Every complete insertion pass at gap g makes at least N-g key
comparisons, on every input. Since each distinct g in S occurs at
least once, the comparisons C_Q(x) obey, for every input x,

    C_Q(x) >= sum_(g in S)(N-g) >= Ns/2 >= N L(L+1)/4.   (4)

The first inequality is only a baseline; it is not an exact comparison
formula. Repeated passes may increase it further. No inequality here
claims that these scans are successful shifts.

Set t(s)=floor((sqrt(8s+1)-1)/2), equivalently the largest integer t
with t(t+1)/2<=s. Formula(3) gives L<=t(s). The definition of L and
N<16 when necessary then give the explicit tradeoff

    N < 16 A^(t(s)+1),
    U > (N/16)^(1/(t(s)+1)) / 32769.                    (5)

The ceiling is paid by A<=32768 U+1<=32769 U for U>=1. The strict
inequality in(5) includes the exact endpoint N=16A^integer.
For p actual passes, s<=p and t(s)<=sqrt(2p), so also

    U > (N/16)^(1/(sqrt(2p)+1)) / 32769.                (6)

This recovers a worst-move exp(Omega(sqrt(log N))) obstruction when
p=O(log N), already classical (Poonen Theorem3); it is not newly
claimed. Arbitrary-pass move-only optimality remains open.

If V=C_Q^*/N, then s<=2V by(4), yielding

    N < 16(32769 U)^(2sqrt(V)+1).                       (7)

Since W_Q^*<=C_Q^*, one may take U=V when V>=1. Formula(7) implies
V=Omega((log N/log log N)^2). This independently recovers the order
of the classical universal comparison obstruction; it does not improve
Poonen or close the gap to Pratt's O(N log^2 N).

## Implication for an N log N movement design

If W_Q^*=O(N log N), then A=O(log N), and
L=Theta(log N/log log N). Thus (3) forces

    distinct gaps <=N/2: Omega((log N/log log N)^2),
    scans on EVERY input: Omega(N(log N/log log N)^2).

An unrestricted successful-shift design could still have that many
passes and mostly unsuccessful comparisons. No super-NlogN universal
movement lower follows from this support count alone. The hard escape
is now rich effective support with low successful traffic, rather than
the order of a sparse support.

## Secondary average-case direction: scope check

The user's newly authorized secondary direction is the existence of
O(N log N) expected TOTAL time on a uniformly random permutation.
The hypothesis of(1)-(3) is a uniform worst-move bound. It cannot be
replaced by E[W]<=NU on the basis of a single exceptional source.
Therefore the universal support necessity derived here does not
exclude the average-case target. Only the deterministic scan baseline
sum_(passes)(N-g) transfers directly to expectation.

Any average-time positive construction must pay that deterministic
baseline within O(N log N). If such a construction existed, it could
not simultaneously have worst moves O(N log N), by(3)-(4). More
quantitatively, average C<=cN log N implies s<=2c log N and hence,
using(5) with U=max(1,W_Q^*/N), worst moves >=N exp(Omega(sqrt(log N))).
This is conditional coexistence of fast average time with slow worst
inputs, not an average lower or an impossibility proof. Standard time
includes comparisons, so the implication from expected time is valid.

## Independent verification boundary

The matching standalone verifier independently checks exact active
window endpoints, phase-exact omission, bin/count implications,
disjoint packing, ceiling arithmetic for rational U, integer inversion
of the triangular support law, and finite common-source histories with
nonmonotone orders and repetitions. Its synthetic supports demonstrate
the weakness of using count alone; they do not provide cost upper
bounds. All-N source existence and preservation are explicitly reused
from370/372. The verifier does not import any old verifier or laboratory.

Completed independent run: 560 endpoint cases, 2744 local count
implications, 468 disjoint-window checks, 10001 exact triangular inverse
checks, and 5040 rational-ceiling checks. Four genuine finite whole
histories paid 22989767 shifts and 23530290 key comparisons over60
passes, with28 permanently inert large passes and360 held-order checks.
Each begins with an active d-1 pass. A draft test using d/2 was corrected:
that gap may have exact-zero character phase and hence need not act.
This was a test-fixture assumption, not a change to the analytic theorem.
