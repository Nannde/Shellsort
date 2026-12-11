# Cost-preserving triangle calculus on one actual numerical history

2026-10-19. Unregistered constructive continuation. This is an exact
comparator identity with a cost coordinate, not an improved Shellsort
bound. No registered source, verifier, or registration was changed.

For three fixed physical sites i<j<k, let C_ab compare the current
values at a,b and send the smaller to a. Products below are read in
execution order from left to right. Count one unit precisely when the
two values exchange. All values are distinct.

## CT1. Equal output and equal real cost

The words

    C_ij C_ik C_jk,       C_jk C_ik C_ij,
    C_ij C_jk C_ij,       C_jk C_ij C_jk

all sort these three sites and have exactly Inv(a,b,c) successful
exchanges, where Inv refers to the initial order of these THREE sites.
Ranks or values at other physical sites play no role. For example,
in the first word, C_ij first makes the middle value at least the
left value. If C_ik subsequently exchanges, the middle value is at
least the old left value; the long comparison therefore removes
exactly one inversion of this three-element order. The last short
comparison also removes exactly one such inversion. The final state
is sorted. The reversed triangular word is the mirror proof; the two
adjacent braid words are the usual three-element insertion argument.

Thus the equality is an equality of maps augmented by ACTUAL
successful-comparison cost, not only an equality of endpoint maps.

## CT2. A pointwise cheaper exact shortcut

Both

    C_ik C_ij C_jk,       C_ik C_jk C_ij

also sort the same three values. Their costs agree and are

    Inv(a,b,c) - 2 * 1[a>b>c].

Indeed after C_ik the endpoints are ordered. The two short comparisons
then sort the middle value; the two possible short orders have the
same endpoint and the same successful count. The long first exchange
removes three local inversions precisely for the decreasing triple,
and otherwise removes one if it exchanges. This proves the formula.

Consequently either CT1 triangular word may be replaced by either
CT2 word with identical output and pointwise no larger actual cost.
The saving is exactly two on the decreasing triple, and zero on all
other input orders.

## CT3. Contextual validity and the gap-word obligation

These substitutions are valid after ANY actual prefix and before ANY
fixed suffix: they have the same numerical output on their three
sites and fix all other sites, so the entire suffix has literally
the same numerical history. This avoids any inference based only on
one isolated favorable source or on independent rank optimizers.

If the long comparison C_ik is already genuinely held at the local
entry, C_ij and C_jk commute on that entry: only one can exchange,
and it cannot make the other inverted. This follows directly from
a<=c. It is another exact cost-and-map rule under a TRUE held order.

These are comparator-level rules. A full Shellsort pass is an entire
runner sort, so arbitrary individual comparator insertion or deletion
need not be realizable by a legal gap word. In particular, a fixed-role
Gray crossbar contains no three-site triangle by itself: one of its
three sides would join two sources or two sinks. Those extra sides
cannot be added for free. No normalization of the whole Gray word,
no amortized thin-service inequality, and no ALL-N improvement follows
from CT1--CT3 alone. The constructive use would be a whole-block
normalization with those additional sides already truly held, or an
exact analysis rewrite which preserves the original word's real cost.

The six local orders give (Inv, CT1cost, CT2cost)

    012: (0,0,0)    021: (1,1,1)    102: (1,1,1)
    120: (2,2,2)    201: (2,2,2)    210: (3,3,1).

This finite table illustrates the direct proof; it is not an
extrapolated service theorem.
