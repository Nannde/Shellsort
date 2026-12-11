# Paid geometric coefficient roots and a literal conductor

Date: 2026-10-27. Increment: a concrete use of the actual FC coefficient
updates to acquire a small positive Apéry cover. This is not a new
complete-sorter upper bound. The initial acquisition is fully retained.

## GC1. Fixed actual word after a paid first table

Let H=2^h, choose 3<=t<=h, and put p=2^t-3>=5. Assume H-order and the
unit coefficient table H+2^v (0<=v<h) have REALLY been acquired. Set

    L=ceil(log_p H),  c_j=(-p)^(-j) mod H,  0<=j<=L.

All c_j are odd. Execute L FC2 compatible table renewals, using this same
t each time. Each renewal consists of h actual complete-insertion gap
passes, in descending valuation order, at gaps

    H+(c_j 2^v mod H),  h-1>=v>=0.

The true parent identities from FC apply because c_(j-1)=(3-2^t)c_j.
Every pass is matching on its actual entry. This fixed word has total
additional TOTAL<=3nhL and scans<=nhL; comparisons and moves are included.
It retains the actual odd gap g_j=H+r_j, r_j=c_j mod H, for every j.
No independent uniform coefficient, abstract comparator, negative physical
gap, or free acquisition is used.

## GC2. Positive negative-base digit cover

For every integer ell>=0, the set

    {sum_(k=0..ell) b_k (-p)^k : 0<=b_k<p}

is a consecutive integer interval of cardinality p^(ell+1). Proof by
induction: the possible leading digit translates the previous interval
by consecutive multiples of (-p)^ell. Its previous length is p^ell, so
the translated intervals are adjacent, in either increasing or decreasing
order. Their union is one interval of length p^(ell+1).

Multiply the root digit combinations sum_(j=0..L) b_j r_j modulo H by
the invertible number (-p)^L. They become precisely the preceding
negative-base interval with ell=L. Since p^(L+1)>=H, this interval meets
every residue modulo H. Thus every residue modulo H has a positive
combination of the ACTUAL held gaps g_0,...,g_L with at most

    (p-1)(L+1)

summands. Every g_j<2H. Including the held H generator gives the literal
semigroup conductor bound

    C <= 2H(p-1)(L+1)-H+1.                         (GC1)

Indeed each residue has a representative a_r<=2H(p-1)(L+1). For any
integer x>=max_r a_r-H+1 in residue r, x>=a_r and x-a_r is a nonnegative
multiple of H. All x>=C are therefore held orders by positive closure.
The actual permutation is C-ordered and has |D|<=C-1 for each key.

This is a full positive semigroup certificate, stronger than merely
asserting expansion of the root graph. It avoids weighted spectral or
full-Apéry Gaussian transfers. The first-table acquisition remains paid.

## GC3. The optional weak additive certificate

For completeness, the same root stream gives an elementary quantitative
weak spectrum. Use at least m+1 roots with p^m>=H. For a nonzero frequency
k, write y_j as the signed representative of k r_j modulo H. If every
|y_j|<H/[2(p+1)], then -p y_(j+1)-y_j is an H multiple of absolute value
<H and hence is zero. Iteration gives |y_0|=p^m|y_m|>=H, a contradiction.
Thus at least one selected root obeys

    1-cos(2pi k r_j/H) >= 2/(p+1)^2.

One extra acquired successor supplies the reverse residue at actual held
distance p g_(j+1), since p r_(j+1)=-r_j mod H. Therefore the previously
proved same-source weighted spectral payer can also be applied with
a_(r_j)<=2H, a_(-r_j)<=2pH. This is optional: GC1 already gives a hard
tail through a direct constructive argument.

## GC4. Honest complete cost and missing acquisition

With t of order log_2 h, p is polynomial in h and L=Theta(h/log h).
The marginal renewal fee is O(n h^2/log h), with scans included. Starting
from an actual soft sigma entry, choosing H=sigma/poly(h) lets the
conductor shrink sigma by a polynomial factor in h. The paid first-table
shadow acquisition costs O(n h log h) once H-order is actually available;
acquiring H itself has its separate actual cost (possibly the SP9 joint
finite kernel cost). These terms cannot be discarded.

Repeating this construction from sigma down to a bounded scale requires
Theta(log n/log log n) blocks at the large scales. Merely adding their
renewal fees yields order n log^3(n)/(log log n)^2, not the desired
sub-log-squared complete bound. Taking a much smaller H makes the first
H acquisition or the first-table descent expensive instead. In the
important PST entry Fix(q,q+1), sigma can be order q^2: H=q avoids a new
H request but its first full near-H table still has the old quadratic
logarithmic acquisition bill. GC1 does not remove that bill.

The next constructive task is consequently to interleave first-table
acquisition with the geometric coefficient changes, or to acquire only
the truly needed ancestor union, so that the first-table fee is shared
with this small root stream. Claiming the marginal GC1 renewal fee as a
whole sorting fee would omit an essential quantifier and a real word.

A concrete partial preconditioning option starts in the true PST state
Fix(H,H+1). Let d=2^(h-k). Acquire only the k gaps H+2^v with
h-k<=v<h, descending v. Each can be acquired by the already proved
odd-3 ladder with 2parent from the current higher unit seed plus H and
top boundary at the actual <H,H+1> conductor H(H-1). The total safe
fee is O(n k log H), including scans. No other near-H unit seed is
assumed. Divide these held generators by d: their normalized values are
K+2^i, 0<=i<k, with K=2^k, together with K. Their binary digit positive
cover has largest representative kK+K-1 and conductor at most kK.
Consequently every d-multiple >=kH is truly held. Taking k of order
log h gives a genuine O(n h log h) acquisition of all those high
valuation ancestors. It may be used before an interleaved minimum-paid-
representative root program; no whole-program improvement is proved.

When using such a program, repeating a residue can still buy a smaller
actual gap in that residue. For example the top residue H/2 is the same
in every coefficient table, and a new smaller matching representative
can lower its Apéry minimum by another factor near 3. Previously buying
some gap in that residue is not by itself a reason to skip it. Only a
requested actual distance that is already held is a no-op.

## GC5. Fresh arithmetic verification

The companion checker enumerates each negative-base interval, the full
root digit cover for small H, and the actual positive minimum distances
for the held semigroup using an independent residue Dijkstra. It checks
the stated literal conductor and a full finite range beyond it. The FC
literal insertion audit already checks all actual parent identities and
scan fees; this new check does not edit or rerun any frozen verifier.

## GC6. Unequal actual root costs: a genuine exponential-tail interface

This paragraph applies the old Poincare/cut-height transfer to this
particular paid root stream; it is not a new general concentration
theorem. It does not assume that the acquired representatives lie near H.
Let m=ceil(log_p H), use roots r_0,...,r_(m+1), and let G_j be ANY true
positive held distance in residue r_j, including an Apéry minimum of the
final actual semigroup. Such minima are positive combinations of the
already paid word, not extra executed gap passes. Set

    M=m+1,
    B_phys=max_(0<=j<=m) max(G_j, p G_(j+1)),
    gamma=2/[M(p+1)^2],
    s=B_phys/sqrt(gamma).

The ordinary displacement distribution has the uniform exponential bound

    E exp(theta D) <= exp(s^2 theta^2/2),  |theta|<=2/s,
    Pr(|D|>=u) <= 2 exp(1/2-u/s).                      (GC2)

The mgf is only asserted on the displayed finite theta interval, so this
is NOT a Gaussian certificate. All parameters depend only on the fixed
actual word and its true semigroup. Prefix acquisition and scans remain
exactly those already paid; no gap request is added by this analysis.

Proof. The elementary frequency argument in GC3 gives the reversible
uniform root Cayley graph Poincare gap at least gamma. Its physical cut
height function f has forward increment at most G_j/H. The backward
increment is at most pG_(j+1)/H, since -r_j=p r_(j+1) mod H. Hence its
absolute edge increment is at most B=B_phys/H.

Write Z(theta)=E exp(theta(f-Ef)). For two real numbers a,b,

    (exp(theta a/2)-exp(theta b/2))^2
       <= theta^2(a-b)^2[exp(theta a)+exp(theta b)]/8.

Apply the graph Poincare inequality to exp(theta f/2). With the usual
Dirichlet normalization (one half the average squared edge increment),

    Z(theta)-Z(theta/2)^2 <= theta^2 B^2 Z(theta)/(8 gamma).

If |theta|<=2sqrt(gamma)/B, iterate this inequality along theta/2^ell
and use -log(1-z)<=2z for 0<=z<=1/2. The resulting geometric series gives

    log Z(theta) <= B^2 theta^2/(2 gamma).

The existing ordinary cut-height/occupation deconvolution subtracts the
independent centered residue uniform J; its centered mgf denominator is
at least 1. Multiplying the height scale by H proves the first part of
GC2. Chernoff with theta=1/s and its negative proves the second part.

If an actual root block has B_phys<=H^a times poly(h), p polynomial in h,
and m polynomial in h, GC2 gives ordinary exponential scale
H^a poly(h). That would be sufficient for the PST hinge/projection
interface when its cutoff exponent is strictly larger than a. This is
a useful conditional application to an ACTUAL paid word, not a claim
that the current root acquisition satisfies that root-cost hypothesis.

For second moments alone, the same source also admits the older weighted
spectral payer. The GC3 frequency bound allows each root weight
(p+1)^2/2; with reverse representative pG_(j+1) it gives

    V_weight <= p(p+1)^2/4 sum_(j=0..m) G_j G_(j+1)
                    -(H^2-1)/12.

This bounds ordinary variance. It does not imply that the old uniform
Green scalar V_AP is at most V_weight, and it cannot be converted to a
Gaussian proxy by substituting it into a theorem about V_AP. GC2 is the
separate valid exponential-tail statement.
