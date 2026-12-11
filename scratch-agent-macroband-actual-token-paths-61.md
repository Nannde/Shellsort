# Exact self-avoiding actual token paths in the median macroband lower family

2026-10-11. Independent analytic corollary and verifier. Imports the
registered median parity input without editing it. This resolves actual
token rank feasibility for long paths; it does not give a bit-reversal
upper or a lower for every macroband order.

The macroband has H left slots and H right slots, with each diagonal d
comparing (L_i,R_{i+d}) for i+d<H. Fixed left-slot values decrease and
fixed right-slot values increase. Actual rank tokens alternate between
sides and cannot revisit a slot, but that fact alone does not bound their
paths logarithmically.

Use either median preorder and its explicit parity-hidden input from
`scratch-agent-macroband-median-parity-lower-61.md`. Write M=H/2.
Only an M-by-M triangular active subsystem swaps; its diagonals occur in
ascending order d=0,...,M-1. The full positions corresponding to active
slots ell_a,r_b are L_{2a},R_{2b+parity}, where parity is 0 for lower
median and 1 for upper median. All hidden tokens remain fixed.

Label the active actual rank tokens

\[
 v_t=3M-1-t,\qquad 0\le t<2M.
\]

Token v_t participates in exactly the active passes

\[
 d=0,1,\ldots,\min(t,2M-1-t).                   \tag{1}
\]

Immediately after any such pass its active position is

\[
 \boxed{
 \begin{cases}
 r_{(t+d)/2},&t\equiv d\pmod2,\\
 \ell_{(t-d-1)/2},&t\not\equiv d\pmod2.
 \end{cases}}                                    \tag{2}
\]

Its successive left visits strictly decrease their indices, while its
successive right visits strictly increase them. Hence these are actual
self-avoiding paths, with distinct ranks and successful comparisons at
every listed step. They are not paths inferred from circuit depth.

## Proof

At active pass d, comparator (ell_a,r_{a+d}) holds the actual ranks

\[
 3M-2a-d-1=v_{2a+d},\qquad
 3M-2a-d-2=v_{2a+d+1}.
\]

It swaps those two adjacent ranks. Token indices participating at this
pass are precisely d,d+1,...,2M-d-1. Thus t participates exactly when
d<=min(t,2M-1-t), proving (1).

If t=2a+d it is the left endpoint and moves to r_{a+d}=r_{(t+d)/2}.
If t=2a+d+1 it is the right endpoint and moves to ell_a, giving the
second line of (2). As d increments the cases alternate. Every second
left visit decreases its index by one; every second right visit increases
its index by one. This proves self-avoidance and rank realizability.

The exact token move counts, listed by t, are therefore

\[
 1,2,\ldots,M,\ M,M-1,\ldots,1.                 \tag{3}
\]

Two central tokens each make M=H/2 moves. The average among the 2M
active tokens is (M+1)/2, which is linear. Summing (3) gives

\[
 \sum_t\#\text{moves of }v_t=M(M+1).
\]

Every swap moves two tokens, so the actual global swap count is
M(M+1)/2=H^2/8+H/4. Long individual paths and the global quadratic
cost are separately established here: the global conclusion uses the
whole distribution, rather than one long token.

## Scope and verification

Thus neither standard depth-first median preorder admits an all-input
O(log H) per-token bound, and their all-input global O(H log H) bound
is already ruled out by the same-input quadratic family. Other gap
orders, including bit reversal, remain separate questions. Plain circuit
depth and fixed-slot monotonicity cannot settle those questions.

`verify_agent_macroband_actual_token_paths_61.py` independently follows
each original rank token through every actual comparator of both
registered median schedules. It checks (1)--(2) after each active pass,
the exact final length distribution (3), side alternation, distinct slot
visits, monotone indices on each side, and immobility of all hidden
tokens. All 16 cases H=2,4,...,256 passed, totaling 22100 successful
swaps. The infinite-family result follows from (1)--(3), not a fit to
these audits.
