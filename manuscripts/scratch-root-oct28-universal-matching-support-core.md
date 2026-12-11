# Exact compulsory single-gap core of arbitrary-order matching Shellsort

Provenance update: Rosales et al.(2004), Lemma2/Corollary3 already give
the underlying nondivisor-sum fact and arithmetic classification
{1,2,3,4,6}. The present Shellsort statement applies that classical
structure via HC and the paid compiler. See AB6 in
scratch-root-oct28-cut-lp-asymptotic-boundary.md for the primary source.

2026-10-28. All-size support theorem within the UNIVERSALLY MATCHING
complete-pass class. It does not prove a matching complexity bound for
unrestricted Shellsort, nor a saving over Pratt. The positive part gives
an explicit fully paid O(Nlog^2 N) sorting word omitting any one optional
gap. The negative part explains why individual necessity cannot supply a
growing support lower in this arbitrary-order class.

The OLD HC1--3 criterion is reused: a noninert gap q is matching on every
original input after a fixed prefix iff its2q and3q orders are held or
vacuous. The OLD MR recursive compiler and preservation are also reused.

## UC1. The exact intersection

For N>=2 let U_N be all fixed words that sort every distinct-rank input
by standard complete insertion and whose every pass is matching on EVERY
original input. Arbitrary gap order and repetitions are allowed. Ignoring
vacuous requests, define the compulsory single-gap set

    K_N = intersection_(w in U_N) support(w).

Then

    K_N={1,2,3,4,6} intersect {1,...,N-1}.             UC1

This includes arrays of every size, not just a subsequence or a finite
experiment. The word witnessing optionality may depend on which gap is
being omitted. UC1 does NOT assert simultaneous omission of all optional
gaps, nor the existence of a constant-pass sorting word.

## UC2. Necessity of the five gaps

A universally sorting word must execute1: reversing just an adjacent
rank/position pair is fixed by all gaps>=2. Before the FIRST1 request,
orders2 and3 must be held when they are in range. No request1 has yet
occurred, so neither order can be synthesized from smaller positive gaps:
2 requires explicit2, and3 requires explicit3 (the alternative2+1 is
unavailable). Thus2 and3 are compulsory whenever nonvacuous.

Immediately before the first2 request,4-order must be held if4<N.
The first1 request cannot have occurred earlier, since its matching
premise would require2 already held, which before a first2 can only
come from1 itself. Equivalently, the first requested gap in{1,2} cannot
be1. Thus neither1 nor2 has been available at this checkpoint. Without
them, a positive representation of4 must be the explicit generator4.
Hence4 is compulsory.

Finally, consider the first request in{2,3}, which exists when6<N.
It requires6-order, because6 is respectively its triple or double
parent. Neither2 nor3 has been executed, and1 cannot precede both.
A representation of6 using positive previously requested gaps excluding
1,2,3,6 cannot exist: the remaining candidates4 and5 cannot sum to6,
and larger ones exceed it. Therefore6 was explicitly executed earlier.
All reasoning occurs at actual fixed-prefix checkpoints and includes
arbitrary repetitions and nonmonotone order.

## UC3. A nondivisor split for every other positive integer

Let h>=5 with h!=6. Define positive integers a,b by

    if h is odd:       a=(h-1)/2, b=(h+1)/2;
    if h=0 mod4:       a=h/2-1,  b=h/2+1;
    if h=2 mod4:       a=h/2-2,  b=h/2+2.

The last case starts at h10, so always1<a<b<h. In each case a+b=h,
but NEITHER a nor b divides h. Indeed b lies strictly between h/2 and h.
For a, the remainders h-2a are respectively1,2,4. In the first case
a>=2; in the second a is odd>=3; in the third a is odd>=3. None divides
that corresponding remainder.

Fix N>h. Starting with the vacuous semigroup, run the actual recursive
matching acquisition of a, then b, skipping every semigroup-held request.
Every helper used in the first call is a positive multiple of a, and
every helper in the second is a positive multiple of b. Since neither
divides h, neither call can request h. Nevertheless both a and b are
genuinely held at the checkpoint, so h=a+b is now held.

Now run the same matching acquisition of1, skipping already held requests.
If it ever considers h, that request is an identity and is skipped. This
last call really sorts the ordinary array. The ENTIRE fixed word is in
U_N and never executes h. It is selected before input and works on every
ordinary input, with the same parents valid for all binary thresholds.
This proves the optionality direction of UC1.

## UC4. Full cost and scope of the constructive omission

Let P_N(q)=#{(u,v)>=0:q2^u3^v<N}. The recursive support is contained
in the union of the three smooth cones rooted at a,b,1. Hence

    passes <=P_N(a)+P_N(b)+P_N(1)<=3P_N(1)=O(log^2 N),
    B=sum_executed_g(N-g)<=3N P_N(1)=O(Nlog^2 N).

Every actual pass is matching, so the existing literal accounting gives

    W(x)<=N*passes/2,
    B<=C(x)<=(3/2)B,
    2B<=TOTAL(x)<=3B.                                 UC2

All setup, helper and completion scans are paid. This is an all-size
sorting upper with one prescribed omission, not a lower-cost replacement
for an arbitrary original word. In particular no pointwise move
comparison to Pratt, or to the prior word containing h, is asserted.
It is consistent with MR's full-support move-optimum reduction, which
goes in a different direction and pays a different scan bill.

## UC5. Joint necessity survives:8 or9 must be executed

For every N>=10, EACH of8 and9 is individually optional by UC3, but
every word in U_N executes at least one of them. Suppose both were
omitted, and consider the first request among{2,3,4}. It cannot be2,
since its double4 cannot yet be held: without1,2,3,4, no positive sum
equals4. The first1 cannot precede this point either.

If the first request is3, its parent9 must already be held. Without
1,2,3,4,8,9 among earlier requests, the positive candidates below9
are5,6,7; neither one nor a sum of them gives9. Contradiction.
If the first is4, its parent8 must already be held. The same exclusion
leaves5,6,7 below8, again with no possible representation. Contradiction.

Thus{8,9} is a compulsory hitting set even though its intersection with
the single-gap core is empty. The restriction N>=10 is essential: at
N9 the9-order is vacuous and there are matching words omitting8.

This small joint example pinpoints the next lower-bound obligation.
Universal acquisition requires choices among alternatives; one cannot
sum individually compulsory smooth requests, since beyond the five
core gaps none is compulsory. A growing scan lower must instead control
compatible choices, their chronological dependencies, or actual cost.
UC1 itself supplies no such growing bound and does not solve the goal.

## UC6. Independent executable audit

Constructor: scratch_root_oct28_universal_matching_omission.py.
Verifier: verify_root_oct28_universal_matching_omission.py.

The verifier independently explores complete finite semigroup state
graphs for every forbidden single gap at N2..14:91 exact feasibility
decisions agree with UC1. It checks9995 integer nondivisor splits and71
constructed words; eight extra forbidden-pair decisions at N9..16
confirm the boundary in UC5. It checks the
words by recomputing closure with explicit positive pair sums
rather than the constructor's bit shift. It executes82208 ordinary/
binary histories and412800 literal matching passes, checking all parent
orders, disjoint exchanges, exact W/C/B and final sorting. The JSON is
PASS. These are finite audits of the all-size proofs, not asymptotic
complexity evidence.

For example at N16, an8-omitting word is

    12,6,9,3,10,5,4,2,1,

with exact scan bill92. A9-omitting word is

    8,12,4,10,15,5,6,2,3,1,

with scan bill94. Each includes the other member of the joint{8,9}
obligation. Neither scan count improves Pratt's83 at N16.

The main objective remains ACTIVE/OPEN. The secondary small-k result
remains as separately accepted; no new agent work is needed for this
main-direction support theorem.
