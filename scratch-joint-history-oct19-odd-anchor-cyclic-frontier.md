# A sparse-compatible odd anchor for the small-anchor candidate

2026-10-19. Positive construction detail, with the actual remaining
fee obligation kept explicit. This does not assert a new asymptotic
ordinary bound. It avoids treating a universally repeated h+1 anchor
as if the original sparse DE support conditions survived unchanged.

At a DE stage q the actual old expander checkpoint gives
F=sum |position(key)-rank(key)|<=C Nq. This remains true throughout
the subsequent inverted exchanges. Hence acquiring a complete gap
g>=h, where h is dyadic and h is within a constant factor of q/B,
costs at most2F/g=O(NB). The pointwise parent compiler may replace
that request without an extra per-parent charge.

Instead of buying h and h+1, buy h and Q=h+c, where c is any ODD
integer in [1,h). The oddness is the only coprimality condition needed
for the following actual checkpoint structure.

## OF1. Exact threshold frontier on one residue cycle

Fix one original numeric threshold. Because h is held, its LOW keys
on residue r form a prefix of length z_r. Put A_r=z_r+r/h and
r'=(r+c) mod h. Since Q=h+c is held, its actual order gives

    z_(r')<=z_r+1+floor((r+c)/h),
    A_(r')-A_r<=1+c/h<2.                           (OF1)

The permutation r->r+c is ONE cycle because h is a power of two
and c is odd. Summing its positive increments and using total
increment zero gives the true cyclic variation bound

    TV_(step c)(A)<=2h(1+c/h)<4h.                   (OF2)

This has the same scale as h,h+1's frontier bound. It changes the
residue coordinate to multiplication by c^(-1) modulo h; carries
must still be retained in real physical comparisons. The selection
does not license replacing physical positions by a permuted array.

## OF2. Choice of c can retain sparse-support exclusions

Using h+1 at every dyadic h would create many representations of
the SAME physical difference1: (h+1)-h=1. Uniform codegree and the
DE8 relation exclusion would be lost. This must not be silently
combined with the original tiny-span absorption.

There are h/2 odd choices for Q in [h,2h). Regard these as one
additional nongenerator choice at scale h in the offline DE8 family.
The count of excluded values for every previously selected short
relation is q_h^(1/4)=o(h), with q_h=h and the same sufficiently
small relation-length constant. Restricting to odd candidates costs
only a factor2. Thus an admissible Q exists while retaining the
global four-term and growing-relation guarantees. There are only
O(1) such extra anchor requests per dyadic scale; if scales are
rounded, a fixed bounded multiplicity is sufficient. No small-bias
condition is required of this single additional Q. The original
mixers at scale q still furnish their full endpoint expander.

This is a design option for a NEW deterministic word, not a claim
that the earlier lexicographically selected support already contains
these Q's. Acquisition cost and support selection must both be
included in its actual specification.

The added requests have gaps near q/B, so the old assertion that
EVERY pass requested by stage q has physical gap at least q is no
longer true. The old per-threshold endpoint cap still holds after
the original P_q mixers, but their O(q) stage binary-move proof does
not include these small-anchor acquisitions. Their ordinary O(NB)
cost must be paid separately. In particular neither RT's late bill
nor DE's binary O(N) can be transferred to the added calls by just
keeping their old requesting-stage labels.

## OF3. Fixed odd Q admits exact dyadic chip lumping

The coarsened-service structure is not restricted to Q=3^r-1 or
Q=h-1. Keep ANY fixed positive odd gap Q held. For every dyadic h,
write Q=Lh+c, with 0<c<h when h>1. In this paragraph z_r denotes
the NUMBER of LOW sites on that h-residue, whether or not that
runner is yet sorted. Define

    d_r=z_r+L+floor((r+c)/h)-z_((r+c) mod h).       (OF3)

All d_r are nonnegative integers and sum_r d_r=Q. Indeed every LOW
site on residue r' beyond its first L+carry positions maps backward
by the actual held gap Q to a distinct LOW site on residue r. This
count injection proves the inequality without assuming h held; no
physical runner has been freely sorted to obtain it. A single global
rank step increments exactly one z_r; hence it transfers one chip
from the unique incoming queue to that residue's outgoing queue.
The cycle step is c, which is coprime to h. Initial empty-LOW
queues have the fixed actual counts L+floor((r+c)/h).

Now take h'=h/2. Group fine residues by their residue modulo h'.
For every coarse r, the two fine successor residues also group
together. Their z terms combine to the actual LOW COUNT
of that h'-runner, and the two carry constants sum to
floor(Q/h')+floor((r+(Q mod h'))/h'). Therefore

    D_r=sum_(u mod h'=r) d_u

is EXACTLY the coarse formula OF3, on the same threshold and same
actual ordinary state. This is strong lumping of the original chip
process, with the SAME total mass Q through all dyadic refinements.
It does not independently choose legal frontier profiles at each h.

The actual departure log multiplicity H_h=sum_rank log(d_departure)
therefore has the same free coarsening inequality H_(h/2)>=H_h
and bound H_h<=N log Q as in the earlier special service model.
Conditional path likelihoods follow from the same lumping identity.
Neither statement makes H_h monotone under an ordinary complete
pass: actual long passes can increase OR decrease it. No fee
domination is inferred solely from this entropy or likelihood.

## OF4. Sparse support rules out short queue steps of a near-q mixer

There is one additional actual constraint if the new support is
selected with DE8, rather than taking an arbitrary coprime Q.
Suppose h<=q/B with q/h<=C_0 B, Q in (h,2h), g in [q,2q), and the
nontrivial relations involving this mixer have length>L(q). A
congruence g=jQ mod h gives an exact integer equality

    g-jQ-kh=0,
    |k|<=2C_0 B+2|j|.

Its coefficient length is at most1+2C_0 B+3|j|. Consequently

    dist_(Q-cycle)(g mod h,0)
       > (L(q)-1-2C_0 B)/3                           (OF4)

whenever that right side is positive. Here the distance minimizes
|j| in g=jQ mod h. The h coefficient is a real existing dyadic
anchor; Q is the selected additional odd gap; and g is a mixer, so
this cannot be dismissed as a pure-anchor relation or a balanced
commutator. Negative coefficients and carry are retained exactly.

In particular, if B is sufficiently below L(q), a GLOBAL-UNIT
exchange of a near-q mixer AT A Q-HELD STATE exchanges adjacent numeric rank
letters whose service moves use DISJOINT queues in OF3. They
commute in the actual chip process. Their departure-multiplicity
product, and hence H_h, is exactly unchanged by this unit exchange.
This is not because an arbitrary long physical gap has that property:
it uses the new support's joint relation guarantee with h and Q.

The checkpoint qualification is essential. A complete nonunit pass
preserves old Q-order only at its full endpoint, not necessarily
after each individual micro exchange. Inside a mixed insertion
pass a micro state may fail Q-order, and its d vector need not be
a nonnegative chip state. OF4 does not telescope H across such
invalid intermediate states or label every isolated unit in a mixed
pass with a legal H clock. A consecutive unit block beginning at
a Q-held state does preserve that order and has the stated property.

Zero H change does not pay the unit's move. The separate fixed-poset
unit-prefix mechanism is still needed, and nonunit actions can change
that poset. Middle rank letters in a nonunit exchange can interact
with these queues even when the two endpoint letters themselves
commute. Thus OF4 is a concrete queue-geometry restriction for a
potential future shared-fee proof, not an absorption of the remaining
ordinary mesoscopic moves.

## The remaining constructive obligation

The proposed positive use is a polylogarithmic ratio B=q/h. Buying
both actual anchors costs O(NB). A genuine same-input clipping
estimate such as

    W_(remaining stage)<=C N[B+log(q)/B]

would then yield a whole-word order improvement by balancing B.
No such estimate is proved here. In particular a single phase need
not cost N/B, and OF2's threshold variation cannot be independently
maximized for each original rank or phase. The actual old DE
exponential displacement constraint and the complete-pass history
must be retained when seeking that shared bill.

Fresh independent `scratch_joint_history_oct19_odd_anchor_lumping.py`
actually Q-sorts arbitrary ordinary arrays and checks the entire
global rank path on many dyadic queue scales, including scales NOT
held and scales greater than the real array length. Its 784 ordinary
histories, 39,592 rank steps, and 299,752 exact fine/coarse checkpoint
identities all passed. The chip nonnegativity, total mass Q, exact
rank-step transfer, same-state lumping, and H coarsening were checked.
