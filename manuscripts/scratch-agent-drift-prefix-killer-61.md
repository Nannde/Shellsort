# Low mandatory budget does not force a full-length residue-drift certificate

2026-10-11. Independent analytic obstruction and exact arithmetic verifier.
Shared manuscript and registered sources unchanged. This uses the root's
strengthened completed-pass sufficient criterion D<d/4. It does NOT show
that the resulting words have small worst-input cost, and does NOT exclude
localized, multiscale, weighted, or different active-prefix sources.

## 1. The criterion and its arithmetic content

For an actual prefix P of a complete gap word on N positions, define

    D_N(d,P)=sum_(g in P) floor((N-1)/g) dist(g,d Z),
    dist(g,d Z)=min(g mod d, d-(g mod d)).             (DK1)

The completed-pass token displacement argument gives a sufficient reserve
survival condition D_N(d,P)<d/4, valid for any admissible EVEN modulus
2<=d<=N/2 without requiring N to be a multiple of d. The quantity is a
worst-token geometric bound. Its failure alone says nothing about whether
the actual threshold stock survives; actual comparisons may be inert or
actual token displacements may be much smaller than this bound.

Equivalently the condition is a weighted simultaneous approximation:

    sum_(g in P) floor((N-1)/g) ||g/d|| < 1/4.        (DK2)

Mandatory comparison budget controls how many gaps occur at each scale.
It does not force their fractional residues to be close to zero for one
common growing modulus.

## 2. A residue-arc lemma at the top physical scale

Let N>=4, M=floor(N/2), and

    I_N={N-M,N-M+1,...,N-1}.

This has M integer gaps, all at least ceil(N/2). For every integer
2<=d<=M, a complete residue period of d consecutive integers contains

    b_d=d-(2 floor(d/4)+1)>=d/4

residues with dist(g,d Z)>d/4. The good arc consists of the residue 0
and the floor(d/4) residues on each side; these arcs do not overlap.
Partition I_N into floor(M/d) complete periods and a remaining interval.
Since floor(M/d)>=M/(2d), at least

    floor(M/d)b_d>=M/8                            (DK3)

members of I_N are bad for this d. This holds for ALL integer d in the
range, in particular for all admissible even moduli.

## 3. O(log N) actual gaps defeat every full-length modulus

Start with all candidate moduli d=2,...,M unhit. Average the number of
currently unhit moduli for which g is bad over g in I_N. DK3 implies
that some g is bad for at least one eighth of the remaining moduli.
Choose such a g, delete those moduli, and repeat. After t selections,
at most (M-1)(7/8)^t remain. Thus a finite greedy construction supplies
a set G_N of at most

    ceil(ln M/ln(8/7))+1 = O(log N)                 (DK4)

gaps such that every d=2,...,M has a member g_d with

    dist(g_d,d Z)>d/4.                             (DK5)

The choices are distinct. An already selected gap is good for every
remaining modulus and therefore cannot be chosen again while any remain.

Order these gaps strictly decreasing and end with 1. One may also add
any O(log N)-gap baseline, still in decreasing order. Its mandatory budget
is

    B_N<=M|G_N|+O(N log N)=O(N log N).               (DK6)

There are no repeated passes or suffix after 1. Every gap is smaller than
all earlier gaps, so it is not in their positive additive semigroup.
Every pass is also actually nonredundant: for its gap q, put rank 0 at
position q and every other rank in increasing physical order. All earlier
larger gaps are inert and the q-pass exchanges once. This last observation
uses a separate source for each nonredundancy audit, not an additive
whole-word lower.

For ANY cutoff beta<=N/2, all G_N gaps belong to the actual prefix of
passes g>=beta. For each of them floor((N-1)/g)=1. Hence DK5 gives

    D_N(d,P_beta)>=dist(g_d,d Z)>d/4                 (DK7)

for every admissible even modulus d. All full-length drift certificates
with such cutoffs fail on one word with a genuinely sub-Pratt budget.

If beta>N/2 instead, even the largest possible binary root inversion
inventory is at most floor(N^2/4). A certificate which pays that stock
using only the bound g<beta has numerical size at most

    floor(N^2/4)/beta < N/2.                       (DK8)

This is a ceiling on that root certificate, not an upper on the tail's
actual moves. Together DK7-DK8 show that LOW B alone cannot force a useful
FULL-LENGTH application of this sufficient criterion.

## 4. A single connector defeats binary moduli but not every adapted modulus

For N=4^m, the one gap

    g=(N-1)/3

already defeats the original binary-modulus choice. For d=2^t<=N/2,
its residue is (d-1)/3 when t is even and (2d-1)/3 when t is odd. Thus

    dist(g,d Z)>=(d-1)/3,
    floor((N-1)/g) dist(g,d Z)=3 dist(g,d Z)>d/4.     (DK9)

The connector costs only O(N) mandatory comparisons. Inserting it into
an existing sub-Pratt word preserves that budget order after descending
deduplication. If beta<=g it kills every binary d by DK9; if beta>g,
the same inventory-over-beta certificate is only O(N).

This is NOT an all-modulus obstruction. A concrete retuning repairs it.
Let N=2^(8m), m>=2, and set

    A=8m, t=6m, h=2^t,
    d=2(h-1)/3, beta=2h, g=(N-1)/3.                (DK10)

Here d is an EVEN integer of order N^(3/4), d<=N/2, and g>=beta. Consider
the descending binary ladder together with g. Its prefix above beta has
only g and powers q=2^a with a>=t+1. For each such power,

    q=(3*2^(a-t-1))d+2^(a-t),

so its weighted distance term is at most N/h. Also

    g=2^(A-t-1)d+(2^(A-t)-1)/3,

whose weighted distance term is at most N/h. There are at most A-t
prefix powers. Therefore

    D_N(d,P_beta)<=(A-t+1)N/h
                   =(2m+1)2^(2m)<d/4.             (DK11)

In fact the displayed upper is below d/16 for m>=2. The inequalities follow
from 24(2m+1)2^(2m)<2^(6m)-1, true at m=2 and increasingly stronger.
This gives a growing nonbinary EVEN modulus and a sublinear cutoff which
pass the original sufficient drift test despite the connector killing
every binary modulus. It is a numerical repair of the criterion; no
universal source theorem is inferred from one repaired word.

The useful general pattern is rational retuning. If a base h satisfies
h=k d+c and long scheduled gaps are controlled multiples of h, their
residues are controlled multiples of c. The weight floor(N/g) cancels the
size of that multiple. A sufficient condition is then of the form

    (number of prefix terms)*N|c|/h < d/4,

together with explicit bounds for the added connectors. Every term must
be checked against the same chosen modulus; arithmetic budget alone
does not provide this condition.

## 5. Localization is a real escape from the top-half obstruction

The G_N gaps have physical size at least N/2. Put a source in an ordered
rank block of length L<=N/2. Every one of those passes is inert on that
block; prefix and suffix rank padding prevent exchanges across its
boundary. The LOCAL drift quantity uses L rather than N and omits those
inactive passes. Thus DK7 does not carry over to the induced local word.

For example, when N is a power of two, add the descending binary and odd
router ladders as the baseline in section 3. Choose L=N/4. All G_N passes
are inert on each local L-block. The restricted active word is the K=0
binary/odd-router word, with the additional largest router L-1. The
registered growing-mesh argument allows this extra router: it too is
congruent to -1 modulo the binary mesh, and the same infinite geometric
router-step bound already covers it. Choose binary d with d^2<=L and the
local cutoff beta=64L/d. At sufficiently large L its actual residual stock
is paid with Omega(Ld) moves. Three copies behind a guard of L-1 positions
fit in N positions and yield one original input with Omega(N^(3/2)) moves.

This last conclusion invokes the already proved growing-mesh source
lemma on the local word; it is not part of the arithmetic killer proof.
It demonstrates the necessary distinction: a word can defeat every
full-length modulus in DK1 and still be expensive through actual localized
sources. The mandatory budget remains O(N log N).

Multiple-modulus or weighted constructions therefore require their own
compatibility statement. On genuinely allocated rank blocks, each block
uses its own length, active prefix, modulus, and actual source; the guarded
space-allocation theorem can add those payments. A weighted sum of
independent full-N period sources is not justified merely because one
modulus survives some of the gaps. Reused positions need a common nested
rank structure with actual payment windows or another proved joint source.

## 6. What has and has not been established

The budget B=O(N log N) is compatible with complete failure of the
strengthened drift condition on all full-length admissible moduli at every
potentially useful cutoff. A single non-near connector already defeats
the binary-modulus specialization, but rationally adapted even moduli can
repair that simpler obstruction. Local sources can also evade top-half
killers without changing the actual global word.

Thus the specific growing-mesh family lower cannot be generalized to all
low-budget descending words by asserting that some full-length d,beta
must satisfy DK1. No conclusion here disproves a universal lower obtained
from local moduli, a common flag, another drift estimate, or another source.

## 7. Audit

Run python verify_agent_drift_prefix_killer_61.py. For N=4,...,128 it checks
every residue-arc count, constructs the finite greedy set, and checks
failure for every integer modulus in range. On power-of-two sizes it
executes distinct-rank pass nonredundancy witnesses and verifies actual
inertness of all killers on three allocated local rank blocks. It also
checks the exact binary single-connector obstruction and the nonbinary
repair at seven larger exact arithmetic parameter sizes. The proof of
O(log N) choices is analytic; the small greedy set sizes are not used as
an asymptotic estimate.
