# Whole-history payment before a success component becomes large

2026-10-19 root continuation. This pays an actual subset of the original
nonmatching DE word by O(N log N). It is not a new whole-word upper and
is not a stopping point. The original numeric input, all external swaps,
and every insertion pass remain in the trajectory. No Lean verification
or priority claim is made.

Use the live DE8 support and DE6 displacement moment from
`scratch-route-transport-word-oct19-directed-expander-word.md`, the
physical-edge theorem RC1 and insertion truncation RC3 from
`scratch-route-transport-word-oct19-moving-rank-cache.md`.

## SCC1. Use the component immediately BEFORE each actual exchange

The vertices of a DSU are the ORIGINAL keys. Immediately after every
successful adjacent-runner exchange, union its two key components.
For a current component C, let S(C) be the original physical positions
of its keys, at the beginning of the entire sorting word. At EVERY
microstep its keys occupy exactly S(C). An internal exchange preserves
this set; an exchange joining C,D preserves their union and creates the
component C union D. This proves the assertion by induction.

The historical components form a laminar family, with singleton leaves
and binary unions. For ANY integer K>=1, its maximal nodes of size at
most K are disjoint and partition all original keys. Call these nodes
C_1,...,C_s. Every current component of size at most K is contained in
one such node. Consequently EVERY exchange whose endpoints are already
in the SAME current component of size at most K has its physical edge
inside ONE of the fixed disjoint pools S(C_i), each of size at most K.

These pools are allowed to be defined using the completed history: they
are an accounting partition, not an input-dependent schedule choice.
No component or physical pool is restarted at a scale checkpoint.

The classification must be microstep-current. In the original
nonmatching insertion pass, keys from an old PASS-ENTRY component can
leave its original sites after earlier external exchanges in that same
pass. A pass-entry version of this proof would be invalid. Current
components have no such problem. Exchanges joining DIFFERENT current
components number at most N-1 over the ENTIRE history, but this fact
does not pay the later internal exchanges in their possibly large union.

## SCC2. A shared edge pool, without membership-edit charges

Fix any group of passes with support S satisfying RC1 at relation length
L, and choose K with L>=64 log(2K). For the accounting partition above,

    sum_i e_S(S(C_i)) <= 2 sum_i |C_i| log_2 |C_i|
                      <= 2 N log_2 K.                  (SCC1)

Suppose a retained part of this actual group's exchanges uses each
physical edge at most t times. Its current-small-component internal fee
is then at most

    W_small,retained <= 2 t N log_2 K.                  (SCC2)

External exchanges and the other groups still determine all the actual
components. They are not deleted or frozen. There is no hook term here
because each small current component stays inside its original pool
until it merges; all the smaller historical pools are already contained
in the same maximal node. The theorem says nothing about work AFTER
the current component exceeds K.

## SCC3. Apply to the actual nonmatching DE scale groups

For all sufficiently large j, group the dyadic stages with

    2^j <= log q < 2^(j+1).

Let ell_j be the minimum DE8 relation length in this group, and put

    K_j = floor(exp(ell_j/128)).

Beyond a fixed absolute j_0, K_j>=2, 64 log(2K_j)<=ell_j, and

    log K_j <= C 2^j/(j+1).                            (SCC3)

The group's mixers TOGETHER WITH ALL dyadic anchors satisfy RC1 with
L=ell_j: any nonzero mixer relation of length at most ell_j contradicts
DE8 at its largest participating mixer scale. Pure anchor relations
remain the background coordinate in RC1. Relations involving omitted
smaller-scale mixers are not being asserted absent.

There are at most P_j<=C 4^j actual passes in this group. RC3 discards
whole insertions having at least

    t_j = C_0 log(2P_j) <= C_1(j+1)

leftward runner steps. Uniform actual degree tails give an O(N) price
for ALL discarded exchanges of this group. Every retained physical
edge is used at most t_j times, because each gap is executed once.
Apply SCC2 to the maximal-small-component partition with K=K_j, taken
over the complete original history. Including discarded small-component
events at their already-paid total price gives

    W_small,j <= C N + C N t_j log K_j <= C' N 2^j.     (SCC4)

The finitely many earlier j have a fixed finite gap support below a
fixed absolute physical cutoff. DE's per-pass ordinary O(N) bound pays
their whole fee by O(N), with an absolute, possibly enormous constant.
Summing SCC4 geometrically over j<=log_2 log N proves

    W_DE,internal while current size<=K_j = O(N log N). (SCC5)

The threshold is genuinely growing:

    K_j = exp(Theta(log q/loglog q))

uniformly within each group, up to fixed constants in the exponent.
This is stronger than just excluding a single short-cycle witness in
components of size O(L(q)). It pays the whole actual internal subhistory
of all components below the growing threshold, across all passes of
each group, including repeated physical edges in ordinary insertion.

## SCC4. What is still required

SCC5 and the at most N-1 actual union events leave internal exchanges
whose immediately preceding component already has more than K_j keys.
Such a component can form very early; this theorem gives no bound on
the fraction of total work left there. In particular it does not imply
W_DE=O(NlogN), does not bound comparisons/scans, and does not transfer
DE8 to the 2/3-parent compiler. The constructive task remains to pay the
large-component cyclic mesoscopic traffic, or change the schedule so
that this traffic is bounded. The research continues.

The companion structural checker uses literal complete insertion and
ordinary permutations. It checks the microstep site invariant, the
laminar maximal-node partition, containment of every counted physical
edge, and the retained multiplicity/edge-pool inequality. Its small
examples do not replace DE8's all-size relation proof or RC1.

## SCC5. The symmetric future-history payment

The same accounting can also be run BACKWARD from the actual final
sorted permutation. Reverse the complete list of successful exchanges;
these reversed transpositions need not be inverted and are used only
to define an accounting DSU. Union their two original numeric keys in
reverse time. The site-invariance proof in SCC1 uses only transpositions,
so it holds here too: every reverse-current component occupies exactly
its ORIGINAL sites at the beginning of this reversed history, namely
the numeric rank sites of its keys in the true sorted endpoint.

At a forward event, reverse-current components are therefore generated
by all STRICTLY LATER actual events. If the event joins two distinct
such components in reverse time, classify it as reverse-union; there
are at most N-1 of these over the entire word. Otherwise both keys lie
in one reverse-current component, and its physical edge is inside that
component's fixed final-site set. For each K, the maximal reverse nodes
of size at most K again partition the keys into disjoint site pools.

Apply the SAME RC1 edge cap and RC3 retained multiplicity to those
pools, without asserting that the reverse process has insertion-degree
tails. All long insertions are still selected and paid in FORWARD actual
insertion time. The retained edge multiplicity remains the same under
reversal. Thus SCC2--SCC5 give the additional whole-word payment

    W_DE,internal while strictly-future component size<=K_j
        = O(N log N).                                  (SCC6)

This is not a new independent input or a reset at future checkpoints.
The full ordinary history, including every discarded and uncounted
event, defines both laminar families.

After paying forward unions, reverse unions, and BOTH small-component
subbills, every remaining event has its two keys already joined by past
actual successes AND joined by strictly future actual successes, with
both components larger than the growing K_j. It lies inside a large
two-sided cyclic interaction core. This makes the remaining obligation
more specific; it does not bound how much cost that core can contain.
In particular the two-sided property alone does not imply a large cube,
many independent inverse choices, or a small separator for the actual
success graph. Those assertions would require additional proofs.

Fresh forward-and-reverse structural calibration completed 24,000
ordinary histories with 181,846 successful exchanges. It verified 13,017
retained forward-small internal exchanges and 10,858 retained
strictly-future-small internal exchanges, along with the site invariants,
both laminar partitions, every counted physical-edge containment, and
the common forward insertion multiplicity bound. It did not evaluate an
astronomical DE tuple or claim to replace the all-size support proof.

## SCC7. A larger two-sided component region has a sub-baseline total bill

Use the additional recent-window selection LR7--LR8, now explicitly
adopted in the LIVE DE13 tuple. No old tuple is asserted to have it.
Write k=log_2 q for the integer stage exponent. For every sufficiently
large integer j, partition the stage exponents in [2^j,2^(j+1)) into
consecutive chunks of at most j exponents, merging a final short chunk
with its predecessor if desired (then the bound is2j instead of j).
There are O(2^j/j) chunks. Their physical scale ratios are at most2^(2j),
a fixed power of log q, so each is within LR7's recent-scale window.

Every chunk in this bucket, together with ALL dyadic anchors, therefore
has common nontrivial mixer relation length at least

    ell_j >= c 2^j/log(j+2),

for an absolute c>0 and all sufficiently large j. Integer roundings
only increase the fixed initial cutoff. Choose

    K_j=floor(exp(c' 2^j/log(j+2)))

with c' small enough that 64log(2K_j)<=ell_j. The component accounting
partitions in SCC1 and SCC5 are still defined on the ENTIRE actual
history. They are not restarted at a chunk's first pass.

A chunk has at most P_j<=C j2^j original DE passes. Apply the actual
forward insertion tail cutoff t_j=C_0 log(2P_j)<=C_1(j+1). Its entire
discarded long-insertion fee is O(N). Retained physical edges have
multiplicity at most t_j. SCC2 applied to maximal small-component
nodes consequently pays its counted internal exchanges by

    C N+C N t_j log(2K_j)
       <= C N+C N (j+1)2^j/log(j+2).

This holds both for past-current components and for strictly-future
components. Reverse components use the SAME forward-discarded
insertions, with no assertion about reversed insertion tails.
Summing over the O(2^j/j) chunks gives at most

    C N 4^j/log(j+2)

for the entire exponent bucket. For J=floor(log_2 log_2 N), geometric
summation bounds the sum of these prices by C N4^J/log(J+2). Thus
the actual whole-word union subbill is, for sufficiently large N,

    W_(internal and at least one of past/future size<=K_j)
          = O(N log^2 N/logloglog N).                 (SCC7)

As usual the finitely many smaller stages and lengths are paid with
one enlarged absolute constant. One may equivalently use denominator
1+logloglog N above a fixed positive triple-log cutoff.

For q in this bucket the threshold is bounded below by

    exp(c_0 log q/(1+logloglog q))

after enlarging the fixed cutoff and reducing c_0. This is much larger
than SCC5--6's exp(c logq/loglogq) threshold. The smaller region still
retains its earlier stronger O(NlogN) price; it is not replaced by the
weaker bound. At most2(N-1) forward/reverse union events can also be
included at their true unit price.

SCC7 is a genuine same-input total price for a larger growing portion
of the ORIGINAL nonmatching word, with ALL other events retained. It
is strictly o(Nlog^2 N) for that portion. It is NOT an unrestricted
o(Nlog^2 N) bound: the remaining events can lie inside both past and
future components larger than this new threshold. There is still no
proved small mass for that giant cyclic core, and comparisons/scans
retain their full original costs. This is a stronger boundary for the
ongoing whole-history argument, not a stopping result or final-order
improvement. No registration or Lean verification is claimed.
