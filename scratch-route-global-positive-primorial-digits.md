# Primorial CRT digits and a real nonmatching folding target

2026-10-18. Independent constructive avenue. The postcondition below is
proved; the necessary actual folding fee is not. No global gain is claimed.

Let q=product_(i=1)^k p_i be squarefree, with distinct primes p_i, and
R=q+1. Put g_i=q/p_i. After actually executing one complete g_i pass
for every i, the retained semigroup contains T=<g_1,...,g_k>. Its exact
conductor is

    c(T)=q(k-1)-sum_i g_i+1.                              (PD1)

For k=1 this reads0, since the sole g_i is1. For k>=2 all gaps are
positive and the formula is the standard compound CRT digit calculation,
which we give directly rather than assuming an acquisition price.

Every integer has a unique residue modulo q of the form

    sum_i a_i g_i,       0<=a_i<p_i.

Indeed modulo p_j only its jth term survives, and g_j is invertible
there. To get the least T-member in that residue, any nonnegative
coefficient has its a_i residue modulo p_i, so it is at least a_i;
adding p_i copies of g_i merely adds q. Thus the indicated digit sum
is its exact Apéry minimum modulo q. The maximum is sum_i(p_i-1)g_i
=kq-sum_i g_i. Subtract q-1 to obtain PD1.

Take q to be a product of the first k primes. Standard prime asymptotics
give k=Theta(log q/loglog q) and max p_i=Theta(log q). Consecutive
primorial logarithms have ratio tending to1, so the paid coarse-grid
bootstrap can use them after charging all top-degree cells at full
cost, as in arbitrary-arity-bootstrap.md. The conductor in PD1 is
q^(1+o(1)), well inside every fixed exponent a>1.

## The first long-chain fee cannot be omitted

Before the first g=q/p pass the local quotient semigroup is EXACTLY

    {n>=0:ng in <q,R>} = <p,R>.                           (PD2)

If ng=a q+bR, reduction modulo g forces b to be a multiple of g,
since gcd(g,R)=1. Dividing yields n=a p+(b/g)R. The converse is direct.
Its genus is (p-1)(R-1)/2, and its conductor is (p-1)(R-1). Merely
holding q=pg says the g-chain is p-sorted; it does not bound inversions
per key by p. Relative offsets among those p sorted subchains can be
large. In particular a one-pass O(Np) price would be unjustified.

The useful positive construction would replace each g_i pass by a
paid same-history folding subword which ends g_i-sorted, while retaining
all earlier actual digits. A possible sufficient full-word account is

    W_total <= C N [ k log(R+2)+sum_i A(p_i) ],             (PD3)

with A(p) small enough in aggregate; for instance A(p)=O(p) would give
O(N log^2 q/loglog q), since sum of the first k primes has that scale.
Then PD1 and the existing paid bootstrap would give a genuine all-N
strict moves improvement. (PD3) is OPEN. It cannot be assumed from
the arithmetic CRT digit postcondition, from the word-mean cooling
bound, or from independently resetting each digit's worst input.

This avenue differs from dyadic odd windows: primes supply only
Theta(log q/loglog q) physical digit acquisitions, but each is a true
growing-arity merge. The unresolved job is to pay their shared folds
using their real cross-digit constraints. Actual scans and comparisons
require their own pass-count account; no improvement for those is
asserted by this note.

## The exact already-acquired compound profile at the next digit

Let A be the set of prime digits already completed, P=product_(i in A)p_i,
and d=q/P. Their actual retained semigroup is

    S_A=<d T_A,R>,       T_A=<P/p_i:i in A>.

For A empty, interpret T_A=N_0 and d=q. The initial q order is included
in d T_A in both cases. The compound formula gives c(T_A)<=P|A|.
Now choose a new prime p dividing d, and let g=q/p, h=d/p. The exact
multiplier semigroup on a real g-chain is

    {n>=0:ng in S_A}
      = {n>=0:nP in <p T_A,R>}.                         (PD4)

To prove it, write ng=d t+bR. Since h divides ng,d and gcd(h,R)=1,
h divides b. Division by h yields nP=p t+(b/h)R. Conversely every such
identity lifts back to the actual old positional order. The order
profile is thus a true quotient of the earlier compound semigroup;
it is not a fresh independent <p,R> source at each digit.

This admits a simple usable cofinite bound. Any x>=(p-1)R+p c(T_A)
belongs to <p T_A,R>: choose b in{0,...,p-1} so x-bR is divisible byp;
then (x-bR)/p>=c(T_A) and is in T_A. Hence the actual g-chain multiplier
conductor is at most

    ceil([(p-1)R+p c(T_A)]/P)
       <= (p-1)R/P+p|A|+1.                            (PD5)

The original R divided by the growing completed product P is a real
same-history scale, and decreases as digits are acquired. However the
first term is initially order p q, so PD5 alone still permits a large
complete-pass fee. A positive folding theorem must use this rich
compound entry to buy the small-parent orders before completing g.
It cannot simply charge the whole conductor in PD5 as Npolylog(q).

An additive per-digit folding fee of order

    N[log(2+R/P)+A(p)+polylog(2+|A|)]

with A(p)=O(p), and with EVERY intermediate actual order paid, would
meet PD3. This is a sharper construction target, not an established
folding algorithm.

## A fully paid odd-prime fold with a presently multiplicative bill

For odd p, the actual new g-chain retains both p and R, regardless of
the extra quotient constraints in PD4. Choose a power of two H at least
(p-1)(R-1), and execute multipliers H,H/2,...,1. Top H is already held
by <p,R>. Before each h, its true2h order is held from the previous
pass, and its true p h order is held by the original p. Hence every
even inversion lag is excluded and every odd inversion lag at leastp
is excluded, by <2,p>. Each key has at most(p-1)/2 earlier larger keys
in that complete h-chain. The actual complete fold therefore has

    W <= N (p-1)/2 * [1+ceil(log_2((p-1)(R-1)))].        (PD6)

Every pass is performed on the same input, preserves all prior CRT
digits, and the last multiplier1 really g-sorts. This gives an explicit
true folding algorithm, but its factor p multiplying log R is too
large for the desired primorial gain. For p=3 it is a true matching
fold with universal log R coefficient. The p=2 digit instead uses
descending powers of3, with the retained2 and preceding3h as parents.

The new independent periodic implementation computes every complete
pass's actual inversion count, not a matching approximation. It keeps
one p-periodic permutation throughout the fold, checks true2h andph,
and checks its final1 order. Periodic inputs with b=2^t in R=bp+1 have
many empty binary scales and artificially cheap trajectories; dense
binary b values make the genuine long-scale growth visible. Neither
those finite trajectories nor PD6 currently establish an additive
arity bill. The positive problem is to pay the actual doubling-mod-p
recourse from one common compound profile, or construct a better fold.
