# Multiple same-orientation cross arcs: exact union-area price

2026-10-10. Independent scratch; the shared manuscript is not edited.
The physical word is naturally alternating `A0,B0,A1,B1,...`, with
`a=b` or `a=b+1`. The history consists of both internal list orders and
any collection of additional arcs `A_p<B_q`. There are no added B-to-A
arcs in this theorem.

## Exact formula

For each A index put

\[
 U_i=\min\bigl(\{q:\text{ an arc }A_p<B_q\text{ has }p\ge i\}
                \cup\{b\}\bigr),\qquad 0\le i<a.
                                                               \tag{1}
\]

These caps are nondecreasing. Every compatible merge corresponds exactly
to a nondecreasing integer sequence

\[
 0\le x_0\le\cdots\le x_{a-1},\qquad x_i\le U_i,
                                                               \tag{2}
\]

where `x_i` is the number of B tokens preceding `A_i` in rank order.
The inversion objective is

\[
 I(x)=\sum_{i=0}^{a-1}|x_i-i|.                         \tag{3}
\]

Define the two unrestricted endpoint values and the forced cross-pair area

\[
 A_*={a(a-1)\over2},\qquad B_*={b(b+1)\over2},\qquad
 F=\sum_{i=0}^{a-1}(b-U_i).
                                                               \tag{4}
\]

**Theorem.** The exact source maximum is

\[
 \boxed{K=\max\{A_*,\ B_*-F\}
        =\max\{A_*,\ I(U)\}.}                        \tag{5}
\]

Both `x=0` and `x=U` are feasible, and at least one attains the maximum.
Consequently the proposed family `x_i=0` before one gate and `x_i=U_i`
after the gate is sufficient, but its two endpoints already suffice.
There is no need to optimize over intermediate gates or several plateaus.

Each arc `A_p<B_q` forces the rectangle of cross pairs
`{(i,j):i<=p,j>=q}`. Their union is exactly `{(i,j):j>=U_i}`, so `F` is
the **union area**, not the sum of rectangle areas. A backwards scan of
the arc endpoints computes all caps in `O(a+b+number of arcs)` time,
and (5) then needs one additional linear scan.

## Proof

First, (1)--(2) include all consequences of the arcs: the internal A order
extends `A_p<B_q` to every `A_i` with `i<=p`, and the internal B order
extends it to every `B_j` with `j>=q`. Conversely, (2) puts every such
pair in the required order. For a fixed A token, exactly `i` B tokens
physically precede it, and exactly `x_i` B tokens precede it in rank
order. Their predecessor sets are prefixes of the B list, so the number
of inverted A/B pairs involving it is `|x_i-i|`. This proves (3).

If `a=b+1`, the unrestricted maximum is `A_*=B_*`, and `x=0` remains
legal. Thus `K=A_*`. Since `F>=0` and `I(U)` is an unrestricted legal
two-list merge, both equalities in (5) follow immediately.

It remains to prove the equal-list case `a=b=m`. Put
`A_*=m(m-1)/2` and `B_*=A_*+m`.

**Diagonal barrier lemma.** If a merge has `x_t<=t` for any
`0<=t<m`, then `I(x)<=A_*`.

Indeed, it obeys the single additional arc `A_t<B_t`. The independently
proved one-cross-arc formula gives

\[
 I(x)\le\max\{A_*,B_*-(t+1)(m-t)\}=A_*,
 \quad (t+1)(m-t)=m+t(m-t-1)\ge m.                    \tag{6}
\]

This applies to a candidate merge even when the actual history has many
more arcs: dropping those other constraints only enlarges the compatible
set. The single-arc proof, with exact gate accounting, is in
`scratch-agent-single-crossarc-hole-potential-61.md`, section 1.

Now any feasible `x` either meets this barrier, and has value at most
`A_*`, or satisfies `x_i>=i+1` for every index. In the latter case

\[
 I(x)=\sum_i(x_i-i)\le\sum_i(U_i-i)=I(U),              \tag{7}
\]

because `U>=x` is also strictly above the diagonal. Together with the
feasibility of `0` and `U`, this proves the second equality in (5).

To obtain the area formula, there are two cases. If some `U_t<=t`,
the barrier lemma gives `I(U)<=A_*`. Monotonicity of the caps also gives

\[
 F\ge\sum_{i=0}^{t}(m-U_i)
   \ge(t+1)(m-t)\ge m,
\]

so `B_*-F<=A_*` as well. If every `U_i>=i+1`, then

\[
 I(U)=\sum_i(U_i-i)
      =m^2-F-A_*=B_*-F.
\]

This proves (5) in all cases. The proof uses neither an exponential
enumeration of polytope vertices nor an exact Bellman restatement.

When the priced B branch strictly beats the A baseline, necessarily
`F<m` and every cap is strictly above the diagonal. In that regime all
forced cross pairs were inversions in the all-B-first order, so the cap
merge removes exactly `F` of them. Outside that regime `B_*-F` is only an
algebraic branch value: some forced cross pairs can lie on the other side
of the physical diagonal, and `I(U)` need not equal `B_*-F`. The baseline
dominates in precisely the case needed to keep (5) exact.

## Why summing individual rectangle prices is wrong

Take `m=5` with arcs `A0<B2` and `A1<B3`. The caps are
`U=(2,3,5,5,5)`, and `F=3+2=5`. Thus the exact value is

\[
 K=\max\{10,15-5\}=10.
\]

The two individual rectangle areas are 3 and 4, but their overlap has
area 2. Adding the areas would price 7 instead of 5. An example where
this changes the predicted exact answer is `m=6`, with arcs `A0<B4`
and `A1<B5`: their rectangle areas are 2 and 2, their union area is 3,
and (5) gives `max(15,21-3)=18`, whereas summing prices gives 17.

## The natural physical interleaving is essential

For arbitrary two-list physical words, let `p_i` count the physical B
predecessors of `A_i`. The objective becomes `sum_i|x_i-p_i|`, and the
same cap representation remains correct. The two-endpoint theorem and
even the proposed single `0`-to-`U` gate theorem can fail.

Use `a=3,b=100`, physical predecessor counts `p=(0,0,100)`, and
`U=(10,99,100)`. The physical word is `A0,A1,B0,...,B99,A2`; the caps
can be imposed by the same-orientation arcs `A0<B10,A1<B99`.
The legal plateau `x=(10,10,10)` has value 110. The four gate candidates
`U`, `(0,99,100)`, `(0,0,100)`, and `0` have respective values
109, 99, 0, and 100. Hence no candidate from that gate family is optimal.
The independent integer DP below confirms that 110 is the full optimum;
the strict separation already suffices to disprove the gate assertion.

## A reachable bidirectional corridor defeats both endpoints

The two-endpoint theorem also fails for actual Shellsort histories as
soon as both orientations of cross arcs are permitted. The following is
an actual standard linear-insertion trace, not merely an abstract poset.

Use `D=8`, completed gaps `(3,2)`, original token labels `0,...,7`, and
input values

\[
 (0,1,3,6,2,5,7,4).
\]

Gap 3 performs no moves. Gap 2 leaves token order

\[
 \pi=(0,1,4,7,2,5,6,3),\qquad
 \text{values}(\pi)=(0,1,2,4,3,5,7,6).
\]

Record every comparison, including each successful stopping comparison.
The observed directed comparison arcs, from smaller to larger token, are

```
(0,2), (0,3), (0,4), (1,3), (1,4), (1,5), (1,7),
(2,5), (2,6), (3,6), (4,2), (4,7), (5,3), (7,3), (7,5).
```

The two physical parity chains are
`A=(0,4,2,6)` and `B=(1,7,5,3)`. Define lower caps by
`L_i=max({j+1:B_j<A_i is forced} union {0})`, and upper caps by
`U_i=min({j:A_i<B_j is forced} union {4})`. The transitive closure gives

\[
 L=(0,1,1,4),\qquad U=(1,1,2,4).
\]

Both are legal merges, and `I(L)=I(U)=2`. The legal intermediate merge

\[
 x=(1,1,1,4),\qquad
 \text{rank word}=(1,0,4,2,7,5,3,6)
\]

has inversion count 3. Relative to the current physical order it reverses
exactly the three disjoint adjacent pairs at physical edges 0, 3, and 6.
Edges 0 and 3 are optional, edge 6 is forced reversed, and all remaining
adjacent edges are forced forward. The existing exact `<2,3>` path-matching
theorem therefore also gives the upper bound 3.

As an independent check, enumerate all `8!` total orders and retain those
satisfying the recorded arcs. Exactly four remain, with inversion counts
`1,2,2,3`. Thus the actual compatible maximum is 3, strictly larger than
both corridor endpoint values. This result does not rely on claiming the
abstract D6 corridor counterexample is reachable.

## Verification

`verify_agent_sameorientation_crossarcs_61.py` independently optimizes
(3) over (2) with integer dynamic programming. It exhausts all monotone
cap vectors through equal size 10 and checks unequal lists as well,
checks additional deterministic random caps, and verifies the arbitrary
physical-word counterexample. It also replays the D8 standard-insertion
trace, computes its actual closure and corridor, and enumerates all `8!`
assignments to verify the reachable bidirectional counterexample. No
optimizer is used. The proof above establishes the size-independent
same-orientation theorem.

The run passed 729,143 exhaustive cap vectors for `1<=b<=10`, both
`a=b` and `a=b+1`, plus 8,000 deterministic random cap vectors at
`b=16,32,64,100`. For the arbitrary physical counterexample the independent
DP also returned exact value 110, so the displayed plateau is optimal.

These are source inversion maxima in auxiliary rank revelation. The
result does not cover B-to-A arcs, arbitrary selected tails, the joint
inversion/Hamming objective, or sums of costs across actual passes.
