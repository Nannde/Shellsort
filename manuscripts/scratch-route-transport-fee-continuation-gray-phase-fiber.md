# First-band actual phase fibers from two greedy matchings

2026-10-17. Unregistered active construction. The aim is a joint hook/
phase bound on the SAME real rank edge, not an upper derived from
independently optimized thresholds. This note gives an exact all-size
realization of a controlled path family and exposes the matching-time
conditions the eventual encoding must respect.

## Geometry and true fixed-role entry

Let n>=2, q=2n, H=q(q-1)/2, and I=H+[0,n-1]. These are exactly the
original <q,q+1> holes in the first half-conductor basis. Its lower and
upper three-edge outside strips are genuinely held; the first-band
numeric-cover theorem is in the entropy agent's
`scratch-route-entropy-fee-continuation-first-band-cover.md`.
Let pi be the reflected-Gray order of the integers[0,n-1], and tau(i)
its unique execution time. For source coordinate s and sink coordinate
t, their actual physical sites are s and H+t; their gap belongs to the
band exactly when0<=t-s<n.

Take finite sets S,T containing all visited source and sink coordinates,
with initial marked source0 in S, and impose

    0<=t-s<n for EVERY s in S,t in T.                    (GF1)

This retains all source/sink cross pairs, rather than only path edges.
A marked path alternates R,L, starts at source0, and uses each source
and each sink at most once. It follows Gray times strictly increasingly.
Its R edges form a matching M_minus, and its L edges form a matching
M_plus. The former covers T and all S except possibly a terminal source;
the latter covers S\{0} and all T except possibly a terminal sink.

## Exact greedy matching time certificate

For any chosen matching M, write k(v) for its incident edge's Gray time,
and k(v)=infinity at its unmatched vertex. The matching is the actual
result of chronological greedy edge processing on S x T iff EVERY edge
(s,t) satisfies

    tau(t-s)>=min(k(s),k(t)).                           (GF2)

Necessity: earlier processing would find both vertices unmatched and
match them. Sufficiency: at the first purported disagreement, a chosen
matching edge cannot lose an endpoint early by GF2; an unchosen edge
cannot find both unmatched unless its time precedes both assigned times,
also contrary to GF2. Apply this separately to M_minus on S x T and
M_plus on(S\{0})xT. These are the two ADJACENT thresholds of one marked
key, not two unrelated color schedules.

## All-size q,q+1 ideal completion

Every Gray subsequence satisfying GF1--2 has an actual q,q+1-held
binary-ideal realization with a legal next-rank marked key at physical0.
The construction has no independently reset background:

* Let A=[minT-n+1,maxT] be all band-neighbors of T on the source side.
  Declare sites of S HIGH and other sites of A LOW.
* Let B=H+[minS,maxS+n-1] be all band-neighbors of S on the sink side.
  Declare sites H+T LOW and other sites of B HIGH.
* Also declare-q and-q-1 LOW, and0 HIGH. Take the <q,q+1> downward
  closure of all these LOW requirements, adding a sufficiently low
  common baseline to give finite runner counts.

By GF1 each of A,B has fewer than q integer sites. Thus there are no
positive <q,q+1> comparabilities inside either interval. The only
potential forbidden physical HIGH-before-LOW comparabilities run from
S to H+T, and every such difference lies in I by GF1, hence is a genuine
semigroup hole. LOW source sites precede HIGH sink sites. The extra LOW
sites-q,-q-1 precede A and cannot conflict. Therefore the partial ideal
is consistent; downward closure preserves every HIGH requirement.
Adding0 to LOW preserves q,q+1 order because its two required immediate
predecessors are LOW; all other semigroup predecessors follow transitively.
Thus0 really is a legal next numerical-rank key, not an all-HIGH ghost.

The initial inverse graph has NO edge from a selected source to an
outside sink or from an outside source to a selected sink. The selected
vertices therefore form isolated components of the TRUE initial inverse
graph. The standard long-band fixed-role argument applies because every
two band gaps sum to at least2H=q(q-1), a genuinely held order. No new
binary inverse edge is created; a matched endpoint retires. For example,
an initially LOW unselected source could only become HIGH by receiving
a HIGH from a site another band gap to its left; if it subsequently sent
that HIGH to an initially LOW selected sink, those initial endpoints
would violate the genuinely held sum of the two gaps. Thus outside
activity cannot preempt a selected vertex. This is an isolation argument
for the actual initial component, not a claim that all outside binary
flags stay globally unchanged.
The two adjacent binary trajectories restrict EXACTLY to M_minus and
M_plus. Their symmetric difference is the specified marked path, with
one ordinary smaller-endpoint fee per L. Real2g,3g parents are held
throughout because2g>=q(q-1) for every first-band g. The single-cut
completion then makes this one source a genuine integer q-periodic
permutation, retaining the entire marked path with zero error.

## What the construction contributes to the positive budget

No-revisit geometry alone permits very long abstract Gray paths. GF1
and BOTH greedy conditions retain the actual background restrictions;
our new constructor/replayer checks these at both thresholds and then
independently sorts the genuine numeric q-periodic completion.
It finds real first-band paths with q64/128/256/512 named fees5/9/13/26.
Their actual WHOLE-period ordinary densities are respectively
.296875,.34375,.2265625,.33203125. Large pointwise fee is sparse and does
not imply a growing ordinary average price. This family is a calibration
for the common phase budget, not a claimed ordinary lower or a final
negative result about the Gray word.

The directed hook splice of the same initial rank edge gives exact

    DeltaH=ln(h/s)+sum_ancestor ln(1+h/s_u).

For the first three named-fee maxima the values are9.5823,23.4750,40.2551;
for q512 it is5.9028, leaving residual26-5.9028=20.0972. Hence the hook
terms cannot be ignored or replaced by an injection of one event into
one ancestor. For q128 the growing ancestor sizes are exactly1,...,7,
h=93, and all marked source-event vertices lie OUTSIDE that ancestor
path. Instead the large h-node remainder can occupy many interleavings
with those small ancestor chains. This is an exact controlled setting
for the global agent's weak-composition/heap-labeling fiber approach.

The currently missing theorem is a polynomially controlled injection
from the phase choices to those real interleavings, giving for the SAME
rank edge f<=C logq+c DeltaH, uniformly over the full Gray compression
prefix. GF2 and the reflected Gray recursion must enter this injection;
abstract binomial capacity alone is an upper on available labels and
does not prove that2^f distinct labels exist. We continue on this actual
obligation. No final all-N moves/comparison gain is asserted.
