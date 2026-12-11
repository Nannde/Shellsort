# Strict arm support through a complete affine pass: exact scope and equality loss

Independent retree_61 audit, 2026-10-11. This records the parent's proposed support argument and the mandatory-anchor endpoint correction. It does not prove an amplitude floor, conserved steep slope, or a multiband traffic lower.

Let `X_i=i+v_{i mod d}` be a numerical affine bijection, with a strictly falling arm of `L<d` consecutive physical residue edges. Suppose `q=1 mod d` and every falling increment obeys

\[
-2q< v_{a+1}-v_a<0.
\tag{AS1}
\]

Define the phase lift `z_a=a+v_a/q` on the circle of circumference `d`. Along the falling arm its steps lie strictly between `-1` and `1`. The `L+1` vertices lie in a real interval `I` of length less than `L<d`, and are distinct modulo `d`: a collision would duplicate a numerical key in the corresponding physical `q` chain.

Every gap between consecutive ordered arm vertices is strictly less than one. Indeed, a path connecting the minimum to the maximum must cross each such gap; the crossing path edge would have length at least the gap. A gap of length at least one would therefore contradict (AS1). The projection of `I` to the circle is injective. Adding the other phase vertices can only split its gaps. If `M>=L+1` total vertices lie inside `I`, the `M-1>=L` circular neighboring gaps internal to that interval are all strictly less than one.

The exact canonical-folding formula makes each such gap `g` an output error increment `q(g-1)<0`. Thus

\[
\#\{\text{strict falling output edges}\}\ge L.
\tag{AS2}
\]

If the output is cyclically unimodal, these strict falling edges belong to its single falling arm. The counting conclusion itself does not require that additional shape conclusion.

At a regular positive gap, a retained previous positive gap `p<2q` gives falling increments at least `-(p-1)>-2q`, by integer strictness. Hence this strict support lemma applies exactly to those regular passes.

## The non-strict version and an equality charge

If the hypothesis is weakened to `-2q<=delta v<0`, all phase steps instead lie in `[-1,1)`. The same argument gives at least `L` **nonpositive** output edges. It does not guarantee `L` strictly negative edges.

Let `K` be the number of old falling edges with increment exactly `-2q`, equivalently phase step `-1`. Every sorted phase gap of length exactly one inside `I` must be crossed by an old arm edge of length at least one. Such a crossing edge has length exactly one, so it is one of those `K` equality edges. Different unit gaps cannot be charged to the same length-one edge. Consequently the precise strict-support correction is

\[
\#\{\text{strict falling output edges}\}\ge L-K.
\tag{AS3}
\]

Reversing residue orientation gives the corresponding negative-gap statement: strict positive output support is at least the old strict positive support minus the number of old positive increments equal to `2q`.

The same strict-count conclusion includes plateaus. Take a weak falling peak-to-trough arm of `L<d` edges, with `Z` old zero increments, `K` old increments equal to `-2q`, and all others in `(-2q,0)`. Its phase steps lie in `[-1,1]`: plateaus give `+1`, equality edges give `-1`, and all others have absolute size less than one. The interval has width at most `L<d`, so its closed projection is injective, with no endpoint collision. All internal sorted gaps are at most one. Every unit gap can be charged injectively to an old path edge of length one, hence to one of the `Z+K` plateau/equality edges. The number of strict negative output edges is therefore at least

\[
L-Z-K=\#\{\text{old strict falling edges}\}-K.
\tag{AS3p}
\]

The mirrored statement includes weak rising arms. Constant input vectors have zero strict support and satisfy the count trivially. This plateau extension matches the generated candidates in the verifier.

At a mandatory negative anchor `q=m-1`, the retained previous negative anchor `Q=2m-1=2q+1` gives only `delta v<=Q-1=2q`. It therefore supplies the non-strict hypothesis, with possible equality loss. Applying (AS2) to this endpoint without treating that equality would be invalid.

## An exact odd-reflected endpoint counterexample

Let `d=4`, `q=4L-1`, `L>=1`, and use

\[
v=(0,0,-q,q).
\tag{AS4}
\]

Its raw numerical residues are `(0,1,3,2)`, so it is an affine bijection with mean zero. It is cyclically unimodal and has the odd reflection `v_{1-a}=-v_a`. Its increments are `(0,-q,2q,-q)`. Thus it is sorted at the old positive gap `p=q+2` and old negative gap `Q=2q+1`.

Its negative `q` phase residues `a-v_a/q` modulo four are `(0,1,3,2)`, the identity phase multiset. Exact canonical folding gives `v'=0`. Its strict positive edge count therefore falls from one to zero at the mandatory-anchor equality. This is consistent with the exact-annihilation path lemma: its entering energy is only `2q^2`, rather than a wide `q^2d^3` reserve.

The counterexample rules out unqualified strict-support monotonicity for negative anchors. It does not refute a quantitative support statement for the particular wide reflected source, or a corrected argument tracking equality edges and boundary shoulders. Such a tracking argument must preserve one actual trajectory and cannot obtain range merely from weak zero-edge support.

The independent verifier `verify_agent_affine_strict_support_61.py` passed 78,150 generated affine candidates, including 35,962 strict positive-pass checks, 38,558 positive-pass equality corrections, 30,677 negative-pass equality corrections, and 24 odd-reflected endpoint counterexamples. Its audit is `scratch-agent-affine-strict-support-audit-61.json`. These checks support the exact counting statements, not an amplitude or long-word theorem.
