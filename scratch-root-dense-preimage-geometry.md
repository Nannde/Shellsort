# Dense passes: exact identity fibers and a convex-gap persistent source

2026-10-11. Root independent investigation. Two complementary statements
clarify dense histories: an identity-output preimage can be rigid even
when a pass is costly on other outputs; and a full dense convex column
can still admit one source paying every pass. Neither is an all-word
optimality theorem. No Lean verification is claimed.

## 1. Exact arithmetic of the identity-output affine fiber

Fix r>=2 and q coprime to r. Consider mean-zero affine bijections
X(i+r)=X(i)+r whose complete q-sort is the identity on Z. These are
exactly the maps

    X(i)=i+q*u_s, s=q^(-1)i mod r,                       (DG1)

where u_s are integers, sum_s u_s=0, and s -> s+u_s mod r is a
permutation. Necessity follows since a q-sort preserves each token's
physical residue modulo q. Conversely DG1 permutes each q-chain with
bounded displacement; mean zero on one phase cycle fixes the index
origin after sorting. Equivalently its earlier-larger/later-smaller
counts send every token to its value-index, as in the exact affine
inversion ledger230. No infinite enumeration of swaps is required.

More explicitly, in one q-chain write the value-index bijection as
Y(z)=z+u_(z+c mod r). The index z+L_z-R_z obtained by counting its
finitely many inversions differs from Y(z) by a common integer constant:
differences of these indices count the same intervening integer values.
Over one period, sum L_z=sum R_z, because every periodic inversion class
has one start and one end. Together with sum u=0 this makes the common
constant zero. This proves the converse directly and fixes the origin.

For an additional retained gap p>0, put

    d=q^(-1)p mod r, a=ceil(p/q)-1.

Substitution gives the exact condition

    X is p-sorted iff u_(s+d)-u_s >= -a for every s.      (DG2)

Thus this fiber is governed by integer difference inequalities plus
the residue-permutation condition. The magnitude of q and p enters
only through a and d. This describes the IDENTITY fiber, not all
possible outputs of the same pass.

## 2. Dense equal-residue rigidity versus opposite-residue cost

Assume q<p<2q. If p=q mod r, then d=1 and a=1. DG2 says
u_(s+1)-u_s>=-1. Equality would make s+u_s and (s+1)+u_(s+1)
equal modulo r, contradicting the permutation condition. Therefore
u_(s+1)>=u_s cyclically. All u_s are equal and mean zero forces

    u=0.                                                (DG3)

So the only p-sorted preimage of identity in this affine class is the
identity itself. A construction demanding that particular output
would wrongly see no source at this step.

This rigidity is sharply arithmetic. Let r=2m+1 be odd and suppose
p=-q mod r while still q<p<2q. Put u_s=s-m. The residues s+u_s=2s-m
are a permutation, mean u=0, and u_(s-1)-u_s is -1 except at the wrap.
Thus DG2 holds. The actual q-pass restores identity with positive
periodic move density

    lambda=m(m+1)/(2r)=(r^2-1)/(8r).                    (DG4)

Indeed at q-chain lag ell, only ell=1,...,m can invert, and precisely
ell starting phases wrap and invert. The total per r positions is
sum_(ell=1)^m ell. This costs Theta(Nr) on long finite restrictions,
even for p/q arbitrarily close to1: take q=kr+1 and p=q+r-2, k->infinity.

For these concrete q,p and N=rM with M>=mk+1, the finite count is

    W_q=M*m(m+1)/2
         -k*m(m+1)(2m+1)/6-m(m+1)/2.                   (DG5)

For each ell the admissible initial positions number
ell*(M-ell*k-1); summing proves DG5. This is an actual finite insertion
cost, not merely a periodic density extrapolation.

## 3. The rigid fiber does not mean that every dense equal-residue pass is cheap

For example r=5,q=6,p=11, the affine input with displacement window
(5,-5,0,0,0) is r/p-sorted. Its q-pass makes one move per period and
ends at displacement window(1,-1,0,0,0), not identity. Thus DG3 is
consistent with a nonzero cost. The following whole-history theorem
gives much larger compatible examples and removes the ratio>=2
hypothesis of300 for a dense family.

## 4. A persistent source for every convex congruence-1 gap chain

Let r>=2 and choose q_0=1<q_1<...<q_L=P, all congruent to1 modulo r.
Suppose the increments delta_j=q_(j+1)-q_j are nondecreasing:

    delta_0<=delta_1<=...<=delta_(L-1).                  (DG6)

There is no lower bound greater than1 on successive ratios. Define

    a_0=0, a_(j+1)=2q_j-a_j,
    e_j=q_j-a_j, X_j(i)=i+a_j[(r-1)/2-(i mod r)].        (DG7)

The key exact recurrence is e_(j+1)=delta_j-e_j. Since e_0=1 and
delta_0>=r>=2, e_1 lies strictly between0 and delta_0. If
0<e_j<delta_(j-1), then DG6 gives0<e_(j+1)<delta_j. It follows that
0<=a_j<q_j throughout. Positivity of a_(j+1) follows independently
from a_j<q_j. All amplitudes are even and alternate modulo r between
0 and2, so X_j is an integer affine bijection even when r is even.

Exactly as in300, the map

    T_q(i)=i+q[r-1-2(i mod r)]

reverses r-site q-chain blocks and satisfies X_(j+1)=X_j composed T_qj.
Because X_j is q_j-sorted, the actual descending q_j pass restores
X_j with interior cost density(r-1)/2. All L stages use the same X_L.

More generally DG6 is only a sufficient condition: the exact positivity
test is e_j>0 at every stage of the explicit recurrence. Thus the
construction may be certified for other specified chains without a
uniform spacing estimate; no claim is made that the test covers every
word or every possible inverse construction.

## 5. Finite proof with no spacing assumption

Set D=a_L(r-1)/2, an integer. The original source restricted to N sites
obeys |X_L(i)-i|<=D. Also every earlier amplitude is at most a_L.
To see this, a_(j+2)-a_j=2delta_j>0, while
a_(j+1)-a_j=2e_j>0. Thus all reference states share the same envelope D.

The universal finite-envelope lemma301 applies to every actual pass:
sorting preserves |x_i-i|<=D, and agreement with the reference loses
at most4D positions at each end per pass. Each reference reversed
block has span(r-1)q_j. Since a_(j+1)=q_j+e_j>q_j and a_L>=a_(j+1),
its span is strictly less than2D.

Before a stage, the agreement margin B is at most4D(L-1). Complete
blocks inside it therefore cover at least N-2B-2(r-1)q_j positions.
For N>=20LD the bracket is at least N/2. Hence the one actual source
satisfies

    W >= LN(r-1)/4,
    W_before_gap1 >= (L-1)N(r-1)/4.                     (DG8)

The constant20 is deliberately loose. There are no independent worst
inputs in this sum. Arbitrary r-multiple passes are inert. Higher
congruence-1 gaps at least P are initially inert; a larger such gap
after a smaller completed one is also inert, since their difference
is a nonnegative multiple of r. No other extra passes are discarded.

For a fixed chain, the source family has exact asymptotic move density
L(r-1)/2 by the finite-boundary argument, not necessarily the worst
density over its whole entry class.

## 6. Truly dense example and meaning for the global task

For the arithmetic progression q_j=1+jr, all increments equal r and
q_(j+1)/q_j tends to1. Its exact amplitudes are

    a_(2t)=2tr,
    a_(2t+1)=2tr+2.                                    (DG9)

It follows that an entire arbitrarily long dense column, without
deleting any pass, can pay density(r-1)/2 at every stage. In particular,
the identity-fiber rigidity DG3 does not imply cheap chronological
histories: the relevant outputs here are the nonidentity X_j.

DG4 and DG8 provide two different cautions. Opposite-residue dense
neighbors can already make a costly single pass, while equal-residue
dense neighbors can be costly on compatible moving outputs despite
having a trivial identity fiber. A useful general potential must
control these actual outputs and their future fees, not just the
existence of preimages of identity or the numerical gap ratios.

This does not solve dense arbitrary-residue histories. Neither DG6
nor the identity fiber condition replaces that problem. The final
all-fixed-word optimal complexity remains unresolved.
