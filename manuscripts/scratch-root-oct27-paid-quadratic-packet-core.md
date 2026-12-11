# Paid quadratic packet cores and an unrestricted whole-word reduction

2026-10-27. Solo continuation of CP/MP and the user-restored mixed-history
regeneration problem. Unregistered; not Lean verified. Semantic redundant
comparators and wire permutations are classical sorting-network tools.
The use here retains the exact successful-move and actual-comparison fees
of forced operations in a conditional packet of a real Shellsort history.
It is a reduction of the final problem, not a solution of its asymptotic
extremum.

## PC1. A certified partial order that never resets

Fix one d-key program K from MP's actual coarse-input routing. It is a
finite sequence of directed comparators (u,v,chi), with the minimum sent
to u, the maximum to v, and chi in{0,1} the original nonroot comparison
weight. All d! initial assignments of distinct packet ranks are allowed.

Maintain a strict transitive partial order P on CURRENT program wires:

    a P b means value(a)<value(b) for every allowed initial assignment.

Initially P is empty. It is a sound certificate, not assumed to describe
every correlation of the reachable image. The following actions use only
relations already certified on the whole same-source history.

* If u P v, the gate never swaps. Omit it from the packet program.
* If v P u, the gate ALWAYS swaps. Add(1,chi) to a paid constant ledger
  (F_W,F_C), transpose the wire names in P and in a routing permutation.
  This is not a free deletion: its exact actual fee is retained.
* If u,v are incomparable in P, retain the comparator and update P by
  the min/max relations below. No inference that the actual image has
  both orientations is needed; being conservative is safe.

For the last case, keep all old relations not incident to u or v. For
each other wire x set

    x<new_u  if x<old_u AND x<old_v,
    x<new_v  if x<old_u OR  x<old_v,
    new_u<x  if old_u<x OR  old_v<x,
    new_v<x  if old_u<x AND old_v<x,

and add new_u<new_v. Transitive closure is permitted. Each assertion
follows from the actual minimum and maximum of distinct values.

## PC2. Every retained gate spends one new comparability

Let c(P) count comparable UNORDERED pairs of wires. Suppose u,v are
incomparable. For any third x, the old relations between x and{u,v}
cannot point in opposite directions: u<x<v would imply u<v, and
v<x<u would imply v<u. Thus these relations are all downward, all upward,
or absent. The union/intersection update preserves their number: one
old relation yields one, two yield two, and none yields none. All other
pairs keep their relations. The new relation u<v adds one.

Consequently every retained gate increases c(P) by at least one. A paid
forced transposition merely renames P, preserving c(P); an ordered gate
does nothing. Since initially c(P)=0 and always c(P)<=binom(d,2), the
ENTIRE program, however many gap passes and exterior interventions it
contains, has a compressed core K* with

    |K*| <= binom(d,2).                                  PC2

There is no fresh budget at a band boundary, a new phase, or a return of
a numerical pair. This bound concerns the one original packet throughout
Q, including its actual acquisition prefix and final cleanup.

The proof uses a sound partial order only. Thus a polynomial implementation
is available; enumerating all binary states or all fine permutations is
unnecessary for this reduction. The supplied conservative implementation
uses transitive closure and has polynomial cost in d per original gate.

## PC3. Exact fee and endpoint preservation

Keep a wire permutation pi with the invariant

    original_program_value_at_wire_i = core_value_at_wire_pi(i).

A forced swap of u,v transposes pi(u),pi(v) and adds its paid fee.
An unresolved gate is emitted as(pi(u),pi(v),chi). An ordered gate is
omitted. Induction through the original program proves for every allowed
initial fine permutation sigma

    w_K(sigma) = F_W + w_(K*)(sigma),
    c_K(sigma) = F_C + c_(K*)(sigma),                  PC3

with the final output restored through pi. In particular

    0<=w_(K*)<=|K*|,
    0<=c_(K*)<=sum_(gate in K*) chi <=|K*|.

Weights are copied from the ORIGINAL actual insertion positions. They
must not be recomputed from the compressed wire indices. The core is an
analysis program, not a claim that a shorter legal Shellsort word has
been executed. The original scan bill is unchanged.

For a two-key packet this recovers CP's first uncertain contact plus the
fully charged direction reversals. For larger packets, the same argument
handles mixed-rank events and their repeated external rerouting.

## PC4. All-N, all-word small remainder on one original input

Fix ANY legal input-independent complete Shellsort word Q at size N.
Partition the original numeric ranks into consecutive packets of maximum
size d. Let z be the induced original coarse word, W_0(z),C_0(z) its
literal complete-insertion costs, and S(Q) the unchanged scan bill.
Apply the compiler to every MP program from this ONE coarse history.

Set

    G_W(Q,z)=W_0(z)+sum_packets F_W,
    G_C(Q,z)=C_0(z)+sum_packets F_C,
    G_T(Q,z)=G_W(Q,z)+G_C(Q,z)+S(Q),
    E(N,d)=sum_packets binom(packet_size,2)<=N(d-1)/2.

For every ordinary input x projecting to z, simultaneously,

    G_W(Q,z) <= W_Q(x) <= G_W(Q,z)+E(N,d),
    G_C(Q,z) <= C_Q(x) <= G_C(Q,z)+E(N,d),
    G_T(Q,z) <= TOTAL_Q(x) <= G_T(Q,z)+2E(N,d).       PC4

These are actual same-input inequalities. A stronger computable remainder
uses the emitted core length for moves and its chi sum for comparisons.
The bound does not depend on pass count, gap order, repetitions, divisibility,
or a fresh choice of entry state. Uneven final packets cause no change.

All non-forced work INSIDE these packets is therefore paid once by O(Nd).
The coarse cross-packet cost and paid forced work remain in G; neither
is declared small. In particular PC4 does not already bound all small-span
events, since some small spans cross packet boundaries.

## PC5. Same legal words, asymptotically equivalent final optimization

Every coarse arrangement has a nonempty fiber of original permutations.
Taking maxima in PC4 gives

    max_z G_W <= max_x W_Q <= max_z G_W+E,
    max_z G_C <= max_x C_Q <= max_z G_C+E,
    max_z G_T <= max_x TOTAL_Q <= max_z G_T+2E.        PC5

The same Q is used on all three lines. These statements survive minimizing
over ANY nonempty class of legal words, including a specified scan-budget
class, because E depends only on N and the fixed rank partition.

Choose, for example,

    d(N)=max(2,floor(sqrt(log2(N+1)))).

Then E=O(N sqrt(log N))=o(Nlog N). In conjunction with the already
registered section187 unrestricted worst-move baseline Omega(Nlog N),
the optimal worst W/C/TOTAL and the corresponding optima of G have the
same leading asymptotic value up to1+o(1). For C and TOTAL, C>=W suffices
to transfer that baseline. No restriction to matching schedules or one
divisor hierarchy has been introduced; every original word is retained.

This is an equivalence to a reduced COMMON-FEE extremum, not an evaluation
of it. An upper bound for G must still be proved uniformly over z for an
explicit legal all-N schedule. A lower for all schedules must still
quantify over that same word class. The final matching problem remains
open, with its unresolved traffic now explicitly retained in G.

## PC6. Uniform original INPUT, without WORD randomness

For a fixed partition every coarse arrangement z has prod_j d_j! fine
preimages. Thus uniform original INPUT projects uniformly onto coarse
arrangements, with independent uniform fine orders conditional on z.
Taking expectation in PC4 gives the identical additive error bounds for
E_INPUT W/C/TOTAL versus E_z G_W/G_C/G_T.

In particular for any fixed d(N)=O(log N), the existence of a fixed legal
family with E_INPUT TOTAL=O(Nlog N) is equivalent to such a family having
E_z G_T=O(Nlog N). This has not established either condition. There is
no random-word choice, distribution reset at pass entry, or free scan
removal in this equivalence.

One cannot iterate PC as a free reduction from N positions to N/d ordinary
positions. The coarse array still has N sites and repeated colors. In a
packet with tied values, a certified reverse WEAK order does not imply a
paid swap on every input: equal endpoints do not exchange. The distinct
original ranks are essential to PC1's constant forced fees. A recursive
coarse theorem needs an additional exact treatment of multiplicities.

## Relation to existing tools and literature

CP/MP provide the exact original-history packet routing and root-weighted
comparison transfer. Section307 already provides adjacent-label coalescence
and whole-word Lipschitz bounds. PC2 is a separate combinatorial budget for
the actual unresolved packet gates, rather than merely a bound on how much
two fine assignments' final costs can differ.

Semantic redundant comparator removal is classical; see Codish, Cruz-Filipe,
Ehlers, Müller, and Schneider-Kamp, *Sorting Networks: to the End and Back Again*, section3.1:
https://imada.sdu.dk/u/lcf/pubs/paper52.pdf . That deletion removes gates
which never exchange. Here forced inverted gates are also compiled into
wire permutations, but their successful moves AND actual comparison
weights are explicitly retained. No priority claim is made for generic
network normalization or partial-order reasoning.

A preliminary exact-binary-image version gave the weaker bound2^d-d-1.
The polynomial partial-order argument supersedes it as the size bound;
both implementations are retained as independent checks. Ordinary splay
access lemmas were consulted as possible tree budgets, but no reduction
from Shellsort events to those rotations was proved or used.

## Reproducibility

`scratch_root_oct27_paid_packet_compression.py` implements both binary-image
and polynomial-poset compilers. It checks complete endpoints and both fees
on23648 permutations across24 arbitrary directed weighted programs.
For real Gray packet programs it separately verifies exact conditional
joint maxima and all first/second joint moments before and after paid
compression using the common-rank-path dynamic program.

At N129,bits5,width12,17565 proof-network packet gates compress to696
poset-core gates, plus forced fees(F_W,F_C)=(19,15). The quadratic budget
is10*binom(12,2)+binom(9,2)=696. The exact conditional max(W+C) remains4296.
These17565 gates are NOT the algorithm's actual comparison count; this
example demonstrates exact representation and retained fees, not a runtime
speedup of the original Shellsort. No registered audits were rerun.

The all-size proof is PC1--6; finite checks validate its implementation.
No Lean verification or final optimal-complexity claim is made.

## PC7. The forced bill has one signed external-transport ledger

Use the same certified order P, but also retain the actual current physical
position pos(w) of every coarse wire in the packet. Define

    B(P,pos)=#{(a,b) in P:pos(a)>pos(b)}.

This is the number of physically inverted CERTIFIED order pairs. It is
not the full numerical inversion count. Initially P is empty, so B=0.
All quantities depend on the one coarse original input and its actual
wire routing; the fine permutation is never optimized during the run.

At an external coarse exchange, P is fixed and packet wire positions move.
Record the exact SIGNED change Delta_ext B, including negative changes.
At an internal gate the physical source wire u is to the left of v.

* An ordered gate leaves B unchanged.
* A forced gate has v P u. After the paid exchange P is renamed by(u,v),
  and B decreases by at least1.
* An unresolved gate's min/max update never increases B.

For the last two statements, only a third wire x strictly between the
two sites needs attention; outside that interval the preserved relation
counts retain their physical orientation. For an unresolved gate, a lone
relation x<u moves to x<v, removing an inversion, and a lone v<x moves
to u<x, also removing one. The other lone relations stay ordered;
two relations on one side retain one inversion. The new u<v is ordered.
Opposite-direction old relations are excluded by incomparability.

For a forced gate, transitivity through v<u ensures no newly inverted
certified pair. Its own certified inversion disappears. A wire between
v and u in the value order deletes two more; a one-sided intermediate
relation can delete one. This proves the asserted nonnegative extra drop.

Let J=sum Delta_ext B over the entire original history, L the sum of B
drops at unresolved gates, R the sum of(drop B-1) at forced gates, and
B_end the actual terminal bank. Exact telescoping gives

    F_W = J - B_end - L - R,    B_end,L,R >=0.       PC7

For a completed sorting word B_end=0; for an incomplete prefix it MUST
be retained. Thus F_W<=J, and J is nonnegative in aggregate even though
individual external contributions can be negative. F_C remains the exact
root-weighted subset of forced successes, with0<=F_C<=F_W.

There is no initial quadratic inversion stock and no fresh per-phase
allowance in PC7. Nor is J already small: one external exchange can
cross several certified packet relations. Replacing J by its positive
part sum discards real cancellation. The unresolved constructive task
can now be stated in terms of the coarse bill plus this SAME-HISTORY
signed transport, while preserving the terminal and internal rebates.

An independent relation-SET implementation in
`scratch_root_oct27_known_order_transport.py` runs literal original
histories, in contrast to the matrix compiler. It checks every signed
external update, certificate truth at pass endpoints, nonnegative internal
drops, actual W/C reconstruction, and PC7.35 full or incomplete histories
passed. Totals include385 positive flux and-42 negative flux,248 unresolved
drops,12 forced rebates and16 terminal stock, yielding67 forced moves.

For the N129,width12 attainer above, the ledger is exactly

    J=209-19=190, L=166, R=5, B_end=0,
    F_W=190-166-5=19, F_C=15.

This explicitly retains the cancellations; it is not a uniform bound on
the flux for all original inputs or all schedules.
