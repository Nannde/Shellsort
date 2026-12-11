# A disjoint rank-block shadow cover for the whole actual word

2026-10-17. Unregistered positive continuation. This resolves the overlap
bookkeeping left in the balanced-shadow lemma. It is a true same-input,
same-word inequality, not a proved small periodic fee or an occupied-time
entropy payment. Registered artifacts are untouched.

Let x_t,0<=t<=P be one ordinary N-key history, retaining q and q+1.
Assume every pass in the fixed word is genuinely matching by retained
2g,3g. Named numerical ranks are0,...,N-1. For an integer rank start u,
write c^u_r(t) for the number of keys in [u,u+q) on physical q-runner r.
For complete interior windows0<=u<=N-q, these are ordinary actual counts.
They are nonnegative integers of total q. A window is balanced exactly
when c^u(t)=(1,...,1).

The actual rank-window occupancy entropy is

    Psi_q(x_t)=(1/q) sum_(u mod N) sum_r c^u_r(t)log c^u_r(t),

using the genuine affine rank extension for boundary windows. The
interior-window contribution is a subset of this nonnegative sum.
Two-state contraction makes each window balanced forever once balanced.
A bad (unbalanced) window has an integer occupancy>=2, and hence

    1[window u bad at t] <= (1/(2log2)) sum_r c^u_r(t)log c^u_r(t).
                                                                  (DC1)

## One offset gives disjoint actual key blocks

For a in{0,...,q-1}, partition the entire integer rank line into blocks
[a+kq,a+(k+1)q). Keep the blocks wholly inside[0,N); at most2(q-1) actual
keys lie in the remaining endpoint fragments. For this ONE offset the
kept blocks are disjoint actual named key sets; they never overlap or
change their membership during the physical execution.

For a kept block B let tau_B be its first balanced checkpoint, or P if
it never balances before the last pass. Before tau_B, every key can be
a smaller endpoint at most once in each matching pass, so its block's
actual pre-balancing action is at most q tau_B. After tau_B the balanced
shadow theorem supplies an exact legal q-periodic shadow for the same
q named keys, for their ENTIRE remaining suffix. Its retained orders
and actual individual successful-left indicators agree checkpoint by
checkpoint. It is not a new independently selected periodic source
at each pass.

Suppose R_s is a proved uniform upper on the per-key actual action of
EVERY legal q-periodic shadow along the fixed suffix starting at s,
with its genuinely inherited entry constraints. This is a hypothesis
about the same fixed word, not an optimization over future words. Then
for every offset,

    W_word(x) <= 2(q-1)P
        +sum_(kept B) [q tau_B +q R_(tau_B)].               (DC2)

Endpoint fragments cost at most2(q-1)P, because each contains fewer
than q ordinary keys. Every other real key belongs to exactly one B.
Thus DC2 does not multiply a key's cost by the number of overlapping
windows that happen to be balanced.

## A single averaging handles all balancing times together

Define bad_u(t)=1 if the interior window[u,u+q) is still unbalanced at
checkpoint t,0<=t<P. Then tau_B=sum_(t=0..P-1)bad_start(B)(t).
As a ranges over its q possibilities, every interior start u appears
in EXACTLY one retained rank partition. Consequently

    (1/q) sum_a sum_(kept B) q tau_B
       =sum_(t=0..P-1)sum_(u=0..N-q)bad_u(t)
       <=(q/(2log2))sum_(t=0..P-1)Psi_q(x_t).              (DC3)

This averages the complete shared actual trajectory once, rather than
selecting a different good offset at every checkpoint. If R_s<=R for
all suffix starts, sum_B qR_tau<=NR for every offset. Hence at least
one single offset gives the exact wholeword bound

    W_word(x) <= NR+2(q-1)P
             +(q/(2log2))sum_(t=0..P-1)Psi_q(x_t).         (DC4)

A sharper version retains min(N,number of bad-window starts) at each
t, by the trivial bound on the number of starts, and retains the actual
suffix prices R_tau rather than their maximum.

If every relevant interior q-window is balanced initially, every kept
block has tau=0 and the entrance defect disappears: DC2 directly yields
W<=NR+2(q-1)P. For N a multiple of q, if the offset0 blocks are already
balanced, there are no endpoint fragments and W<=NR exactly. These are
true ordinary statements using disjoint real key blocks and their
same-history shadows, not a bulk periodic coefficient substituted
without finite boundary payment.

## Precise remaining payment

DC4 retains an OCCUPATION sum of the actual rank-window entropy, not
its telescoping drop. Monotonicity alone does not pay this occupation:
a nonzero plateau can persist for many passes. Nor has a sufficiently
small uniform periodic R been proved. These are the two mathematical
obligations remaining before DC4 yields a paid compression gain.

The conditional spatial-entropy lifetime transport is compatible with
DC2: one can try to pay pre-balancing action only at actual block/window
transitions, keep the single disjoint partition, and charge the rest to
its exact periodic suffix. Replacing the occupation by initial entropy
or separately maximizing each shadow would exceed the theorem.
