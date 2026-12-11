# Local neighborhood supports pay the same sharp packet fee

2026-10-28. A stronger analytical witness for FP/MP. Full connected-
component union is unnecessary: one synchronous union over each key's
ACTUAL I/I inversion neighbors suffices. This reduces the gratuitous
spread of packet origins through large components. It does not change
the physical algorithm, remove outside events, or by itself pay the
remaining coarse-event/overlap bill.

## LS1. Synchronous local update

Fix the same set I of k original named keys throughout a real complete
gap pass. At its ENTRY let G_I be the graph on those keys whose edges
are their entry same-runner inversions. Standard insertion swaps every
such named pair exactly once and no other named pair, so |E(G_I)| is
the true I/I move count, including long runner inversions.

Each I-key v carries a nonempty subset S_v of the original I labels,
including its own label. Outside keys always carry the empty set. Their
actual exchanges and all their physical transport remain in the real
history. On this whole pass, define the analytical update SYNCHRONOUSLY
from the same OLD supports by

    S'_v = union_(w=v or vw in E(G_I)) S_w.         (LS1)

No iterative closure is taken. In particular a long path does not give
all its origins to every vertex in one pass. After the complete physical
pass, the named key carries its newly assigned S'_v at its true output
site. The witness need not contain every actual ancestry label; only
the following explicitly proved invariants are needed.

## LS2. Sharp fee with edgewise disjoint supports

Suppose the current graph has maximum degree U and OLD supports of the
two endpoints of every I/I edge are disjoint. Put

    l_v=log_2(|S'_v|/|S_v|)>=0,
    Phi=sum_(v in I)log_2|S_v|.

For an edge uv write a=|S_u|, b=|S_v|. Both updated endpoints contain
S_u union S_v, so

    l_u+l_v>=log_2((a+b)^2/(ab))>=2.

Sum this over the ACTUAL I/I graph:

    2W_II <= sum_v degree(v) l_v
            <=U(Phi_after-Phi_before).           (LS2)

This uses only edgewise old disjointness, not disjointness of entire
color unions, component mixing, or true ancestry over-approximation.
All supports remain subsets of I and retain their own labels.

## LS3. Exact application to every strict multicolor row of MP

Initialize singleton I supports at the row's actual entry. MP's earlier
gap divisibility implies every carried origin has the same residue
modulo B_i d_i as the key's current entry site. For a current edge,
Bg-held order and the unit g_i/d_i modulo B_i force different entry
colors; therefore its two old supports are disjoint.

After LS1, every origin in a key's new support came either from that
key or an I/I neighbor, whose entry physical position differs by a
multiple of g_i. Hence all new origins agree with its entry position
modulo d_i. The key's ACTUAL complete-pass motion is also a multiple
of g_i, so the invariant holds at its true output. Every earlier gap
is divisible by the next B_i d_i, exactly as required by MP. Outside
motion merely transports each named I-key's support; no outside carrier
or full-component union is needed.

Thus LS2 can be summed over the whole actual row, with its individual
degree caps U_i:

    sum_i W_II(i)/U_i <= (k/2)log_2 k.             (LS3)

This is the same sharp bound as MP1, now with smaller support sets and
only actual I/I neighbors. The actual rank-offset fine/coarse bound and
all comparison/scan accounting of MP remain valid. The row's ordinary
outputs are unchanged; this is only a more economical proof witness.

## LS4. General histories have an edge-local overlap debt

Without the disjointness premise, define for each entry edge uv

    eta_uv=log_2((|S_u|+|S_v|)/|S_u union S_v|),
    0<=eta_uv<=1.

The same endpoint argument gives l_u+l_v>=2-2eta_uv. Therefore every
actual bounded-degree pass satisfies

    W_II/U <= (Phi_after-Phi_before)/2
              +(1/U)sum_(entry I/I edges)eta_uv.  (LS4)

The global lane's OD/HR signed refinement ledger can use this smaller
local witness and this edge-local debt. If two old supports are equal,
eta=1 can pay the whole edge; it is not a free gain. A genuine global
upper still needs a shared bound on this debt, refinements, and coarse
events. They are not discarded here.

## LS5. What changes in the root's path-refund example

In RA's true4-sorted degree-two path input on n=2k keys, singleton old
supports under LS1 have size degree+1, at most3. Splitting into the two
balanced original-rank children affects only the endpoints of the ONE
cross-child entry inversion edge: their supports shrink from3 to2.
The refund is therefore exactly

    R_local=2log_2(3/2),

instead of the full-component witness's R_component=n. This does not
invalidate RA: its statement concerns that component witness. It shows
that RA's instantaneous amplification can be removed by a legitimate
local witness while retaining LS3's sharp fee. It does not prove that
arbitrary long-history refinement refunds are now cross-edge payable;
later local unions can still propagate origins over many actual passes.

Fresh verification uses ordinary insertion and entry inversion graphs,
checks the original-key residue invariant and LS2 with exact integer
products, and evaluates the path-refund family explicitly. No old audit
is rerun and no claim of a final asymptotic rate is made.

## LS6. A local split bound when the OLD supports are child-pure

There is a precise limited commutator bound. Split I into fixed original
rank children. Assume BEFORE this pass that every old support is already
contained in its carrying key's child. Compare one synchronous LS1 update
using all I/I neighbors with separate child updates using only same-child
neighbors, both from this SAME old state.

Only keys incident to a CURRENT cross-child I/I edge can have different
new supports. At such a key write A for its own and same-child neighbor
union, and C for its cross-child neighbor union. Child purity makes A,C
disjoint. Its exact potential difference is log_2(1+|C|/|A|), at most
log_2 k. Therefore the one-pass refinement difference obeys

    0<=R_new<=2 E_cross log_2 k.                  (LS5)

This is a statement for a child-pure OLD state and synchronous updates.
It is not a long-history refund theorem for a previously mixed parent
state: internal edges can propagate old foreign labels without any new
cross-child edge. Nor does it pay the separate within-child overlap
debts of LS4. Those qualifications are needed before using LS5 in the
global lane's parallel parent/child signed ledger.
