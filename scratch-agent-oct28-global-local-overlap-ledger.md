# Edge-local overlap pays the one-hop witness on the whole actual history

2026-10-28. This is the OD/HR counterpart of the algebra lane's stronger
local synchronous witness (LS). It replaces whole-component support
unions by one closed-neighbourhood update at each actual complete pass,
so a long degree-two graph no longer copies every origin to every key
in one step. It preserves the actual full insertion fees and exposes
an edge-local overlap debt. The debt is not proved small globally.

## LO1. The real original-packet graph and one synchronous update

Fix a set I of original named keys, and let its actual entry inversion
graph at a complete g-pass have maximum degree at most U>0. Give I-keys
their chronological origin sets S_v, containing their own origins;
outside keys carry no analytical support. All real outside interactions
remain physically executed. At this one pass update SYNCHRONOUSLY from
the OLD sets:

    S'_v = S_v union (union_(w:vw actual I/I edge) S_w).           (LO1)

Each I/I entry edge is one actual insertion success. No recursive union
within the same pass is allowed: newly copied origins are not copied
again until a later real complete pass. The proof does not replace the
pass by these neighbourhood operations or charge a scan per operation.

Let l_v=log_2(|S'_v|/|S_v|)>=0 and DeltaPsi=sum_v l_v. For a real
edge e=uv set a=|S_u|,b=|S_v|,c=|S_u union S_v|, and define

    eta_e=log_2((a+b)/c),        0<=eta_e<=1.           (LO2)

Own origins make a,b positive. The new endpoint sets both contain that
old pair union, so

    l_u+l_v >= log_2(c^2/(ab))
              >= 2-2eta_e,                           (LO3)

the last inequality being (a+b)^2>=4ab. Sum the true actual edges:

    2E-2sum_e eta_e <=sum_v deg(v) l_v
                       <=U DeltaPsi.                (LO4)

Thus

    E/U <=DeltaPsi/2+(1/U)sum_e eta_e.                (LO5)

With disjoint old sets on every actual edge the debt vanishes. This is
the sharp LS/FP constant U/2, obtained without a whole-component union.
The strict-valuation colour-residue invariant is preserved as in IW2,
since each copied origin crosses one actual gap g only and the named
carrying key's true full-pass motion is also a multiple of g.

## LO2. Exact local surplus, not just an inequality

Define

    D_t=(2/U_t)sum_(actual I/I edges e) eta_e,
    S_t=DeltaPsi_t+D_t-2E_t/U_t>=0.                   (LO6)

On arbitrary chronological passes, keep each original-packet support
through actual named-key motion and use LO1 only on its true I/I entry
edges. No disjointness or colour assumption is needed for LO2--6.
The genuine degree cap and the one-hop graph are enough.

The edge debt is bounded by 2E_t/U_t, but this trivial upper gives no
saving. It is meaningful when actual interacting key supports remain
mostly disjoint; complete overlap eta=1 can retain the full unpaid
charge. No assertion of automatic independence is made.

## LO3. Whole-word and hierarchical packet identities

For a fixed packet of k original keys, selected passes t with degree
caps U_t, and no support reset,

    sum_t E_t/U_t
      <=(k/2)log_2 k+sum_t(1/U_t)sum_e eta_e.          (LO7)

All unselected actual updates may be kept, with their nonnegative
potential increments G explicitly subtracted in the exact version.

For nested original-rank partitions use the same synchronous induced
support ledgers and restrict S_k to S_k intersect own_child at every
analytical split. All HR negative refunds are unchanged in definition:

    R=sum_splits sum_namedkeys log_2(|S_before|/|S_after|).

Because only current packet keys carry supports, the outside copies of
the earlier component witness have disappeared. The exact signed
whole-history identity is still

    sum_selected E_fine/U
       =(1/2)[Psi_final+R+D_selected-S_selected-G].   (LO8)

This is one real original input and one actual fixed word. All packets,
debt, refunds and surplus at a chosen analytical offset must use that
SAME offset; average their SUM when using a rank-span coarse payer.

In parallel parent/child ledgers, one-hop child neighbourhoods are
subsets of parent neighbourhoods, so
S_child,k subset S_parent,k intersect child remains true. The exact
commutator for cross-child actual edges is consequently

    2E_cross/U=Delta(Psi_parent-sum Psi_child)
                   +(D_parent-sum D_child)
                   -(S_parent-sum S_child).          (LO9)

As before, retaining the signed surplus is essential. The new advantage
is genuinely smaller supports: a single degree-two path pass from
singletons creates sets of size at most three, instead of size k.

## LO4. Refinement can only charge one-hop boundary vertices at its next split

Suppose a parent packet is split immediately AFTER one LO1 update.
For a named key v whose old support was entirely in its own child,
its restricted old support is unchanged. If ALL actual neighbours w of
v also have old supports entirely in v's child, its new support remains
inside that child and its split refund is ZERO. Thus a positive new
refund requires an actual edge incident to a vertex carrying foreign
child labels, or a cross-child edge when old labels are child-pure.

For child-pure singleton entry supports, at an endpoint v let
a=1+#same-child neighbours and c=#cross-child neighbours. Its exact split
refund is log_2((a+c)/a)<=log_2(1+c)<=c, using integer c>=0. It is zero
unless it has a cross-child neighbour. Hence the entire immediate split
refund obeys the sharper local bound, independent of U,

    R_split<=2E_cross.                              (LO10)

More generally suppose every old support is child-pure and, on every
incident cross-child edge vw, |S_w|<=K|S_v| in BOTH endpoint directions.
At v the retained own-child union has size at least |S_v|, while the
foreign union is at most cK|S_v|. Therefore its refund is at most
log_2(1+cK)<=c log_2(1+K), and

    R_split<=2E_cross log_2(1+K).                    (LO11)

This uses only child purity and the stated real support-size ratios,
not a degree bound. The sharpening was supplied and independently
reviewed by root after reading the original LO10.

This is the concrete repair of the raw whole-component amplification
exhibited by the root's degree-two RA example: with just one cross edge,
the one-hop immediate refund is O(1), not k. It is NOT a multi-step
bound for previously mixed supports. Over a long actual history old
foreign labels can spread again, and their load must still be paid.

## LO5. The remaining actual global fee question

LO avoids artificial whole-component amplification, retains exact
hierarchical negative entropy and replaces component-mass overlap by
edge-local overlap. It supplies a stronger proof witness for a given
fixed numerical word. It does not establish the desired small sum of
coarse actual swaps, edge debts or multi-step imported-label refunds.
Those quantities must still be controlled for the rotating physical
cooling construction or another genuinely different word.

The strict local-disjoint theorem and its priority belong to the algebra
lane's LS note; the new contribution here is its whole-history signed
OD/HR ledger, parent-child commutator and immediate refinement bound.

## LO6. Fresh actual neighbourhood-history verification

The new standalone `scratch-agent-oct28-global-local-overlap-ledger.py`
uses the actual full entry inversion graph, performs only one synchronous
OLD-set closed-neighbourhood update on each current original packet,
then executes the real complete insertion pass. It checks the edge-local
inequality in exact integers, the full signed hierarchical identity,
parallel parent/child commutators, and LO10's immediate split bound.

Fresh counts: 932 ordinary histories, 10,612 actual complete passes,
7,053 moves, 44,064 key comparisons and 39,245 scans; 3,848 analytical
packet refinements, 19,451 exact local edge-product checks including
783 positive-overlap edges, 932 immediate-split checks, and 10,612
parallel commutator checks. All local-neighbourhood signed-history
checks passed with exit0. These verify the proved identities, not an
unproved small total debt. No frozen source/verifier was imported.

The independently proved strict-disjoint source theorem is
`scratch-agent-oct28-algebra-global-local-neighborhood-support.md` (LS).
