# A fixed Green skeleton gives a deterministic upper on recursive extra cost

2026-10-11. Independent analytic scratch; shared manuscript unchanged.
Uses the actual recursive input from
`scratch-agent-pratt-recursive-green-length-lower-61.md`.

## The all-scale certificate

Let pi_h be that explicit recursive input on the complete band A_h,
and C_h its recursive Green certificate. All certificate Green
transpositions have a fixed geometric schedule, determined by the
semigroup recursion rather than by actual old-pool token identities.
Factor these transpositions out by a moving-wire permutation.

Label initial wires by their initial ranks 0,...,h-1. At a nongreen
comparator, let i and j be the current moving-wire labels of its
physical left and right endpoints. Define the deterministic source

\[
 R_h=\sum_{\substack{\text{nongreen comparator gates}\\i>j}}(i-j).
                                                               \tag{1}
\]

The sum ranges over all eligible adjacent-chain gates in the fixed
Pratt word, after each pass's certificate Green permutation has
been applied. It does not read the actual nongreen outcomes.
Then the recursive trajectory has the valid architecture upper

\[
 \boxed{C_h\le W_h(\pi_h)\le C_h+2R_h.}            \tag{2}
\]

More exactly, if E_h is its number of extra swaps, N_h^- the number
of negatively oriented nongreen gates, I_fin the final inversion
count on moving wires, and B_- the total inversion increases of
actual negative swaps, then

\[
 E_h\le N_h^-+B_--I_{\rm fin}
       \le2R_h-I_{\rm fin}.                        \tag{3}
\]

No analytic order for R_h is proved here. In particular this note
does not claim R_h=O(hS), protected o(E_B), or matching realization.
Formula (2) is a new fixed-source bound for the actual explicit
input, not an upper for arbitrary internal assignments.

## The fixed geometric Green gates

A recursive node has support positions a-t, t in T, cutoff c,
with T a subtractive ideal of S_{>c}. At the birth of a child with
coin q>c, every t in T with H(t)=q has its old predecessor t-q
still in T. The certificate transposition is the physical edge

\[
 (a-t,a-t+q).                                      \tag{4}
\]

These edges are determined entirely by (T,c,a) and q. Node supports
remain occupied by their prescribed rank intervals until their
birth inputs, so all gates (4) are actual inversions. At a fixed
pass their endpoints are disjoint: full Pratt parent orders make
all actual inversions a matching, and the node accounting categories
are disjoint. There are exactly C_h such gates over the word.

The Green gates at a pass may be performed first. The q-pass input
has only adjacent-chain inversions, forming a matching. Swapping
any subset of them deletes precisely those inversions and creates
no new ones; the others are unchanged. Thus apply the certificate
Green matching first, then perform all remaining adjacent-chain
comparators in physical order. This produces exactly the actual
restricted q-sort. No independence of the old pool is assumed.

## Removing the skeleton

Maintain a permutation P from physical positions to initial wire
labels. Initially P(u)=pi_h(u). At every Green transposition swap
the two values of P, while also performing the forced swap on the
actual ranks. The moving-wire rank state y is defined by
y_{P(u)}=x_u. Green swaps leave y unchanged. Initially y_i=i, so
its inversion count is zero.

At a nongreen comparator the wire labels i=P(u), j=P(v), u<v,
are known from the fixed skeleton. If i<j, its usual compare-exchange
sorts y on the increasing wire order. A successful swap reduces
the moving inversion count by

\[
 1+2\#\{k:i<k<j,\ y_j<y_k<y_i\}\ge1.             \tag{5}
\]

If i>j, the comparator is negatively oriented relative to increasing
wire order. A successful swap exchanges an ordered moving pair into
an inverted pair, increasing its inversion count by at most

\[
 2(i-j)-1.                                        \tag{6}
\]

Let B_+ be the total decreases from actual positive swaps. Exact
telescope gives I_fin=B_--B_+. The number of positive extra swaps
is at most B_+, and the number of negative extra swaps is at most
N_h^-. Therefore

\[
 E_h\le B_++N_h^-=B_--I_{\rm fin}+N_h^-
 \le\sum_{\text{negative gates}}[2(i-j)-1]
            -I_{\rm fin}+N_h^-=2R_h-I_{\rm fin}.
\]

This proves (2)--(3). Each nongreen comparator orientation and each
wire distance in R_h is fixed before seeing the extra dynamics.
No actual-state potential has been silently replaced by a shadow
state in the telescope: the telescope uses the actual moving ranks,
and only the upper on each possible increase uses the fixed source.

## Exact weighted stock and a limitation of retired-subtree charging

The same fixed skeleton has an exact weighted Green budget:

\[
 \boxed{\sum_{\text{Green gates}}q
        =\sum_{w\in W_h}w
        =\frac{h(M_h-h)}2.}                         \tag{7}
\]

The first identity counts the same canonical coins by node versus
endpoint; the second uses affine complement symmetry. For
S=v_2(h)+v_3(h), the affine maximum recursion gives
hS<M_h-h<=4hS, hence (7) is Theta(h^2 S). If all weighted extra
transport could be bounded by a constant multiple of (7), it would
give W_h(pi_h)=O(hS), because every actual gap is greater than h.
Such a transport upper is not established by (2).

Every actual swap has q no larger than the smallest nonzero birth
coin of its original-rank LCA children. Equality is a certificate
Green swap; strict inequality is old-old. This follows from future
rank-interval autonomy if q exceeds the LCA node cutoff, and is
immediate if the node itself is already retired. Thus old-old
payment has two distinct locations: inside a retired subtree, or
across retired children of a still-live parent. A stock accounting
restricted only to retired common subtrees misses the latter.

The h=64 recursive input is an exact counterexample to that
restricted accounting. Its six extra swaps split into three with
LCA the still-live root (cutoff 64, q=81) and three with LCA the
retired child (cutoff 96, q=81). Root pairs have child labels
(486,0), (162,216), (216,243); the same pattern appears in the child.
The root pairs are not contained in any retired common rank subtree.

## Finite audit and what remains

The companion verifier independently applies all Green gates first,
updates the fixed wire map, checks each moving inversion change,
and compares the result with the original actual trajectory.
It verifies (2)--(3) without sampling or rate fitting.

For h=64, C_h=150, actual extra swaps=6, R_h=8. For h=128,
C_h=346, extra=10, R_h=18. The stronger tempting bound R_h<=C_h
is false: h=243 has C_h=741 and R_h=1397, despite only 57 actual
extra swaps. This warns that a large source is an upper opportunity,
not evidence of an actual lower. These examples audit exact formulas
and reject a specific finite inequality; no asymptotic trend is
inferred.

The next analytic question is the order of this fixed negative
source, or a sharper source that exploits the whole-pass cancellation
of current-child internal reserves. If the source is too large,
the gap between possible inversion injection and its actual uptake
must be controlled rather than treating all negative gates as paid.
