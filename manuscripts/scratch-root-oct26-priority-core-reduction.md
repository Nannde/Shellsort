# Exact arithmetic reduction of a full priority word

2026-10-26, solo, unregistered. This is a construction/normal-form result,
NOT an improved asymptotic optimum, not Lean-verified, and not a stopping
result. It explains which apparent extensions of the schedule space
really introduce new active gaps. Registered sections remain frozen.

Write every positive integer uniquely as g=s r, where s=2^a3^b and
gcd(r,6)=1. For rational 0<=gamma=u/v<1, order all gaps1..N-1 by decreasing
integer key s^v r^u, breaking ties by decreasing g. Both2g and3g have
strictly larger keys. Thus every actual pass is matching, and1 is last.
All statements use standard complete insertion passes on the real N
sites. No entry order is assumed without preceding acquisition.

Scope update (October 28): scratch-root-oct28-priority-scan-barrier.md
proves that universal identity pruning cannot remove any smooth gap for
0<=gamma<=1. Thus this construction retains the full Pratt scan lower.
For gamma>=1 every gap coprime to6 is indispensable, and actual C/TOTAL
are Theta(N^2) on every input. PC's fixed-gamma<1 reduced family has
matching Theta_gamma(N log^2 N) C/TOTAL. This is a scan/comparison result,
not a matching successful-move lower for rough-core unions.

## A smooth tail has a small explicit conductor

For integer t>=2 let k=ceil(log_2 t), Q=2^k, and for0<=j<k choose

    h_j=2^j 3^ceil(log_3(t/2^j)).

Every h_j is in[t,3t), has2-adic valuation exactlyj, and Q is in[t,2t).
The2^k subset sums of the h_j have pairwise distinct residues modulo Q:
in a difference of two subsets, its smallest nonzero valuation term
cannot be cancelled by the higher-valuation terms. They therefore give
one nonnegative representable number in each residue, at most sum h_j.
Adding Q shows that the semigroup of all smooth integers >=t has conductor

    c(t) <= sum_j h_j-Q+1 <3tk.                       PC1

The use of Q here is a positive-semigroup proof. It is not an additional
array position, a free sort, or a freely acquired small gap.

## Fixed power delays have only finitely many active rough cores

At g=s r take t=floor(r^gamma)+1. Each s*h with h smooth and h>=t has
larger priority than g, and hence is truly held at its entry (vacuous
orders beyond N are held too). If r>=3t ceil(log_2 t), PC1 represents r
by these h, so g is held and its pass has zero successful shifts.
Since gamma<1, this inequality holds for all sufficiently large r.

Consequently there is a finite set D_gamma, independent of N, such that
ALL nonzero-move passes have g in D_gamma*{2^a3^b}. Removing all other
passes preserves every retained numerical checkpoint exactly. It also
saves their scans. This does NOT prove that every finite-core union has
the same worst MOVE order as Pratt; the existing all-smooth lower is not
silently extended to such unions.

For gamma=0 the deletion is immediate: before any sr with r>1, the2s
and3s orders already hold, and r>=5 is their nonnegative combination.
The reduced word is exactly numeric-descending Pratt.

## A completely explicit half-power family

For gamma=1/2 the full priority key is s^2 r. Its nonheld core inventory
is exactly contained in {1,5,11}, uniformly in N.

First, r>=4096 is covered analytically by PC1. Put j=floor(log_4 r)>=6.
Then t=floor(sqrt(r))+1<=2^(j+1), k<=j+1, and

    3tk <=6(j+1)2^j <=4^j <=r.

The middle inequality holds at j=6 and is preserved when j increases.
Every smooth generator used above has h^2>r, the strict priority required.

For1<=r<4096 coprime to6, excluding1,5,11, the companion finite integer
certificate expresses r as a positive sum of h<r from

    h in {1,5,11}*{2^a3^b},    priority(h)>r.

Multiplying this identity by arbitrary smooth s preserves all strict
priorities, since priority(sh)=s^2 priority(h). Thus each finite identity
applies to EVERY physical length and every smooth multiplier. This is a
finite arithmetic certificate, not extrapolation from finite sorting runs.
Earlier generators that are omitted because held remain held, by the
ordinary preservation theorem. Induction on execution order therefore
justifies the simultaneous deletion, rather than assuming those passes
were executed despite the deletion.

The exceptional cores really can be nonheld. At g=5 the smaller earlier
generators are3,4 and do not represent5. At g=11 they are4,6,8,9,10 and
do not represent11. Gap1 is necessary for sorting. These checks establish
core necessity at some finite lengths, not necessity of every multiple.

An equivalent explicit implementation of the full word is therefore:
list all s,5s,11s<N for smooth s, and sort them by s^2*r decreasing.
At most3P(N) passes remain, where P(N) is the number of smooth gaps<N.
They retain their real2g/3g orders, so

    W <=(3/2) N P(N),  C <=(9/2) N P(N).              PC2

These are all-N worst-case bounds for this explicit family, still
O(Nlog^2N). The normal form has eliminated a quadratic apparent scan
budget; it has not improved the final logarithmic order.

## Broader candidates generated in the same exploration

The module also retains logarithmic rough-core delays, prime-factor-count
layers, valuation priorities, global digital request orders, and modular
rotation requests compiled by actual2g/3g acquisitions. Each is a concrete
all-N rule; none has a new worst-case asymptotic certificate. Finite
lower witnesses and exact small-input maxima are explicitly separate.

For the rotation route, using a modulus equal to the next Fibonacci number
avoids assuming that rounding the golden ratio yields a uniformly badly
approximable rational with denominator exactly N. The modulus is used
ONLY to order requests. Gaps>=N are discarded as vacuous; the real array
still has N sites. The next unresolved task is the actual common-history
fee of the resulting nonmultiplicative construction, not a discrepancy
claim inferred from its name.
