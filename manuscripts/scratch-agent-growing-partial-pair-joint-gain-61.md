# A quadratic joint deficit from partial pairs in an actual growing history

2026-10-10. Independent scratch; shared manuscript unchanged.

## The growing actual history and theorem

Let `k>=32`, `D=4k`, complete gaps `(2k+1,2k)`, and take next gap 2.
Reach the completed-prefix history on globally sorted input. Its physical
token order is identity, and its observed poset P is generated exactly by

\[
 r<r+2k\quad(0\le r<2k),\qquad
 r<r+2k+1\quad(0\le r<2k-1).                         \tag{1}
\]

Any rank assignment respecting (1) reproduces both no-move prefix passes.
Let R be its next-gap-2 moves, and let F be the resulting footrule.
Put `S=F/2`, and define the full compatible-history maxima

\[
 J_k(\alpha)=\max_{\operatorname{Lin}(P)}(R+\alpha S),\qquad
 I_k(\alpha)=\max R+\alpha\max S.
\]

**Theorem.** For every fixed real `alpha>0` and every `k>=32`,

\[
 \boxed{I_k(\alpha)-J_k(\alpha)
       \ge\min\{1/64,\alpha/4\}\,k^2.}              \tag{2}
\]

Equivalently this is an Omega(D squared) deficit for the normalized
joint objective `R+alpha F/h` at `h=2`. It retains every actual cross-chain
history arc. The joint value itself is still quadratic, since
`max R=3k(k-1)`; (2) is a genuine shared-choice gain, not a near-linear
move upper or a completed multiscale Shellsort construction.

## Local reward maximum and the overlap deficit

There are `2k` known gap-2k lists `(r,r+2k)`, each with its first token
smaller than its second. Each physical parity chain consists of k such
lists, whose pairs are naturally alternating. For one pair of lists the
maximum cross inversions is 3. Descending list-block order simultaneously
attains every pair maximum in one parity chain. Therefore

\[
 R_{\max}\le 6\binom{k}{2}=3k(k-1).                  \tag{3}
\]

This upper is attained under the actual cross-chain history. Assign ranks
by increasing score `-2r` for token r and `-2r+3` for token `r+2k`.
Same-list arcs in (1) have score increment 3, and adjacent-list arcs have
increment 1. Within either physical parity chain, the k two-token list
blocks occur in descending r order. Thus (3) is equality.

Fix an arbitrary compatible rank assignment and put

\[
 d=R_{\max}-R\ge0.                                  \tag{4}
\]

At any low-rank ideal cut let `eta_r` be the number selected from list
`(r,r+2k)`, so `eta_r` is 0, 1, or 2. A list with `eta_r=1` is called
partial. Let p_E and p_O count partial even and odd lists, and `p=p_E+p_O`.

Any two partial lists in the same parity chain have both first tokens
below the cut and both second tokens above it. Their four-token rank
order therefore has at most 2 inversions, losing at least one against
its pair maximum 3. All local inversion pairs belong to exactly one pair
of known lists. Consequently, at every legal cut,

\[
 d\ge\binom{p_E}{2}+\binom{p_O}{2}
 \ge\frac{(p-1)^2-1}{4},
 \qquad p\le1+\sqrt{4d+1}.                           \tag{5}
\]

This is a cut-dependent reward budget, with the same d for every rank
threshold. It is not a sum of repeated copies of R over thresholds.

## Actual cross-chain arcs control terminal height

The second group of observed arcs in (1) implies

\[
 \eta_r=2\Longrightarrow\eta_{r-1}\ge1\qquad(1\le r<2k).
                                                               \tag{6}
\]

Let E and O be the numbers of selected tokens at even and odd physical
positions, and put `delta=E-O`. Then

\[
 -p\le\delta\le p+2.                                \tag{7}
\]

For the lower bound, write
`-delta=sum_a(eta_(2a+1)-eta_(2a))`. By (6), a positive summand is at
most 1 and can be charged to its partial current odd list or partial
preceding even list. These charges are distinct. For the upper bound,
set `eta_-1=0` and write
`delta=sum_a(eta_(2a)-eta_(2a-1))-eta_(2k-1)`.
The same charging works except at r=0, whose summand is at most 2.
Dropping the nonpositive final term proves (7).

At threshold `t=E+O`, gap-2 sorting puts the selected tokens in the first
E even positions and first O odd positions. Its postphysical Hamming
distance from the ordinary prefix of length t is exactly

\[
 H_t=|E-\lceil t/2\rceil|+|O-\lfloor t/2\rfloor|
     =|\delta-(t\bmod2)|.                            \tag{8}
\]

The parity correction is essential. Since `t=sum eta_r`, one also has
`t mod2=p mod2`. If p is even, (7) gives `H_t<=p+2`. If p is odd, it
gives the slightly stronger `H_t<=p+1`. Thus, uniformly,

\[
 H_t\le p+2\le3+\sqrt{4d+1}.                         \tag{9}
\]

Footrule coarea and `D=4k` now give the general coupled budget

\[
 \boxed{S=\frac12\sum_{t=1}^{4k-1}H_t
        \le2k\left(3+\sqrt{4d+1}\right).}            \tag{10}
\]

The bound expresses why near-maximal local inversion reward forces a
small terminal height: many simultaneous partial pairs would be needed
for a large parity imbalance, and those overlaps incur local reward loss.

## A real terminal witness and the quantitative deficit

The terminal maximum need not be solved exactly. It suffices to exhibit
a compatible assignment with `S>=k squared`. For `0<=a<k`, assign ranks

\[
 x_{2a}=k+a,\quad x_{2a+1}=a,\quad
 x_{2k+2a}=3k+a,\quad x_{2k+2a+1}=2k+a.
\]

All first-list tokens have ranks below all second-list tokens, so every
arc in (1) holds. Each parity chain is already sorted; its parity rank
word is `O^k E^k O^k E^k`. The cross inversions of two naturally
interleaved sorted parity chains equal half the footrule, yielding

\[
 S=k(k+1),\qquad S_{\max}\ge k(k+1)\ge k^2.          \tag{11}
\]

For any compatible assignment, the independent-minus-assignment gap is

\[
 I_k(\alpha)-(R+\alpha S)=d+\alpha(S_{\max}-S),       \tag{12}
\]

whose two terms are nonnegative. If `d>=k squared/64`, (12) is at least
`k squared/64`. Otherwise

\[
 \sqrt{4d+1}\le k/4+1,\qquad
 S\le k^2/2+8k\le3k^2/4\quad(k\ge32).
\]

Equations (11)--(12) then give a gap at least `alpha k squared/4`.
Taking the smaller of these two cases and maximizing the assignment's
joint objective proves (2).

The proof supplies a growing actual family with a quantitative gain
without extrapolating a finite exact frontier. It does not establish the
empirically suggested exact formula for `max(R+S)`, nor does it depend
on that formula.

## Scope and independent verification

The local pair bound, adjacent-list history, threshold parity correction,
and terminal coarea all refer to one common rank assignment. Dropping
the actual cross-chain arcs would invalidate (6)--(9) and destroy the
argument. The proof does not multiply independent scaled copies of D8.

`verify_agent_growing_partial_pair_joint_gain_61.py` checks the two explicit
actual histories, local overlap loss, each common rank cut's partial-pair
and terminal-height budgets, and the final deficit. It uses polynomial
corridor DP only to check terminal maxima in finite diagnostic instances;
the theorem does not require their exact values or an exponential scan.

The run passed all six local merge orders and four overlapping orders,
398 explicit actual witnesses through `k=200`, and 660 random literal
history extensions through `k=200`. It checked every common rank cut's
partial-pair deficiency, actual parity correction, coarea sum, and the
final deficit for rational positive objective weights. Terminal diagnostic
maxima were computed by polynomial two-chain corridor DP. The proof's
core was also independently audited by root and anchor, including literal
history ideals and random compatible extensions; no mathematical issue
was found. TeX display delimiters were checked separately.
