# Deterministic terminal stock and a source certificate with admission cancellation

2026-10-11. New standalone proof and verifier. Earlier registered files are
unchanged. This concerns the explicit recursive input, not the optimizer
over all protected inputs.

The whole-pass ledger gives, for its nongreen swap count X_h,

\[
 X_h\le\mathcal D_h=I_h+B_h^{\rm cross}-V_h,        \tag{1}
\]

where I_h is aggregate **actual** signed old-pool Green injection,
B_h^cross is geometric cross admission, and V_h is actual root terminal
ordinary inversion inventory just before h. Internal child admissions
have canceled all nonroot terminal inventories. See
`scratch-agent-pratt-old-pool-net-flux-61.md`.

This note supplies a deterministic lower on V_h, an upper on I_h, and a
cancellation formula eliminating raw cross admission entirely:

\[
 \boxed{X_h\le\mathcal D_h\le
        P_h:=2L_h+(K_h^0-K_h^{\rm act}).}          \tag{2}
\]

L_h, K_h^0, and K_h^act use the fixed Green geometry and conservative
rank-component feasibility, without actual extra outcomes. No asymptotic
upper for P_h is proved; (2) isolates two remaining deterministic tail targets.

## Fixed Green wires and eligible extra gates

Label initial wires by the recursive ranks 0,...,h-1. Initially the moving
rank state is y_i=i. Maintain a fixed permutation P from physical positions
to these labels. Update P at every geometric Green transposition, never at
an extra comparator. Set y_{P(p)}=x_p for actual physical rank state x.
A Green transposition on both x and P leaves y unchanged. This is the exact
conjugacy from `scratch-agent-pratt-fixed-green-source-upper-61.md`.

At each pass put the Green matching first. Every actual extra has endpoints
disjoint from that matching. Discard all nongreen gates touching a Green
endpoint. Also discard gates whose endpoints do not lie in the same live
old pool after Green: the whole-pass assignment theorem puts every extra in
exactly one such pool. Pool supports are deterministic geometric masks even
though old ranks on them have been routed by earlier extras.

The remaining gates, with physical left and right wire labels (i,j), form
a fixed list containing every actual extra. List them in physical order at
each descending gap. Actual Pratt passes have disjoint input inversions, so
these comparators after the forced Greens reproduce the actual pass. Failed
comparators are no-ops. No short-gap cutoff is used; the known both-retired
endpoint extras with q>3h are allowed.

Let f(i) be the final physical slot of wire i under the complete Green
skeleton. Its Green-only terminal ordinary inventory is

\[
 K_h^0=\#\{i<j:f(i)>f(j)\}.                       \tag{3}
\]

This shadow quantity is used through a separate exact identity below,
never silently substituted for actual I_h or V_h.

## Chronological rank components and terminal lower

Initially partition wire labels into singletons. Each component A retains
its exact original rank-label set, with minimum min A and maximum max A.
Inductively the actual moving ranks on A's wires have multiset exactly A.

For a listed gate with left wire i in A and right wire j in B:

* If A=B, leave the partition unchanged.
* If max A <= min B, leave it unchanged: this comparator cannot succeed
  on any state consistent with these component rank sets.
* Otherwise merge A and B without testing actual values.

This maintains the rank-set invariant. In the impossible case no rank
crosses components. In the possible case a successful comparator exchanges
values inside the union; a no-op is also consistent with the union. The
argument uses physical gate orientation for every gate, whether i<j or i>j.
Greens leave y unchanged. The partition therefore uses no actual outcomes.

For each final component A, assign its original rank labels increasingly
to its final physical slots {f(i):i in A}, also increasingly. Denote the
resulting permutation z, and set K_h^act=Inv(z). Then

\[
 \boxed{K_h^{\rm act}\le V_h,\qquad
        K_h^{\rm act}\le K_h^0.}                 \tag{4}
\]

Both actual and Green-only terminal states have A's original ranks on A's
final slots. Sorting an inverted pair inside one component decreases full
ordinary inversions by 1+2r, even if other components have intervening slots.
Sorting all components reaches the unique z and decreases total inventory.
Thus z is its exact minimum under arbitrary component permutations. Neither
components nor their physical slots need be contiguous.

## Rank-range envelope for actual signed injection

At the input of a node's birth-q pass, an old token at v moves to v-q. For
each stationary old position p with v-q<p<v, put i=P(v), j=P(p), using the
wire map **before** that phase's Greens. Let A,B be their chronological
components at that instant. Define

\[
 s^*(i,j)=\begin{cases}
 -1,&\max A\le\min B,\\
 +1,&\text{otherwise}.
 \end{cases}                                      \tag{5}
\]

The actual crossing sign is +1 if the moved old rank is larger, and -1
otherwise. It is at most s*: the negative case forces the moved rank to be
smaller; the other case allows the trivial upper +1. Sum s* over the exact
whole-pass moved-stationary crossing sets, calling the result U_h. Then
I_h<=U_h. This uses actual rank ranges; old token identities need not equal
their wire labels.

The shadow sign is s^0(i,j)=sgn(i-j), since its moving state stays y_i=i.
Each original label belongs to its component, so s^0<=s*. They differ only
when i<j but max A>min B. Let L_h count those shadow-loss crossings, with
components evaluated at their phase boundaries. Each inflates the envelope
by precisely two. With I_h^0 the exact Green-only signed injection,

\[
 \boxed{U_h-I_h^0=2L_h.}                           \tag{6}
\]

L_h is a rank-and-support crossing count: its exact physical interval has
length q, and its rank condition is chronological component-range overlap.
It introduces no independent fresh inversion stock.

## Exact raw-admission cancellation

Run only the fixed Green skeleton. It has the same node old-pool masks and
whole-child birth translations. Its old-old dissipation is zero. The exact
whole-pass admission and child-terminal cancellation proof therefore applies
separately to this shadow trajectory, giving

\[
 \boxed{I_h^0+B_h^{\rm cross}=K_h^0.}             \tag{7}
\]

This does not assert I_h^0=I_h; they can differ on the actual input. Applying
(4), (6), and (7) to the **actual** ledger (1) gives

\[
 \mathcal D_h
 \le U_h+B_h^{\rm cross}-K_h^{\rm act}
 =2L_h+K_h^0-K_h^{\rm act}=P_h.                   \tag{8}
\]

This proves (2). Its exact slack is

\[
 P_h-\mathcal D_h=(U_h-I_h)+(V_h-K_h^{\rm act})\ge0. \tag{9}
\]

The surviving static source is ambiguous shadow-loss crossings plus the
shadow terminal inventory that arbitrary mixing within chronological rank
components could destroy. The latter includes intervening-component effects:
it is the full inversion difference K_h^0-K_h^act, not merely component-
internal inversions. Raw cross admission has canceled completely.

For this explicit input W_h(pi_h)=C_h+X_h, so W_h(pi_h)<=C_h+P_h. An analytic
P_h=O(hS) bound would establish its matching upper, but none is proved here.
Even that result would not bound the optimizer over other assignments.

## Independent hierarchy lower

At each recursive node order its rank blocks as anchor, then children in
descending birth order. Make a comb tree on these blocks and recurse inside
each child. A child g defines one binary reserve: left ranks are the older
prefix, right ranks are that child. Each rank pair belongs to exactly one
tree node; altogether there are h-1 binary nodes.

Immediately after birth g these left/right physical supports are fixed by
the old-pool mask and whole-child translation. Convert them to Green wires,
and consider the graph of all remaining eligible nongreen wire gates q<g.
Ranks stay in their graph components. At final physical slots, each component
has fixed counts of left and right ranks. Its minimum binary reserve places
left ranks in the earliest slots, right ranks in the latest, all others
between. Moving a left rank left or a right rank right cannot increase that
reserve, proving this exact minimum even for interleaved components.

Sum these minima over the fixed tree, using a different birth boundary for
each tree node. They lower-bound actual terminal reserves and count each
inversion pair at its unique tree LCA, so the sum lower-bounds V_h. The
verifier also checks the weaker remaining physical-edge graph bound. These
hierarchy bounds can be maximized with K_h^act; the certificate above uses
K_h^act because it is stronger on the displayed examples.

## Semantic audit and scope

`verify_agent_pratt_terminal_component_stock_61.py` constructs Green gates
from node geometry and birth coins, and eligible extra gates from geometric
old-pool supports. Deterministic quantities do not consult actual extra
outcomes. Actual snapshots audit component rank-set invariance, crossing
sign bounds, source bounds, and terminal minima. The verifier also checks
comb-tree pair coverage and reserve bounds, and exhaustively checks ternary
component minima on interleaved partitions.

At h=64, L_h=0, K_h^0=391, K_h^act=381, so P_h=10 equals actual dissipation
10. At h=81, P_h=53 while actual dissipation is 50. At h=243,

\[
 L_h=25,\quad K_h^0=5831,\quad K_h^{\rm act}=4897,
 \quad P_h=50+934=984\ge\mathcal D_h=573.
\]

Here actual I_h=-715, shadow I_h^0=-703, and U_h=-653. Injection slack 62
and terminal-stock slack 349 sum to the 411 source slack in (9). This also
refutes P_h<=C_h since C_h=741. Finite witnesses reject specific inequalities;
they establish no asymptotic rate.

Verification passed all 22 smooth bands with 1<h<146, together with
h=243,512,729,1024: 26 complete recursive inputs, 3,474 fixed binary-tree
nodes, 209 suffix graphs, and 4,644 conserved component counts. It checked
64,246 source crossing signs and all chronological actual rank-set
invariants; the conservative process made 751 merges and blocked 2,600
rank-separated gates. Independent ternary minimum audits checked 1,620
states' minima through 17,748 component permutations. At h=1024 the
verification includes actual gaps above 3h; no constant-tail hypothesis
is hidden in the certificate.
