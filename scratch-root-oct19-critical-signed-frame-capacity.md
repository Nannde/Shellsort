# Critical frame weights d still admit one linear signed initial capacity

2026-10-19 root ongoing derivation, following joint_history_oct19's rough
core suggestion. This is a static common-capacity theorem and exact
actual-history ledger. Foreign production is NOT bounded, so this is
not an improved Shellsort asymptotic upper and is not a stopping result.
No registration, Lean verification, or independent external review.

## Common coefficient field

Let S=<2,3>. Write l_*(h) for the minimum number of POSITIVE rational
2,3-units whose sum is the positive integer h. As proved in
scratch-root-oct19-sunit-consistent-frames.md, it is invariant under
smooth multiplication and division whenever both arguments are integers.
Fix beta=1-epsilon and 0<eta<beta, and put

    w(h)=beta^l_*(h)-eta,
    A(h)=sum_(d in S,d|h) d,
    K(h)=A(h)w(h),
    Psi(x)=sum_(i<j,x_i>x_j) K(j-i).                  (CF1)

This is EXACTLY the sum of all smooth frame potentials with frame
weight d: the frame-d local coefficient at lag h is d*w(h/d)=d*w(h).
The theorem is

    Psi(x)<=C_(epsilon,eta) N for ALL input lengths N. (CF2)

All frames use ONE original permutation. The bound is an upper bound;
Psi and its frame differences may be negative. There is no free
nonnegative-atom interpretation.

Choose L with beta^(L+1)<=eta/2. The set

    F={h>=1:l_*(h)<=L}

has density zero by Jarden--Narkiewicz, On Sums of Units, Corollary7
(the positive-only set is a subset of the signed set in that corollary).
Primary source: https://www.tau.ac.il/~jarden/Articles/paper86.pdf.
Only density zero is used here; no effective counting bound is claimed.
F is invariant under smooth rescaling. In particular, writing uniquely
h=g*n with g smooth and gcd(n,6)=1, we have

    K(h)=A(g)w(n),
    n outside F => K(g*n)<=-(eta/2)A(g).              (CF3)

Also A(2g)>=A(g), and whenever p^k divides smooth g, p=2 or3,

    A(g/p^k)>=A(g)/(2 p^k).                          (CF4)

The last inequality follows from the geometric series for each prime
power. A(g) lies between g and 3g.

## Large rough cores: one cover works at every smooth multiple

Let r=ceil(4/eta). For every sufficiently large n in F with gcd(n,6)=1,
assign r pairs of DISTINCT rough cores s,t outside F with

    2s+t=n.

Use every selected rough core at most once over ALL these large n.
Such a greedy assignment exists. Candidates s satisfy 1<=s<n/2,
s odd and s==n mod3, giving n/12+O(1) possibilities. Then t is also
coprime to6. Membership of s or t in F excludes o(n) candidates;
previously used cores exclude at most O(r*#(F intersect[1,n]))=o(n).
The fixed r choices and their fresh exclusions therefore fit for every
n>=M, for a fixed M. A pair cannot have s=t because 3s=n and n is
coprime to3. Choose M large enough for this whole infinite construction.

For EACH smooth g, transitivity gives the ordinary physical-lag bound

    D_(g*n)<=D_(2g*s)+D_(g*t).

Multiply each of the r inequalities by A(g)/r and sum. This pays
K(g*n)D_(g*n)<=A(g)D_(g*n). The negative lag 2g*s has coefficient
at most -(eta/2)A(2g), and g*t at most -(eta/2)A(g). Each required
charge is at most eta/4 of its A-weight. A fixed rough core was used
once, so varying g never makes a negative physical lag occur twice in
this large-core construction. It consumes at most HALF the available
negative capacity in CF3.

## Finite small rough cores: obtain enough capacity from many fixed scales

There are finitely many positive rough cores n<M; call their number Q.
If Q=0, this part is empty. Give each of the following 2Q constructions
only eta/(8Q) of a negative lag's A-weight. Their TOTAL use is at most
eta/4, leaving the other eta/4 for the preceding large-core cover.

Fix one such n. For arbitrarily large powers R=2^k there exist at least
c R n disjoint pairs s,t, both rough and outside F, such that

    s+t=R n,  R n/4<=s,t<=3 R n/4,                   (CF5)

where c>0 is an absolute small constant, for example c=1/200 after a
finite starting threshold. Oddness and one admissible nonzero residue
mod3 provide a positive-density set of pairs; deleting F costs o(Rn).
The unordered pairs are disjoint. Choose k levels spaced by at least3;
their rough-core bands are disjoint as well.

For g with v2(g)>=k, scale CF5 by g/R. For each pair use multiplier

    lambda_(g,k)=eta/(8Q) A(g/R).

Each level pays at least

    (c R n)lambda_(g,k)
      >= c eta n/(16Q) A(g).                         (CF6)

Choose a finite number J_n of levels with J_n*c*eta*n/(16Q)>=1.
For EVERY g whose 2-valuation exceeds the largest selected k, their
combined transitivity inequalities pay A(g)D_(g*n), hence its positive
coefficient. Each selected rough core is used once within this n/axis
construction, and all g giving a particular negative lag are unique.

For the remaining g of low 2-valuation but sufficiently large
3-valuation, use finitely many powers R=3^k and primitive pairs

    2s+t=R n,
    R n/4<s<R n/3,  R n/3<t<R n/2.                 (CF7)

There are again at least c R n pairs outside F: s odd and coprime to3
implies the same for t. The two intervals are disjoint. Levels spaced
by at least2 have disjoint core bands. Scaling by g/R yields negative
lags (2g/R)s and (g/R)t. The same multiplier and CF4 prove CF6; A(2g/R)
is at least A(g/R), so the negative first endpoint also has enough
budget. A finite number of levels pays all sufficiently high
3-valuations, without double counting the g already covered by CF5.

For this fixed n, the uncovered smooth g now have BOTH valuations
bounded by fixed constants. They form a finite set. Across the finite
set of small n, only finitely many positive physical lags remain.

Different small n or axes may select the same negative rough core.
This causes no problem: there are only 2Q such constructions, each
charging at most eta/(8Q) times the A-weight of any negative lag.
Within a construction the distinct-core condition proves the stated
one-charge bound. The total small-core charge is at most eta/4 times
that weight; adding large-core charges is at most eta/2, precisely the
capacity guaranteed by CF3.

Thus all but finitely many positive K(h)D_h are paid by genuine negative
terms of the SAME potential. Every remaining fixed lag has D_h<=N,
proving CF2. Every transitivity split uses two positive lags summing to
h, so the argument truncates to any ordinary finite N without padding.
All thresholds and constants may be ineffective and extremely large.

## Actual progress and the unpaid obligation

For a smooth actually used gap g,

    K(g)=(beta-eta)A(g),  g<=A(g)<=3g.               (CF8)

The exact local identity JF5 from
scratch-root-oct19-joint-signed-frame-capacity.md holds with this K:
own gap credit K(g), plus actual internal K(u)+K(g-u), plus actual
external K(t+g)-K(t). It telescopes over the same ordinary history.
Hence all-unit global-numeric-span COMPLETE sorting histories obey

    sum_actual g <= sum_actual A(g)
                  <=C N/(beta-eta).                 (CF9)

This does not apply separately to unit actions in a mixed history.
For mixed actions the internal and foreign corrections stay on the
right side. They can have either sign, and no accumulated bound is
proved here. Even the stronger spatial credit CF8 does not by itself
bound W, C, or determine a fixed word.

For a numeric descending smooth word, frames d>g have zero potential
at BOTH complete g-pass checkpoints; their microstate production cancels
over that pass. This must NOT be asserted for each individual exchange.
Future incomparable frames remain the relevant unpaid part. Subsequent
work must pay that part on actual same-input full histories and account
for scans/comparisons and all-N construction before claiming a new order.

joint_history_oct19 is pursuing an independent INTEGER-length fractional
cover argument, potentially avoiding the external density theorem. That
argument is not assumed here. Main research and goal continue ACTIVE.

## Monotone time prices use this capacity only once

An exact consequence makes the common capacity usable across many
actual passes. Let Psi_t denote its value after the t-th COMPLETE pass,
with Psi_p=0 for the final sorted state. For any deterministic
nondecreasing nonnegative time prices a_1,...,a_p, summation by parts
and CF2 give

    sum_t a_t(Psi_(t-1)-Psi_t)
      =a_1 Psi_0+sum_(t<p)(a_(t+1)-a_t)Psi_t
      <=C N a_p.                                    (CF10)

No lower bound on signed Psi_t is required, since every coefficient on
the right is nonnegative. Thus one must not reissue a new C N bank at
each band or divisor switch. The same assertion holds for the agent's
independent integer-length critical kernel.

For a numeric descending word take a_t=1/g_t. CF8 and the exact local
internal/external correction R_t give the genuine whole-history bound

    (beta-eta)sum_t[A(g_t)/g_t] W_t
       <= C N - sum_t R_t/g_t.                       (CF11)

Here R_t is the SUM over the actual microexchanges of the two correction
terms in JF5. It is signed and is not yet bounded. Since A(g)/g>=1,
CF11 prices unweighted moves with no repeated initializations. It does
not imply an NlogN upper for descending Pratt: the registered §189
lower already excludes that claim for that word family.

More generally define G_t=max{g_s:s>=t}. The price a_t=1/G_t is always
nondecreasing, even for arbitrary within-band gap reorderings. If a
word satisfies g_t>=G_t/B, then its own credit is at least
(beta-eta)W/B. The normalized foreign bill stays in full. This permits
real reordering within bounded-ratio bands without adding arbitrary
potential-switch fees. A growing B has a growing factor; it is not free.

The outstanding useful target is an all-N word with a proved small
normalized correction bill, not another cap or Abel identity alone.

The historical-minimum alternative a_t=1/min_(s<=t)g_s is also
nondecreasing, and a_t*g_t>=1. With terminal1 its final price is1,
so it retains full unweighted own credit even for arbitrary gap order.
Its foreign terms are correspondingly larger than those using the
remaining-maximum price; the band-ratio loss has moved into that true
bill rather than vanished. This refinement was supplied by
joint_history_oct19.

## A joint rank-span lifting without summing all thresholds

Let phi be nonnegative, nondecreasing and subadditive on nonnegative
integer rank differences, with phi(0)=0. Define on the SAME input

    D_h^phi(x)=sum_(i+h<N) phi((x_i-x_(i+h))_+).

Then D_(u+v)^phi<=D_u^phi+D_v^phi. For a physical path with values
a,b,c, if a>c and b lies between them, this is subadditivity applied to
a-c=(a-b)+(b-c). If b lies outside, one of the two positive spans is
at least a-c, and monotonicity suffices. Sum over the actual paths.

Every negative-pair cancellation in the preceding proof therefore
continues to hold with D_h^phi. The finitely many small positive lags
are bounded by N phi(N-1). Consequently

    sum_h K(h)D_h^phi(x)<=C N phi(N-1).              (CF12)

The SAME conclusion holds for the integer-length critical kernel in
scratch-joint-history-oct19-critical-frame-capacity.md: its proof only
uses lag transitivity and the small-lag upper bound. In particular
phi(delta)=log2(1+delta) is subadditive, since
1+a+b<=(1+a)(1+b), and gives ONE O(NlogN) joint rank/physical bank.
All numeric differences are original global ranks, including inside
individual frames. There is no sum of n independently bounded rank
threshold costs or selection of fresh local numerical ranks.

The own exchanged pair of global span delta at smooth physical gap g
has positive credit K(g)phi(delta), comparable to g log(1+delta).
This is not the net drop. The full remaining terms are as follows,
and must be kept even for numeric-unit exchanges.

For sites i<j with g=j-i and exchanged keys a>b, an internal site z,
u=z-i, v=j-z, contributes to the drop:

* b<c<a: K(u)phi(a-c)+K(v)phi(c-b);
* c<b: K(u)[phi(a-c)-phi(b-c)];
* c>a: K(v)[phi(c-b)-phi(c-a)].

For an external site z<i set t=i-z. Its contribution is
[K(t+g)-K(t)] times

* 0 for c<b;
* phi(c-b) for b<c<a;
* phi(c-b)-phi(c-a) for c>a.

For an external site z>j set t=z-j. The analogous factor is

* phi(a-c)-phi(b-c) for c<b;
* phi(a-c) for b<c<a;
* 0 for c>a.

Here c=x_z, always distinct from a,b. Directly comparing the two
endpoint pairs proves these identities. Summing them and the own
credit is an EXACT local change of the rank-lifted potential. It is
valid for any microstate; no old-order preservation is used there.

Unlike the unweighted inversion kernel, numeric keys outside [b,a]
also contribute, since the weight of an inversion can change without
its orientation changing. Even span1 actions can have these extra
terms. Thus CF12 does not establish net g*log(delta) progress or a
new complexity bound. It supplies a joint initial bank at the desired
NlogN scale and the complete actual correction that a successful
rank/residue argument must estimate. Research remains active.

Fresh pure scratch_root_oct19_rank_lifted_ledger.py checked 292 ordinary
inputs (all permutations through N5 and random N6 through N12), 3430
actual inverted exchanges, using exact rational harmonic rank fees.
Rank-fee lag transitivity and every four-region identity passed. No
asymptotic production estimate or frozen tool was tested by that run.
