# Generic static short-arm obstruction

This is an exact finite family of independent static states. It is not a state
on the registered reflected source orbit, and the family is not being spliced
across bands into one input. Its purpose is to test which hypotheses are strong
enough to force a falling-arm length.

For dyadic `d=2^s` with `s>=3` (so `d>=8`), let `C=d/2-1`. On the cyclic edge gradients `g_a=v_{a+1}-v_a`, use

\[
g_a=2\quad(a\ne f),\qquad g_f=-2(d-1),
\]

where `f=d/4-1=(d/2-2)/2` is a reflection-fixed edge (for `d=16`, `f=3`).
The sum of the gradients is zero. If `w_0=0` and
`w_a=sum_{i<a}g_i`, then `sum_a w_a=d(2f-(d-1))`, so subtracting this integer
mean gives an integer vector `v` with `sum(v)=0`. The edge involution
`a\mapsto C-a-1` fixes `f` and preserves all other edges; therefore
`w_{C-a}+w_a` is constant, and centering by the mean gives
`v_{C-a}=-v_a`. The signs consist of one negative edge and one positive cyclic
run; hence `v` is weakly cyclically unimodal and its minimal weak falling arm has
`L=1`.

This is also an affine permutation profile. Since the exceptional gradient obeys
`-2(d-1)\equiv2 (mod d)`, every edge has `g_a\equiv2 (mod d)`. Thus
`a+v_a\equiv3a+const (mod d)`. For dyadic `d`, `gcd(3,d)=1`, so the residues
`a+v_a (mod d)` are all distinct and the associated affine word is bijective.

Take `m=8d`, `p=m+1`, and `q=p-d=7d+1`. The sole negative edge has magnitude
`2(d-1)<q`, so `p`, `q`, the mandatory `m-1` anchor, and `2m-1` are all already
sorted. Every corresponding `step` is exactly inert (`L_step=S_step=0`), hence
all listed anchors are retained. The trimmed core has no interior edges:
`C=0=O(d(p-q))`. The rising arm is unchanged, so the previous rising-core
copy condition holds exactly. Nevertheless `L/d=1/d`, tending to zero.

The verifier `verify_agent_generic_static_short_arm_61.py` constructs and checks
the family for `d=8,16,32,64`, including reflection, unimodality, integer
normalization, all four inert anchors, the copied rising core, and exact vectors.
The resulting audit is `scratch-agent-generic-static-short-arm-61.json`.

This obstruction only says that the formal trimmed-core bound and copied-core
condition do not imply a quantitative arm-length floor. To exclude it one needs
an additional orbit/state quantity, such as a lower bound on cumulative rising
phase block span (equivalently a rising block-slope/range floor). The registered
triangle source supplies such large-scale range empirically, but this static
family does not, and no orbit claim is made here.
