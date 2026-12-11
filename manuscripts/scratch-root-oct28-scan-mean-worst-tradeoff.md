# All-word scan/mean versus worst-move tradeoff

2026-10-28. A corollary of the CLASSICAL Poonen pass lower and exact
standard-insertion accounting, not a new optimal Shellsort theorem.
Unlike a total-pass-count argument, it covers arbitrarily many cheap
near-N gaps, arbitrary fixed order, repetitions and vacuous requests.
The input distribution below may be any prescribed distribution.

## SW1. Exact cost ledger and classical premise

For one fixed universally sorting word w on N distinct keys, define

    B=sum_(g in w)(N-g)_+, b=B/N,
    W*=max_x W(w,x), C*=max_x C(w,x),
    a_mu=E_(x~mu)[W(w,x)+C(w,x)+B]/N.

B is a deterministic property of the schedule. Each insertion entry
performs at least one key comparison, and at most one failed comparison
beyond its successful shifts. Therefore, on EVERY same original x,

    max{W(w,x),B}<=C(w,x)<=W(w,x)+B,
    TOTAL(w,x)>=2B.                                 (SW1)

Let m be the number of requested gaps strictly below N/2. Each such
pass scans more than N/2 entries, so m<=2b<=a_mu. No bound on the total
number of other passes is needed.

The classical input is Poonen1993 Theorem3, Section10 of the author
manuscript: for all sufficiently large N, C*>=N^(1+1/(432sqrt m)).
Its model allows nondecreasing order and duplicates. The original source
and standard-insertion/distinct-rank transfer were already audited in
scratch-agent-poonen-universal-lower-audit-61.md. Primary source checked
again on2026-10-28: https://math.mit.edu/~poonen/papers/shell.pdf .
No fresh proof or novelty claim for this theorem is made here.

## SW2. Quantitative tradeoff without a total-pass subtraction

Choose the comparison witness from the classical theorem and apply SW1
on THAT input. Subtract only the actual deterministic B, not N times
the possibly huge number of requested gaps. Since m<=2b,

    W*/N >= max{0, exp(lnN/(432sqrt(2b)))-b}.         (SW2)

The expression exp(c/sqrt b)-b is decreasing for b>0. Using b<=a_mu/2
thus gives, for ANY original-input probability distribution mu,

    W*/N >= max{0, exp(lnN/(432sqrt(a_mu)))-a_mu/2}.  (SW3)

No swap of max and expectation is involved: the expectation only bounds
the deterministic scan bill; the lower's hard input need not be typical
under mu. It may even lie outside mu's support. All quantifiers concern
ONE fixed word chosen before the input. These formulas are not claimed
for adaptive-gap algorithms or a mixture evaluated before fixing w.

They also do not prove an unrestricted super-NlogN move lower when b is
large: the right side can be zero. That is a real limitation, not a
license to discard the subtraction term.

## SW3. Global consequence for the optimal-average direction

Suppose a fixed family has E_mu TOTAL<=A N(lnN)^alpha with fixed A>0 and
0<=alpha<2. SW3 yields eventually

    W* >= (N/2) exp((lnN)^(1-alpha/2)/(432sqrt A)).   (SW4)

The exponential dominates the subtracted polynomial in lnN. In particular
ANY fixed family with uniform-original-INPUT mean TOTAL O(NlogN) has

    W* >= N exp(Omega(sqrt(logN))).                  (SW5)

This conclusion covers ALL legal fixed schedules, not only the recent
O(logN)-pass supports. A schedule cannot evade it by adding many passes
very near N: their total scan bill, rather than their count, is used.
Worst comparisons and TOTAL are at least these same successful moves.

Thus the already constructed average-Theta(NlogN) families cannot also
provide a fixed-polylogarithmic deterministic worst bound. The main and
average directions are logically separate optimization problems; a single
family cannot simultaneously realize those two requested scales in this
cost model. This does not challenge the average construction's validity.

## SW4. Reverse implication: small worst moves force scans on EVERY input

Suppose W*<=A N(lnN)^c for fixed A>=1,c>=0. Put L=lnN,d=max{c,2}.
If b>=L², a scan lower at the desired order already holds. Otherwise
b<L², and SW2 before applying its positive part implies

    exp(L/(432sqrt(2b)))<=A L^c+b<=(A+1)L^d.

Taking logarithms and squaring gives

    b >= L²/[2*432²*(ln(A+1)+d lnL)²].              (SW6)

For sufficiently large N the same displayed lower is weaker than L²,
so it holds in the first case too. Therefore ANY fixed-word family with
worst moves O(Nlog^cN) must satisfy

    B=Omega(N(logN/loglogN)²),
    C(w,x)>=B and TOTAL(w,x)>=2B for EVERY original x. (SW7)

This does not infer moves from scans. It derives a necessary scan price
from a hypothesized move upper via SW2, and then uses unavoidable actual
comparisons. The older short-small-gap argument already implies related
necessities; SW6 records the explicit scan-based form with no uncontrolled
total-pass term. No claim of first discovery is made.

## SW5. Relevance to ongoing research and verification

The unresolved finite-core mixed family has scansTheta(Nlog²N), so SW2
is too weak to decide its move order. Its CT/PS/ED collision gap is not
closed by this corollary. Likewise SW2--7 do not match the universal
Poonen/Pratt comparison window, nor solve the unrestricted move optimum.

The independent cost-model audit executes47296 original histories across
48 schedules through N7, including repetitions, nonmonotone gaps, final
noops and gaps>=N. It checks exact B, actual W/C inequalities, the same
comparison-witness subtraction and exact uniform-input averages. A
near-N example at N64 with1024 copies of gap63 followed by1 has B1087,
while N times its total passcount is65600. The audit demonstrates why
substituting Np can lose useful information.

No small-N case is presented as verifying Poonen's asymptotic theorem.
The all-size corollary is the derivation SW1--7 from that explicit
classical premise. Main status remains active and incomplete; the
result supplies a global joint cost constraint, not the requested final
matching bounds.
