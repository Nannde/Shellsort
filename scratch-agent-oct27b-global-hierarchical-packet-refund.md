# Hierarchical original-rank packets with the exact support-restriction refund

2026-10-28. Positive whole-history extension of OD. The original rank
partition may refine as the physical scale decreases, without resetting
packet supports for free. The negative entropy at every actual analytical
restriction is retained explicitly. This does not yet bound that refund
or the overlap debt at the desired global order.

## HR1. One true history and nested original-key partitions

Fix the original ordinary input, its complete insertion word, and a
deterministic hierarchy of partitions of the ORIGINAL named ranks.
Every partition refines the preceding one; keys never change their
original rank identity. Refinement times and partitions depend only on
the schedule/parameters, not the numerical execution. Contiguous rank
packets, with a common analytical offset, are a permitted special case.

For each current packet I keep one OD support ledger on ALL actual
carrying keys, including keys outside I. Its labels are only I's original
origins. Initially each named I-key carries its own singleton, and every
other key carries the empty set. Every real full pass updates every
current ledger by the union of its actual graph-component entry supports.
No selected or unselected pass is omitted from that propagation.

At a refinement I=disjoint_union_a I_a, replace the parent ledger by
the child ledgers

    S^(I_a)_key = S^I_key intersect I_a               (HR1)

for EVERY carrying key, not only the named keys in I_a. The whole-array
numerical state is unchanged: this is a restriction of analytical labels,
not a free physical sort. Each named key retains its own origin, so its
own child support is always nonempty.

## HR2. Exact negative entropy of a refinement

Use the combined potential

    Psi=sum_currentpackets I sum_(named key k in I) log_2|S^I_k|.

At the displayed split its exact decrease is

    R_I=sum_a sum_(k in I_a)
         log_2( |S^I_k|/|S^I_k intersect I_a| ) >=0.   (HR2)

Let R_total be the sum over every actual refinement time. Between
refinements every component over-union only increases Psi. Therefore
the exact signed telescope is

    sum_actualpasses DeltaPsi = Psi_final+R_total,    (HR3)

with initial Psi=0. This is the full price of changing the packet frame.
Neither R_total nor its per-stage value is silently discarded.

## HR3. Whole-word weighted fine-edge price

At a selected real pass t use a genuine proper colouring of its actual
entry inversion graph and a true degree cap U_t>0. For every CURRENT
packet apply OD3 to its actual components. Let E_fine(t) be the number
of its actual inversion edges whose two original named ranks are in the
same current packet. Let D_t be the sum of the OD component overlap
debts n_C log_2(Z_C/A_C) over all current packet ledgers.

OD's local theorem and HR3 give

    sum_(selected t) E_fine(t)/U_t
      <=(1/2)[Psi_final+R_total+sum_(selected t)D_t].  (HR4)

All unselected actual pass increments of Psi are nonnegative and may be
dropped from the left charge; their real numerical fees remain in the
sorter's other bill. Zero-degree selected passes have no fine edges and
are omitted. No independent per-packet input or best offset is used.

If final packets have size at most d_final, then
Psi_final<=n log_2 d_final. If they refine to singletons it is zero,
but the full earlier entropy is then carried by R_total, not erased.
With a uniform U, multiply HR4 by U to pay actual fine moves. With
varying U_t keep the weighted formula; replacing it by U_max once is
valid, whereas buying a fresh k log k cap at each physical row is not.

Cross-packet actual moves remain an additional coarse bill. For rank
interval packets of width d_t under one common random offset, the same
offset simultaneously determines support restriction, overlap debt and
cross-packet count. Average the SUM of their actual bills; one cannot
minimize the debt offset independently of the coarse term.

## HR4. Exact imported-origin incidence meaning and safe capacity bounds

For a named key k in child I_a, put

    b=|S^I_k intersect I_a|>=1,
    c=|S^I_k minus I_a|.

Its exact restriction fee is log_2(1+c/b), and

    log_2(1+c/b)<=c/(b ln2)<=c/ln2.                   (HR5)

Every removed incidence is a particular ordered pair (named key k,
original origin label o). Along k's descending packet path, the split
separating k from o happens only once. After it, origin o is globally
absent from k's child ledger and can never be reimported into that
ledger by later actual component unions. Hence each ordered pair can
be counted in c at at most one refinement, giving the safe but generally
too large bound

    R_total<=(1/ln2)n(n-1).                           (HR6)

There is also a hierarchy-only sharper cap:

    R_total <=sum_namedkeys k sum_(splits on k's path)
                 log_2[1+|I_parent minus I_child(k)|]. (HR7)

It follows from c<=|I_parent minus I_child| and b>=1. Balanced binary
refinement of an n-packet makes this O(n log^2 n), rather than claiming
O(n log n). Indeed a support may consist of its own origin plus almost
all origins in the sibling packet, so a SINGLE binary refinement can
cost nearly log_2 n for that key. The branch factor alone does not pay
the refund.

The useful positive interpretation is exact: a large restriction bill
requires many actual foreign origins in the named key's support. The
history that imported those labels must be used to pay it. A numerical
rank-span/coarse transport budget or a fixed-centre GS reserve might
bound those imports for a specific word, but HR5--7 do not assert that
such a bound is already small. Whole-component over-unions can amplify
one earlier import, so an individual cross-packet edge cannot be charged
the entire support-incidence count without a separate load theorem.

## HR5. Relation to the continuing global construction

OD avoided resetting the fine entropy at each new row but retained
overlap debt. HR additionally allows the physical-scale-dependent rank
packets needed by the coarse Q-drop payer, while stating their exact
negative entropy. The resulting whole-history target has three real
terms: final fine entropy, restriction refund, and colour-overlap debt,
plus the actual coarse moves and scans.

The registered §532 signed local-rank frame accounting is a related
existing principle; it is not claimed new here. HR is the explicit
original-label support restriction version needed by OD/MP, with the
same original input and all literal full passes retained. It remains
an interface toward a smaller paid global word, not a final rate claim.

## HR6. Fresh independent hierarchical-history verification

The standalone `scratch-agent-oct27b-global-hierarchical-packet-refund.py`
constructs actual complete insertion graphs and genuinely held Bg
colourings from scratch. It refines original-rank packets at prescribed
word indices, restricts EVERY carrying support, and verifies the exact
signed potential telescope and the weighted HR4 charge through selected
and unselected passes. Each local OD inequality is again checked by
integer products, and every removed directed original incidence is
recorded so that its non-reuse is checked explicitly.

Fresh audit: 952 ordinary histories, 10,952 actual complete passes,
9,322 moves, 52,951 key comparisons and 46,182 scans; 3,968 refinement
steps, 5,924 exact component checks, 20,659 deleted original-origin
incidences, and 925 histories with a genuinely positive restriction
refund. All exact local and hierarchical history checks passed with
exit0. These tests validate the implementation, not an unproved small
refund bound. No frozen constructor/verifier or old audit main was run.

## HR7. Retaining the actual entropy surplus gives a signed exact ledger

The safe upper HR4 discarded genuine local surplus. On a selected
component define instead its exact nonnegative amount

    S_C=DeltaPsi_C+D_C-2E_C/U_t >=0.                 (HR8)

Keep every selected component, including E_C=0; it can still create
positive analytical support potential that must not be charged again.
Let G_unselected be the sum of the nonnegative Psi increments over all
unselected real passes. Substituting HR8 in the exact telescope HR3
gives the signed WHOLE-HISTORY IDENTITY

    sum_(selected t) E_fine(t)/U_t
      =(1/2)[Psi_final+R_total+D_selected
                         -S_selected-G_unselected]. (HR9)

All refinements, imports and background passes refer to the same actual
history; none is independently maximized. HR9 is not a new small bound,
but it identifies the stronger useful joint quantity. Bounding R_total
or overlap debt separately can miss cancellation against the exact
already-created surplus.

For example, a connected whole-fold component can over-union all k
origins into every key after only O(k) actual edges, creating k log k
potential. The difference between that growth and its actual edge
charge is already present in S_C. If a later packet refinement deletes
most copied labels, its large negative entropy may refund that earlier
surplus rather than require a fresh initial budget. It is invalid to
drop the positive surplus and then regard all of that refund as newly
unpaid work.

Conversely dense coefficient-reactivation examples can have small
surplus and repeatedly positive overlap debt, so HR9 does not assert
an automatic cancellation for arbitrary words. A productive all-input
estimate must control the SIGNED net
R_total+D_selected-S_selected-G_unselected for a concrete word while
keeping the coarse actual swaps and all scans. This is the exact
once-history target for combining OD/HR with a real released stock.
