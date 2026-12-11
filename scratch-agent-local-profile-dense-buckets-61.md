# Local profile payments and a dense dyadic-bucket obstruction

2026-10-11. Independent note. All registered files and the shared
manuscript remain unchanged. This keeps one actual atom trajectory
when refining the maximum-record-step bound, gives a family where the
refinement recovers quadratic cost, and identifies a remaining gap in
a static record/Fourier dichotomy. No arbitrary-order terminal lower
is asserted.

## 1. Exact state-dependent local payment

Use the proved closed source A_H and its actual descendant atoms under
Q. At strict effective record q_j, let S_j be the multiset of active
atom half-sizes h>=q_j. Each such atom has actual cost

    w(h,q)=q*a*(a+1)/2, a=floor(h/q),

and exact ordinary inversion drop Delta(h,q), given by its AT1 output.
The proved whole-pass inequality is

    Delta(h,q)<=[2(h-q)+1]*w(h,q).

Consequently the SAME-input cost satisfies the finer weighted bound

    W_Q(A_H)>=sum_j sum_(h in S_j)
                   Delta(h,q_j)/[2(h-q_j)+1].    (LP1)

Every term pays only its atom's distinct actual successful events in
that pass. This is a state-dependent refinement of one global maximum
step b. It is not an addition of independently optimized witnesses.
All ingredients follow from the exact atom cost functional.

Other explicit local obligations, also on the actual multiset, are

    w_j >=(1/2)*sum_(h in S_j) h,
    w_j >=(1/(4q_j))*sum_(h in S_j) h^2.         (LP2)

Indeed h<(a+1)q<=2aq for a>=1, so q*a*(a+1)/2>=h/2, and
2a(a+1)>=(a+1)^2>(h/q)^2 gives the second bound. The half-mass
M=sum atom h drops in that pass by exactly sum_(h in S_j) floor(h/q).
Thus a profile can be studied through actual active mass and its
fragmentation, without replacing that mass by an initial reserve
which an earlier jump has already compressed.

## 2. Restart after a large early jump

At any actual cut, let the current effective barrier be r and current
atoms have half-sizes h_i<r. Let I=sum_i h_i(h_i+1)/2. Suppose the
remaining word contains gap 1, and the strict record decreases starting
from barrier r have maximum beta. Applying the AT pass-average proof
only to this ACTUAL suffix gives

    W_tail>=I/(2beta-1).                         (LP3)

Its initial state is the proved output of the earlier history, not a
new chosen input. If it has half-mass M and T nonempty atoms, Cauchy
implies

    I>=(M^2/T+M)/2,
    W_tail>=M^2/[2T(2beta-1)].                   (LP4)

More generally partition actual record stages into intervals. If an
interval has inversion drop I_start-I_end and maximum record decrease
beta_interval, its moves pay that drop divided by 2beta_interval-1.
Summing these disjoint time intervals preserves one input and one
history. Unpaid end states are retained for subsequent intervals.

A single first gap q, H=a*q+eta, leaves exact half-mass M=H-a and
at most 2a+1 nonempty atoms. Therefore an early large jump with bounded
a followed by a fine record tail can retain a quadratic suffix
obligation. Its global maximum jump does not capture that obligation.

Concrete infinite family: take H=2r, N=4r, r>=2, input A_(2r), and
execute first gap r. Exact output is two A_(r-1) atoms plus four
singletons, at cost 3r. Execute r-1,r-2,...,1 next. Both actual atoms
follow unit-step routers, at suffix cost r(r-1). Thus

    W=r^2+2r.                                  (LP5)

All other gaps >=r can be inserted AFTER first gap r as no-ops, making
a full-gap word if desired. The global b=r+1 bound gives only r;
LP3 at the cut after first gap gives the exact suffix r(r-1). This
quantifies the failure of a global maximum step to retain later fine
record payments.

## 3. A dense full-gap family cheap on every atom size

Let N=2^k. Define the dyadic-bucket word by taking

    q=2^(k-1),2^(k-2),...,1

in that order and, at each q, executing the bucket

    (q,q+1,...,2q-1).                           (LP6)

The buckets partition all gaps 1,...,N-1. Gap 1 is the LAST pass, so
truncating at first gap 1 still leaves the entire dense gap set.
Strict records are exactly the dyadic minima. The remaining passes
in each bucket are nonrecords.

For EVERY 2<=H<=N/2, use A_H plus identity padding. The first effective
record is q=2^floor(log_2 H). Its next record is q/2; hence its maximum
record decrease satisfies

    b_H>=q/2>H/4.

Thus there is no macroscopic H with a small maximum record decrease
on this schedule. Nevertheless its exact atom-source cost obeys

    W_(LP6)(A_H)<=H*[1+floor(log_2 H)].          (LP7)

Proof: before each effective record q, every atom has h<2q (at the
first record H<2q; later max h<=previous_record-1=2q-1). Hence a=1
on every active atom, with cost q<=h. Total atom half-mass never
exceeds H. There are 1+floor(log_2 H) effective levels. Nonrecord
bucket passes are inert on this source by the exact closure theorem.

This simultaneously has a dense original used-gap set, large b_H for
all atom sizes, and only O(H log H) on those sources. It leaves an
explicit family uncovered by a dichotomy consisting only of the
small-maxjump atom bound and a STATIC sparse-used-gap Fourier test.
It does not disprove an order-sensitive Fourier argument accounting
for actual bucket passes, or claim that this word's worst input has
O(N log N) moves.

## 4. Nonrecord gaps cannot be deleted for a new Fourier witness

The atom-source no-op assertion is source-specific. Here is an actual
counterexample to treating the record subword as equivalent on arbitrary
inputs. For N=2q, q>=2, define

    x_0=2, x_1=0, x_q=3, x_(q+1)=1;
    x_i=2i, x_(q+i)=2i+1 for 2<=i<q.

This is a permutation and is already q-sorted, so the first q-pass in
the top bucket is inert. The next nonrecord gap q+1 makes exactly one
successful swap: positions 0,q+1 hold consecutive ranks 2,1. Every
other input (q+1)-chain pair is increasing. Therefore

    W_q(x)=0, W_(q+1)(x)=1.                     (LP8)

The sparse dyadic record set cannot simply replace the complete
bucket word when choosing a different Fourier source. The omitted
passes may be active on that source and must be included in its
actual history and constraints. LP8 establishes this logical obstacle;
it does not rule out selecting a special common witness whose
intervening passes can be proved compatible.

## 5. Relation to the new dense-record entropy theorem

An entire dense gap SET need not yield dense multiplicative RECORDS.
LP6 illustrates the difference: record ratios remain 2. In contrast,
the descending Pratt gap word has records whose multiplicative mesh
tends to zero, so the separate dense-record entropy theorem proves
omega(N log N) on this same atom source without a static Fourier
reduction. Arbitrary reordering of Pratt or all gaps can destroy that
record profile; that remaining case requires another argument.

## 6. Audit

The verifier executes actual complete insertion, checks LP1/LP2 and
the cut/suffix accounting, checks LP5 as an exact whole trajectory,
checks complete dyadic bucket words on several H within each N, and
checks the arbitrary-input nonrecord witness LP8. It does not infer
universal growth or a schedule worst-input upper from these examples.
