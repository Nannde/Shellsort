# Every complete gap sort flattens every held-runner interval population

2026-10-19. Root independently proposed and enumerated the claim;
history agent supplies the all-size monotone conservative height proof.
No asymptotic full ordinary sorting bound is asserted here.

The abstract conservative-monotone contraction argument is classical
Crandall--Tartar theory; see Lemma1.1 in Eitan Tadmor's
[CIME lectures](https://www.math.umd.edu/~tadmor/pub/PDEs/Tadmor.CIME-Lectures-98.pdf).
The shifted stop-loss proof below is a direct integer-lattice variant.
The application established here is the literal Shellsort q-front map,
simultaneous original-interval occupancy majorization, and persistent
cross-anchor concentration certificates. It is not a novelty claim for
the abstract conservative-monotone contraction principle.

## HM1. Infinite binary fronts give a boundary-free exact map

Fix arbitrary positive integers q and g. Index sites by Z. A q-held
binary array has, in each runner r+qZ (0<=r<q), a LOW prefix and HIGH
suffix. Represent its front by n=(n_0,...,n_(q-1)) in Z^q, with LOW
at r+qk precisely when k<n_r. The front n=0 is the globally sorted
vacuum with LOW at all negative sites and HIGH at all nonnegative sites.

The complete g-sort is well-defined: each g-chain differs from a sorted
front at only finitely many sites. It preserves q-heldness. One proof
uses pointwise binary monotonicity: q-heldness is x<=shift_q(x);
Q_g is monotone and commutes with global translation, hence
Q_g(x)<=shift_q(Q_g(x)). Write T_g(n) for its output q-front.

This exact integer map has three elementary properties:

    n<=m implies T_g(n)<=T_g(m),
    sum_r T_g(n)_r=sum_r n_r,
    T_g(n+a*1)=T_g(n)+a*1, for every integer a.       HM1

The first is monotonicity of binary sorting. The second is conservation
of the finite LOW excess relative to the sorted vacuum; the vacuum is
fixed. The third translates the whole physical front by qa sites.

## HM2. Differences of any two fronts contract in majorization

Take ANY u,v in Z^q, not necessarily ordered, and any integer a. Put

    w=min(v,u+a*1), componentwise.

By monotonicity and translation equivariance,

    T_g(w)<=min(T_g(v),T_g(u)+a*1).

Subtract T_g(u), sum, and use conservation in HM1. For
k=v-u and k'=T_g(v)-T_g(u) this gives

    sum_r min(k'_r,a)>=sum_r min(k_r,a).             HM2

Also sum k'=sum k. Since k,k' are integer vectors, the inequalities
at integer a interpolate to all real a. The usual stop-loss criterion
for majorization therefore yields

    T_g(v)-T_g(u) is majorized by v-u.              HM3

This is stronger than only L1 or L-infinity nonexpansion. In particular
every convex sum of the signed front differences is nonincreasing.
No differentiability, stochastic Jacobian or continuous relaxation is
needed; the minimum comparison is exact on the integer lattice.

## HM3. Original numeric intervals in literal finite permutations

Let x be any finite distinct-rank permutation on sites0,...,N-1 that
is q-held. Fix an original numeric interval I=(a,b]. For each threshold
tau use LOW at actual ranks<=tau and HIGH at ranks>tau, pad all negative
sites by LOW and all sites>=N by HIGH. This is the preceding exact
infinite q-front. Finite complete insertion Q_g agrees with its infinite
vacuum extension, because no vacuum site can participate in an inversion.

Thresholding by a nondecreasing map commutes with complete gap sorting.
Thus the two actual interval boundary fronts u<=v are transformed by
the SAME T_g. Their difference k=v-u is exactly the vector of numbers
of original I-keys in the q residue chains. HM3 proves that its actual
output vector k' is majorized by k.

Consequences, simultaneously for EVERY original numeric interval and
EVERY complete future gap sort while q remains held, include

    max_r k'_r <= max_r k_r,
    sum_r (k'_r)^p <= sum_r k_r^p, for p>=1,
    sum_r k'_r log k'_r <= sum_r k_r log k_r,
    H(k'/|I|)>=H(k/|I|).                             HM4

Every later complete sort preserves q-heldness, so these monotonicities
hold through an arbitrary subsequent legal gap word, with repeats and
nonmonotone gap order allowed. The assertion is at COMPLETE pass
endpoints; it does not silently apply to each successful micro-exchange.

The proof also compares two unrelated q-held binary fronts, through
HM3, and so is not restricted to nested threshold fronts.

## HM4. What this does and does not yet pay

An actual maximum-occupancy or convex-population bound acquired at one
held q checkpoint can now be reused throughout the entire later word.
No independent future maximum or per-stage reinitialization is needed.
Together with PE's entropy of permanently frozen residue refinements,
this supplies a second genuine common-history population monotonicity.

It does not by itself admit every successful ordinary exchange: an I--I
swap leaves I's occupied-site set unchanged, and even the populations of
all subintervals can stay at0/1 while their keys rearrange. A move payer
must retain its actual admission/defect term. No full worst-case
improvement follows merely from HM3--4.

Fresh `scratch_joint_history_oct19b_held_majorization_check.py` realizes
5,400 infinite-front transforms with explicit finite vacuum padding,
83,700 signed stop-loss inequalities, and2,700 ordered interval-front
pairs. It checks conservation, heldness, integer shift equivariance,
all top-coordinate partial-sum inequalities and squared-population
contraction, including negative heights and unordered front pairs.
It completed with exit code0; these checks are separate from the proof.

## HM5. Convex divergences also propagate through all divisor anchors

Suppose the current held anchor q is replaced by an exactly acquired
divisor q', with q=bq'. Let I have D>0 keys. At each complete intervening
pass the old q remains held, so HM3 applies to its actual occupancy k.
At the new q' checkpoint its occupancy is simply the fold

    F_s=sum_(r congruent s mod q') k_r.

For ANY convex function phi, Jensen within each b-element fiber gives

    (1/q') sum_s phi(q' F_s/D)
       <=(1/q) sum_r phi(q k_r/D).                  HM5

Fixed-q majorization gives the same inequality during all intervening
complete passes. Hence the normalized convex divergence

    D_phi(q,I)=(1/q)sum_r phi(q k_r/D)

never increases over an ENTIRE schedule of nested divisor anchors,
with arbitrary legal complete gap words between anchors. Acquisition
of the new anchor is itself part of that actual word, so no separate
favorable checkpoint or unpaid reset is inserted. The old q-majorization
is applied through the new anchor pass, and only then is the actual
occupancy folded.

For phi(z)=z^2 this gives a common nonincreasing stock

    q sum_r k_r^2-D^2.                             HM6

For phi(z)=z log z it gives the Shannon deficit

    log q-H(k/D).                                 HM7

If the initial anchor q0>=N is vacuously held, each original interval
I has D unit occupied residues and deficit log(q0/D). At the final
anchor1 every such deficit is0. These are simultaneous original-interval
stocks across all phases, rather than per-phase maxima. Finite one-step
majorization alone did not state this normalized folding consequence.

As before, neither HM6 nor HM7 is by itself a move-admission theorem.
An internal permutation on unit occupied residues can cost moves while
leaving the population vector's convex sums unchanged. The new result
provides a rigorously shared cross-phase concentration budget whose
actual cache/interface admission remains to be proved.

## HM6. Simultaneous equality identifies a whole-runner packet permutation

Fix a held q and two actual endpoint permutations x,y, where y is
obtained by any subsequent complete legal word. For every original
numeric interval I let C_I(x)=sum_r k_r(I,x)^2. HM says C_I(y)<=C_I(x).
Suppose equality holds for ALL original intervals, including singletons.
For original ranks a<b, take the rectangular second difference

    C_[a,b]-C_[a+1,b]-C_[a,b-1]+C_[a+1,b-1].

Expanding the count squares shows that this is EXACTLY twice the
indicator that a,b occupy the same physical residue modulo q. Hence
simultaneous equality preserves the equivalence relation on original
keys defined by sharing a q-runner. The nonempty old runner packets
therefore correspond bijectively to nonempty new runner packets; there
is one permutation of those packets sending the old residue-label word
to the new one. Conversely such a global packet permutation preserves
every C_I and indeed every symmetric interval-population functional.

Since both endpoint arrays are q-held, keys within each packet occur
in their fixed original numeric order. Thus no further independent
internal permutation is hidden inside this equality class. Actual
zero-production motion for ALL interval stocks is precisely a routing
of complete sorted packets to other q-runners of the same capacity.

This applies also if the individual C_I have zero total drop across a
whole word: each drop is nonnegative, so every complete intermediate
pass preserves every C_I and has a possibly different whole-packet
permutation. The number or cost of those successive packet routings is
NOT thereby bounded. In particular the statement is a residual-motion
classification, not a free charge of q-periodic/packet motion to entropy.
It isolates the exact equality class for a future quantitative defect
argument, and avoids treating zero convex production as zero moves.

## HM7. For a pass at least the held anchor, the equality class is inert

There is a useful sharper admission statement in the regime g>=q.
Let y=Q_g x for a finite q-held ordinary input. If every C_I has zero
drop, HM6 routes each complete sorted old q-runner packet to one whole
new q-runner of the SAME capacity. The finite runners have normalized
index sets {0,...,n_r-1}. Since their sorted keys retain their internal
order, a key of old runner r at normalized index k ends in the new
runner pi(r) at the SAME index k. Its physical displacement is exactly

    pi(r)-r, of absolute value less than q.

Every key's displacement under a complete g-sort is an integer multiple
of g. Thus g>=q forces pi(r)=r on every nonempty runner, and y=x.

Consequently every genuinely nonzero complete g-sort with g>=q from
a q-held state causes a STRICT drop of at least one original-interval
quadratic population stock. Conversely y=x gives zero drops. This
applies to the literal DA rough cores g>K once K is held, even though
the generic small-gap equality class in HM6 can have actual motion.

This is exact equality admission. It supplies no uniform lower bound
on a useful weighted sum of interval-stock drops per successful move;
the detecting interval can be long and its stock can be expensive.
A quantitative all-history tariff is still required for a complexity
improvement. No positive drop is silently identified with one paid move.
