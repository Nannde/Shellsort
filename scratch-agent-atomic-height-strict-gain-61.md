# A D=4 exact rational gain for the shared atomic-height relaxation

2026-10-10. Main text is unchanged. This supplies a concrete gain for the
§125 relaxation, with no reliance on floating-point SDP optima. The gain
is relative to separately maximizing **the same relaxed terminal**, not
relative to an exact linear-extension terminal.

## Actual entrance state and variables

Run gap 3 on the globally sorted four-token input. The reachable state is
`pi=(0,1,2,3)`, `P={0 -> 3}`. Take next gap `h=2` and terminal modulus `q=2`.
The chains are `C=(0,2)` and `E=(1,3)`. Label their atomic choices by swap
bits `s,u in {0,1}`. The reward is `s+u`.

For each threshold `t=1,2,3`, use exactly §125's expanded local states
`(s,k_C)` and `(u,k_E)`, cutoff values `k_C,k_E in {0,1,2}`, their two-chain
joint law `y^t`, shared order marginals `x_C(s),x_E(u)`, and unary height
laws. Here the q-heights are simply `(k_C,k_E)`.

Put `S=x_C(1)`, `U=x_E(1)`. The shared next-pass reward is `S+U`. Both lie
in `[0,1]`.

## Why the moment relaxation becomes exactly cardinal at each threshold

Since there are only two chains, `y^t` is a global joint distribution of
all expanded local states for that threshold. Its marginals imply

\[
 \sum y^t(k_C+k_E)=t,
 \qquad\sum y^t(k_C+k_E)^2=t^2,
\]

where the latter is exactly the sum of all entries of the linked height
second-moment block. Consequently

\[
 \sum y^t(k_C+k_E-t)^2=0.
 \tag{G1}
\]

All summands are nonnegative, so every positive joint entry has
`k_C+k_E=t`. This is an exact rational consequence of the existing moment
equations, not an added combinatorial cut or a numerical observation.

For heights supported on `{0,1,2}`, the first two moments uniquely determine
the unary probabilities: `p_2=(E k^2-E k)/2`, `p_1=2E k-E k^2`, and
`p_0=1-p_1-p_2`. Thus their law is precisely the marginal cutoff law of
`y^t`. The unary absolute-value objective is its actual Hamming expectation.
No mismatch between a freely chosen unary law and pair factors remains.

The PSD condition is valid for these moment laws and does not weaken the
following deductions; no spectral edge assumption is needed in this small
case.

## Rational inequalities giving the strict gain

For threshold 1, the reference initial-segment heights are `(1,0)`.
By (G1), allowed cutoff pairs are `(1,0)` and `(0,1)`. Hamming distance is
0 on the first and 2 on the second. If the second occurs with `u=1`, the
low token in chain E is token 3, while chain C is empty, so token 0 is high.
The fixed history arc `0 -> 3` forbids this joint entry. Hence

\[
 T_1\le2\Pr(u=0)=2(1-U).
 \tag{G2}
\]

For threshold 3, reference heights are `(2,1)`. Cutoff pairs are `(2,1)`
and `(1,2)`; Hamming distance is 0 and 2, respectively. The second with
`s=1` makes chain C's only low token 2, leaving token 0 high, while the full
chain E includes low token 3. Again `0 -> 3` forbids the entry. Therefore

\[
 T_3\le2\Pr(s=0)=2(1-S).
 \tag{G3}
\]

For threshold 2, reference heights are `(1,1)`. The only cutoff pairs are
`(0,2),(1,1),(2,0)`, with distances `2,0,2`; hence

\[
 T_2\le2.
 \tag{G4}
\]

All these inequalities follow from normalizations, shared marginals,
linked first/second moments, and explicit forbidden-history entries.
Multiplying (G2)--(G4) by the terminal coefficient 2 gives the finite dual-
style upper certificate

\[
 \begin{aligned}
 (S+U)+2(T_1+T_2+T_3)
 &\le S+U+2[6-2S-2U]\\
 &=12-3(S+U)\le12.
 \end{aligned}
 \tag{G5}
\]

The coefficient multiplying the variance identity (G1) can alternatively
be chosen as any sufficiently large integer to penalize the finitely many
noncardinal entries, so (G5) admits a finite algebraic certificate. Using
the equality plus nonnegativity as above avoids guessing such a multiplier.

## Exact attainment and independent comparison

Choose deterministic shared `s=u=0` at all thresholds. Use these low ideals:

| threshold | low tokens | cutoff heights | Hamming |
|---|---|---|---:|
| 1 | `{1}` | `(0,1)` | 2 |
| 2 | `{0,2}` | `(2,0)` | 2 |
| 3 | `{0,1,3}` | `(1,2)` | 2 |

Every row is an ideal of the same postpass order
`0 -> 2`, `1 -> 3`, `0 -> 3`. Set all local and pair laws to the indicated
point masses, choose matching unary height laws, and use rank-one moment
matrices. All cycle cuts, history downclosure constraints, postpass physical
constraints, PSD constraints, and moment totals hold. The joint relaxed
objective is 12, so (G5) proves its **exact optimum** without an optimizer.

The independent relaxed terminal maximum is `T_1+T_2+T_3=6`, attained by
these same three rows. The independent next-pass reward maximum is 2:
both atomic chains swap, compatible with the history. For example the
initial rank word `(1,3,0,2)` realizes this state at the end of its no-swap
first gap-3 comparison and then swaps both gap-2 chains. Its postpass order
is `2 -> 0 -> 3 -> 1`, acyclic. Thus independent optimization gives

\[
 \max w+2\max(T_1+T_2+T_3)=2+12=14,
\]

whereas the shared-choice relaxation is exactly 12. This is the requested
strict gain from the actual joint interface.

## Extent and remaining defect

The threshold ideals in the attaining table are not nested. Therefore this
SDP relaxation is still looser than the true terminal: at `s=u=0`, true
maximum footrule is 4, while the relaxed sum is 6. In fact the five valid
extensions are `(0,1,2,3)`, `(0,1,3,2)`, `(0,2,1,3)`, `(1,0,2,3)`, and
`(1,0,3,2)`; their footrules are `0,2,2,2,4`. Thus an independent upper
using exact F* would give `2+2*4=10`, already below 12. The present gain is
not advertised as an improvement on exact extension optimization.

For a precise comparison, the true maximum postpass footrules for atomic
choices `(s,u)=(0,0),(0,1),(1,0),(1,1)` are respectively `4,2,2,2`. Adding
the reward and terminal factor 2 gives `8,5,5,6`, so the true combined maximum
of `next reward + 2 actual postpass footrule` is 8. The parent independently
checked all 12 rank assignments compatible with the entrance history.

| method for the same entrance state | bound |
|---|---:|
| Independent reward and relaxed threshold terminal maxima | 14 |
| Shared atomic-height relaxation, exact value proved above | 12 |
| Independent reward and true maximum-footrule terminal | 10 |
| True joint maximum of reward plus twice actual postpass footrule | 8 |

The last quantity concerns the factor-2 footrule terminal, not the exact
future inversion maximum `K`, and no equality between those two terminals
is implied.

The small certificate shows shared choices and linked moment constraints
can exploit a reward/terminal conflict. It does not establish a useful
asymptotic family, a cheap anchor, or a universal approximation guarantee.
Adding inter-threshold nesting could remove the specific terminal defect,
but its size and efficacy require a separate proof.
