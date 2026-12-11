# A comparator source with full-root terminal inventory credit

2026-10-11. Independent all-scale analytic certificate for the actual
recursive input. No shared manuscript or frozen verifier was edited.

Use the fixed Green wire conjugacy and the chronological rank components
from `scratch-agent-pratt-terminal-component-stock-61.md`. Let f(w) be
wire w's final physical slot under the Green skeleton. Let k(w) be its
index in the increasing list of all h final physical slots. These are
the full root band's final positions and indices. No index is compressed
to an old pool, and the physical coordinate is the original M_h coordinate.

The component construction discards gates touching Green endpoints or
crossing distinct geometric live old pools. It then processes the remaining
gates chronologically, merging rank components whenever a success is
possible. Every actual extra is in this fixed list. A component A carries
exactly its original rank-label set, so its extrema bound all current ranks
on its wires. The construction and its final inventory lower K_h^act are
the same ones used in the terminal-component certificate.

At a listed nongreen gate, let i,j be the physical left and right wire
labels, and A,B their components immediately before that gate. Define

\[
 R_h^f=\sum_{\substack{\text{listed gates}\\
                       k(i)>k(j),\ \max A>\min B}}
       \min\{k(i)-k(j),\ \max A-\min B\}.         \tag{1}
\]

The sum reads component feasibility, not actual comparator outcomes. A
same-component gate is included when its rank range is nontrivial.
The actual extra count E_h has the deterministic bound

\[
 \boxed{E_h\le Q_h:=K_h^0-K_h^{\rm act}+2R_h^f.} \tag{2}
\]

This credits surviving root inventory. It does not replace actual terminal
inventory by the Green shadow: K_h^act is an independently proved lower.
No asymptotic order for R_h^f or Q_h is established here.

## Proof using final-slot inversions

Let y_w be the actual moving rank on wire w. Initially y_w=w. Measure
ordinary inversions of the array y in increasing k(w) order, calling
the inventory J. Its initial value is K_h^0, the Green-only terminal
physical inversion count. Green swaps leave y unchanged, so they also
leave J unchanged. At the end, wire w physically occupies f(w); hence
J equals the actual root terminal physical inventory V_h.

For a successful nongreen comparator, let a>b be its actual left and
right ranks. If k(i)<k(j), the comparator sorts its endpoint values in
final-slot order and decreases J by at least one. If k(i)>k(j), it puts
an ordered final-slot pair into inversion. Its increase is

\[
 1+2\#\{t:k(j)<t<k(i),\ b<y_t<a\}
 \le 2\min\{k(i)-k(j),a-b\}-1.                 \tag{3}
\]

Component rank sets give a-b<=max A-min B. If max A<=min B, success
is impossible. Thus every successful backward gate's increase is at most
2m-1, where m is its summand in (1).

Let B_f^- be total actual backward increases, B_f^+ total actual forward
decreases, and N_f^- the actual backward success count. Exact telescope
and the forward cost lower give

\[
 V_h=K_h^0+B_f^--B_f^+,\qquad
 E_h\le B_f^++N_f^-.
\]

Adding one per successful backward gate cancels the minus one in (3).
Summing over the feasible listed gates and using V_h>=K_h^act yields

\[
 E_h\le K_h^0-V_h+B_f^-+N_f^-
      \le K_h^0-K_h^{\rm act}+2R_h^f.
\]

This proves (2). In particular the exact source term is attached to
comparators that run backward in final physical order, rather than
comparators that run backward in initial wire-label order. Those two
orientations need not agree.

## A necessary future-transport imbalance

The final-slot source has a deterministic Green transport interpretation.
Consider a listed gate at gap q whose two endpoints lie in the live old
pool of recursive node N with offset o_N. Both wires have already completed
every positive Green translation inside their retired children. Their
remaining positive Green translations are exactly the future births of
N and its ancestors. The sum is the same for both wires, namely o_N.

Let Lambda_w(q) be wire w's total remaining leftward Green displacement
after this phase. At current physical positions u and u+q,

\[
 f(i)=u+o_N-\Lambda_i(q),\qquad
 f(j)=u+q+o_N-\Lambda_j(q).
\]

Therefore

\[
 \boxed{f(i)>f(j)
 \iff \Lambda_j(q)-\Lambda_i(q)>q,}
                                                               \tag{4}
\]

and the physical reversed width is Lambda_j-Lambda_i-q. The index
difference k(i)-k(j) counts full-band final slots in that physical interval.
Thus only a strict imbalance in future old-token Green transport can
activate the source geometry (1). A shared future child translation
cannot reverse the pair.

For each wire w, its total positive Green displacement over the complete
protected trajectory equals its initial recursive offset o_w: these are
the coin labels along its ancestor path. It starts at M_h-o_w, so its
total leftward Green displacement is exactly M_h-f(w). Consequently

\[
 0\le\Lambda_w(q)\le M_h-f(w),\qquad
 \sum_w(M_h-f(w))=\frac{h(M_h-h)}2.
\]

This is the weighted Green stock again, now with a per-wire terminal
identity. It does not by itself bound R_h^f: multiple listed gates can
read the same remaining transport stock. Controlling that reuse, or
its actual uptake, remains necessary for an architecture ceiling.

## Fair comparison with the whole-pass component certificate

Both certificates use exactly the same filtered gate list, chronological
merges, final components, K_h^0, and K_h^act. The older source is
P_h=2L_h+K_h^0-K_h^act; the source here is Q_h=2R_h^f+K_h^0-K_h^act.
Thus E_h<=min(P_h,Q_h) is valid. No universal ordering of P_h,Q_h
is claimed.

| h | C_h | actual E_h | K_h^0-K_h^act | R_h^f | Q_h | P_h |
|---:|---:|---:|---:|---:|---:|---:|
| 64 | 150 | 6 | 10 | 0 | 10 | 10 |
| 243 | 741 | 57 | 934 | 0 | 934 | 984 |
| 729 | 2664 | 225 | 10896 | 0 | 10896 | 12014 |
| 1024 | 3862 | 144 | 1656 | 38 | 1732 | 2524 |

These are exact finite certificate audits, with no growth-rate inference.
For h=1024 both constructions have 830 final components and
K_h^act=132226. The current whole-pass upper is 2524; an earlier
message's 5262 figure was unverified and is superseded by this same-
implementation comparison.

## Pure powers of three still need a backward source

Even the actual claim that all extras run forward in final-slot order
for pure powers of three is false. At h=3^10=59049, the actual recursive
trajectory has this successful nongreen comparison:

| q | physical u,v | actual a,b | moving wires i,j | final f(i),f(j) |
|---:|---|---|---|---|
| 131072 | 488377,619449 | 14799,14798 | 14799,14798 | 786889,762441 |

Its a>b confirms actual success, and f(i)>f(j) confirms backward
orientation. That complete trajectory has 51 terminal-backward extras
among 35433 extras. The example rejects universal terminal-forwardness;
it does not provide an asymptotic source estimate.

## Verification

`verify_agent_pratt_final_slot_source_61.py` imports the frozen lineage and
terminal-component interfaces. It independently replays all listed gates
on moving ranks indexed by full-root final slots, checks each exact
inversion change, checks the phase result against the original actual
trajectory, and recomputes inventory with a Fenwick tree. It also checks
that the final DSU components and terminal lower coincide with the older
certificate, making the table a comparison on the same implementation.
It passes 22 complete bands and 417 listed-gate audits, plus the listed
larger cases.

`verify_agent_pratt_pure_three_terminal_backward_61.py` independently
streams the complete h=59049 trajectory, with no snapshots or DSU source
assumptions. It checks every actual pass's inversion matching, forced
Green gates, and sorted output chains, then verifies the precise event
and its final-slot orientation. Both new scripts passed. No analytic
O(hS) bound for either remaining term in (2) has been proved.
