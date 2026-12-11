# Token-history potential and a composable, potential-augmented cycle dual

Research note, 2026-10-10. Read against main scratch §§101, 105, 106, 109,
110 and the rectangle telescope §92. This note does **not** claim an optimal
asymptotic Shellsort bound. It supplies a new state potential lemma, a finite
LP/dual interface, and an exact certificate that pays the §110 rebirth orbit.
The shared main text is unchanged.

## 1. A polynomial state potential that survives temporal rebirth

Let `pi` list the current tokens in physical position order. Let `P` be the
transitively closed, acyclic token order already forced by history. Write

\[
 F(\pi,P)=\#\{i<j:P\text{ contains }\pi_i\to\pi_j\},
 \qquad
 \Psi(\pi,P)=\binom D2-F(\pi,P).
 \tag{A1}
\]

Equivalently, `Psi` counts every incomparable token pair once, plus every
comparable pair whose physical order disagrees with `P` once. It is an
optimistic upper bound on the ordinary inversion count of any actual rank
assignment extending `P`. Importantly, a previously compared pair can still
contribute one: known order does not mean permanently correct physical order.

**Lemma A (history-correct-pair potential).** Along any actual compare-exchange
orbit, add the observed smaller-to-larger arc and take transitive closure at
each comparison. A no-swap comparison cannot increase `Psi`. A swap reduces
`Psi` by at least one. Consequently, from any reachable checkpoint,

\[
 \boxed{\text{all remaining swaps}\le\Psi(\pi,P).}
 \tag{A2}
\]

The bound holds for any future gap schedule and any stopping time, and thus
also for the actual state returned by a pass-atomic transition. It does not
need a final gap 1.

**Strict proof.** First, adjoining compatible arcs and taking transitive
closure can only increase `F` at an unchanged physical word. This proves
the no-swap assertion and permits us to prove the swap assertion after
adjoining its observed order arc.

Suppose positions `i<j` contain `a,b`, and the inversion swap knows `b -> a`.
Use the same closed order `Q` just before and just after this swap. The pair
`{a,b}` gains one correctly positioned known pair. Only tokens `c` at positions
`i<k<j` can change any other pair's physical order. Their possible losses of
correctly positioned known pairs admit the following injection into gains:

* A loss of the correct pair `a -> c` is accompanied by the gain of `b -> c`,
  because `b -> a -> c` implies `b -> c` in `Q`.
* A loss of the correct pair `c -> b` is accompanied by the gain of `c -> a`,
  because `c -> b -> a` implies `c -> a` in `Q`.

Both types cannot occur for the same `c`, since they would produce a cycle.
Different `c` give different token pairs; the two types give different pairs;
none equals `{a,b}`. Thus every loss is canceled by a distinct gain, and
`{a,b}` gives an additional gain of one. Therefore

\[
 F(\pi^{\rm swap},Q)\ge F(\pi,Q)+1.
\]

Combining this with `F(pi,Q)>=F(pi,P)` proves the lemma. Telescoping proves
(A2) since `Psi>=0`.

This explicitly permits rebirth. If a known correctly positioned pair becomes
inverted, its loss of correctness is paid by a different known pair becoming
correct through the injection. A rule that charges only newly added history
arcs would not have this property.

At an empty-history entrance, (A2) gives only `binom(D,2)`. Its usefulness is
as a **composable terminal potential**: a prefix certificate may pay a little
cost and force a much smaller future `Psi`. This is not an exponential Bellman
recurrence, and `Psi` is computable from one transitive closure in polynomial
time.

## 2. A potential-augmented cycle LP with pair marginals

Fix a next gap `h` and its residue chains `C`. As in §106, a local choice
`sigma` specifies its output increasing token order, its inversion reward
`w(C,sigma)`, and all order arcs `A(C,sigma)`. Retain the original choice
variables `x(C,sigma)` and cycle inequalities (106.3)--(106.5). **Directed
2-cycles are included.** A cycle arc already in `P` is fixed, excluded from
`E_var`, and not counted in `k`; the opposite arc remains variable.

For each unordered pair of different chains `{C,E}`, introduce a nonnegative
joint-choice variable `y(C,E,sigma,tau)` with marginal constraints

\[
 \sum_\tau y_{CE,\sigma\tau}=x_{C,\sigma},\qquad
 \sum_\sigma y_{CE,\sigma\tau}=x_{E,\tau}.
 \tag{A3}
\]

A joint choice for which

\[
 Q_{CE,\sigma\tau}
 =\operatorname{TC}(P\cup A(C,\sigma)\cup A(E,\tau))
 \tag{A4}
\]

is cyclic is excluded (`y=0`). For each allowed joint choice, its two chosen
orders uniquely determine the output positions of the tokens in `C` and `E`.
Define

\[
 b_{CE,\sigma\tau}
 :=\sum_{a\in C,\ d\in E}
 \mathbf 1\{Q_{CE,\sigma\tau}\text{ does not force the physical-output}
 \text{ earlier token }\to\text{ later token}\}.
 \tag{A5}
\]

Here (A4) uses all vertices and all history arcs `P`, even vertices outside
`C union E`; only the *new choices* are restricted to these two chains.
Using `P union A(C) union A(E)` without transitive closure would be a weaker
but still valid coefficient. The closure is essential for the example below.

Let `U_h(pi,P)` be the LP maximum of

\[
 \sum_{C,\sigma}w(C,\sigma)x_{C,\sigma}
 +\sum_{\{C,E\},\sigma,\tau}b_{CE,\sigma\tau}y_{CE,\sigma\tau}
 \tag{A6}
\]

subject to (A3), normalizations, nonnegativity, the excluded local joints, and
any chosen family of valid §106 cycle inequalities.

**Lemma B (one-pass plus all-future certificate).**

\[
 \boxed{\text{next-pass swaps + every later swap}\le U_h(\pi,P).}
 \tag{A7}
\]

**Proof.** A real atomic transition gives integral `x` and corresponding
integral `y`, satisfying every listed constraint. Each within-chain pair is
correctly positioned and known after the pass, so contributes zero to
`Psi(pi',P')`. For a cross-chain pair, the full postpass order `P'` contains
the relevant two-chain closure (A4). Thus its `Psi` contribution is at most
the corresponding summand in (A5). Summing all pairs yields

\[
 w+\Psi(\pi',P')\le \text{its integral value in (A6)}\le U_h(\pi,P).
\]

Apply Lemma A to the later suffix. This proves (A7). The factor relaxation
may admit incompatible fractional local joints; this only weakens its upper
bound, and does not compromise validity.

For bounded chain length `L`, this construction has at most `L!` choices per
chain and `O(h^2 (L!)^2)` pair-factor entries. A chosen sparse cycle family
gives a finite, explicitly checkable relaxation. No enumeration of all full
pass routings or suffix states is needed. Constructing all pairs can still be
too large for an asymptotic proof, and unbounded `L` retains factorial growth.

For completeness, an explicit dual certificate consists of free `alpha_C`,
free endpoint marginal prices `beta_{C,E,sigma}`, and nonnegative cycle
weights `lambda_Z`, satisfying

\[
 \alpha_C-\sum_{E\ne C}\beta_{C,E,\sigma}
 +\sum_Z a_{Z,C,\sigma}\lambda_Z\ge w(C,\sigma),
 \tag{A8}
\]

and, for every allowed joint entry,

\[
 \beta_{C,E,\sigma}+\beta_{E,C,\tau}\ge b_{CE,\sigma\tau}.
 \tag{A9}
\]

Then its certified bound is

\[
 \sum_C\alpha_C+\sum_Z(k_Z-1)\lambda_Z.
 \tag{A10}
\]

To verify (A10), multiply each marginal equality
`sum_tau y(C,E,sigma,tau)-x(C,sigma)=0` by its free `beta`, each chain
normalization by `alpha`, and each cycle inequality by `lambda>=0`; (A8)
and (A9) dominate every coefficient of (A6). This checks the sign convention
and requires no trust in an optimizer. A zero-weight cycle family is allowed;
two-chain closure factors then supply a distinct form of orientation coupling.

## 3. Exact D=4 certificate, including a fixed-arc rebirth

Consider `(h0,h1,h2)=(3,2,1)`. Initial token names are physical positions
`0,1,2,3`. Let `s0` be the swap bit at gap 3. After that comparator:

* `s0=0`: `pi=(0,1,2,3)`, `P={0 -> 3}`;
* `s0=1`: `pi=(3,1,2,0)`, `P={3 -> 0}`.

In both states `Psi=5`. At gap 2 there are exactly two two-token chains,
physical sets `{0,2}` and `{1,3}`. Label each local choice by its swap bit
`s,t in {0,1}`. Their rewards are `w0(s)=s`, `w1(t)=t`. All four joint choices
are acyclic for either `s0`. Direct transitive closure gives

\[
 b_{01,s t}=\Psi(\pi',P')=3-s-t.
 \tag{A11}
\]

Thus (A6) is identically 3 on all feasible pair marginals: the two rewards
cancel `-s-t` using (A3), and `sum y=1`. A fully numerical dual certificate is

\[
 \alpha_0=3,\quad\alpha_1=0,\quad
 \beta_{0,1,s}=3-s,\quad\beta_{1,0,t}=-t,
 \quad\lambda_Z=0.
 \tag{A12}
\]

Both (A8) and (A9) are equalities. Hence, for **either** first comparison
outcome, gap 2 and the entire future suffix cost at most 3. The first pass
costs at most 1, so the whole schedule costs at most 4. The input ranks
`(2,3,0,1)` realizes 4, proving exactness.

This also gives a row certificate for every first-two-pass routing:

| s0 s t | output token word | prefix cost | Psi after two passes | cost + Psi |
|---|---|---:|---:|---:|
| 000 | 0,1,2,3 | 0 | 3 | 3 |
| 001 | 0,3,2,1 | 1 | 2 | 3 |
| 010 | 2,1,0,3 | 1 | 2 | 3 |
| 011 | 2,3,0,1 | 2 | 1 | 3 |
| 100 | 3,1,2,0 | 1 | 3 | 4 |
| 101 | 3,0,2,1 | 2 | 2 | 4 |
| 110 | 2,1,3,0 | 2 | 2 | 4 |
| 111 | 2,0,3,1 | 3 | 1 | 4 |

The static independent pass maxima are `1+2+2=5`; (A12) certifies the strict
composable improvement to 4. It is a constant-size local LP dual, rather than
the exponential exact suffix recurrence.

In row `111`, history is the total order `2 -> 3 -> 0 -> 1`, and the physical
word is `(2,0,3,1)`. Its sole inversion is the token pair `{3,0}`. That pair
was swapped at gap 3 and has been reborn by gap 2. The selected smaller-to-
larger arc `3 -> 0` is **already fixed in P**, and its next-pass reward is
still one. It must not be erased from `w` merely because it is absent from
the variable cycle coverage.

The final-pass §106 dual is also explicit. Set `alpha=1`; for each of the six
fixed comparable token pairs, give weight 5 to the directed 2-cycle made of
its fixed arc and its variable reverse arc. Each cycle has `k=1`, hence dual
objective contribution `(k-1)*5=0`. The unique compatible total order has
reward 1 and no variable reverse arcs. Every other total order reverses at
least one fixed pair, so its dual coverage is at least `1+5=6`, dominating
its reward (at most 6). Therefore this original cycle dual also certifies 1,
while correctly retaining the fixed-arc rebirth reward.

## 4. Verification and limits

`verify_agent_cycle_dual_61.py` independently checks:

1. Every swap of every permutation for every rank-consistent transitive
   closure for D=2,3,4 (2,7,40 distinct closures). Relabeling a topological
   order covers every token DAG up to isomorphism.
2. All 24 real insertion-Shellsort orbits for `(3,2,1)`, including no-swap
   history updates, and exact maximum 4.
3. The eight rows, both two-chain factor tables, and every numerical dual
   inequality in (A12).

The checks pass with Python 3.13.4. The proof of Lemma A is size-independent;
the finite checks are diagnostics and not its logical justification.

No near-linear conclusion follows. `Psi(empty history)=Theta(D^2)` and the
present pair-factor LP has not been shown to force `O(D log D)` or another
improved asymptotic entrance budget for a useful gap family. In particular,
the §105 large-gap forest saturation remains untouched; no uniform early-
pass deficit is asserted. The next genuine gate is a family of (A8)--(A9)
certificates whose total objective after a cheap prefix is near-linear, or
a stronger potential that preserves Lemma A's loss-to-gain transport while
counting fewer unresolved pairs. Arithmetic rectangle cycles from §109 can
be inserted as nonzero lambda weights, but their multiscale amortization has
not been established here.

## 5. Exact uniform history inventory: the weighted semigroup holes gate

Follow-up audit, 2026-10-10. The following sharpens the interpretation of
Lemma A: its uniform terminal inventory is exactly a static arithmetic
quantity. It does **not** furnish an independent uniform-history escape
from the weighted-holes gate.

Let `Q=(h_0,...,h_{k-1})` be a completed standard Shellsort prefix on `D`
distinct keys. Let `S=<h_0,...,h_{k-1}>` contain zero, and define

\[
 H_D(S)=\sum_{\substack{1\le d<D\\d\notin S}}(D-d).
 \tag{A13}
\]

Here `P` is the transitive closure of **all observed rank comparisons** in
the actual algorithm, including terminal no-swap comparisons. No additional
cross-chain diagnostics or oracle rank revelations are appended.

**Theorem C (exact uniform inventory).** For every actual completed-prefix
state `(pi,P)` and every `i<j` with `j-i in S`,

\[
 P\text{ forces }\pi_i\to\pi_j.
 \tag{A14}
\]

Consequently,

\[
 \boxed{\sup_{\text{distinct-key inputs}}\Psi(\pi,P)=H_D(S).}
 \tag{A15}
\]

**Proof of forcing.** A linear extension of `P` can be used to assign distinct
keys to the initial token names. It reproduces the complete observed
comparison trace. This follows inductively: each previously executed
comparison has the same two tokens and strict order, so produces the same
Boolean outcome, data-dependent loop branch, and token routing. Thus the
same completed-prefix output token word `pi` occurs for every such extension.
This argument applies to adaptive insertion; it does not require an
oblivious network.

Gap-order preservation guarantees that every output of this prefix is
sorted for every gap in `Q`. Along a path of positive generator steps it is
therefore also increasing between positions whose difference belongs to
`S`. If `pi_i -> pi_j` were not in the closed order `P`, adding the opposite
arc would leave the DAG acyclic, hence some linear extension would place
`pi_j` below `pi_i`. Running that assignment would reproduce `pi` while
violating the required increasing output relation. Contradiction. This
proves (A14).

There are exactly `D-d` physical position pairs at distance `d`. Therefore
(A14) removes all non-hole pairs from the inventory in (A1), giving
`Psi<=H_D(S)`.

**Proof of the equality witness.** Use the globally sorted input with token
`i` of rank `i`. Standard linear insertion makes no moves. At gap `h`, each
outer insertion compares only positions `(i-h,i)` and terminates; hence its
observed history adds exactly the generator edges

\[
 i\to i+h\quad(0\le i<D-h).
 \tag{A16}
\]

The closure of these edges is exactly the position semigroup order

\[
 R_S=\{i\to j:0\le i<j<D,\ j-i\in S\}.
\]

One inclusion is by summing edge lengths. For the other, express a positive
`j-i in S` as a sum of prefix gaps; the corresponding successive partial
sums all lie between `i` and `j`, so give a valid finite path inside the
array. Thus sorted input has `pi=(0,...,D-1)`, `P=R_S`, and exactly `H_D(S)`
unresolved physical pairs. This proves the lower bound in (A15).

**Standard shift-based insertion.** An implementation with a held temporary
key and rightward shifts has the same token-comparison trace as the adjacent-
swap presentation: view the temporary key at the moving insertion hole.
Each successful comparison shifts its predecessor right and advances the
key one chain step left; the terminal failed comparison fixes the same
order. A rank-consistent relabeling therefore reproduces the same shifts,
hole positions, and final token word. The proof above applies to the real
comparison history without inventing skipped comparisons.

**Fixed adjacent insertion network.** Unconditionally executing all adjacent
chain comparisons in an outer insertion, even after the usual first
no-swap result, gives the fixed comparator network used in §101. It has
the same output and, more strongly, the same final history **transitive
closure** as adaptive insertion for every distinct-key input. At the first
no-swap, the key has reached its insertion position; all remaining fixed
comparators lie in the earlier, unchanged sorted prefix. Those prefix
relations have already been forced by the histories of the earlier outer
insertions. One way to prove this last assertion is the same linear-
extension forcing argument applied to that completed insertion prefix.
Each extra comparison is consequently no-swap and its observed arc is
already in the adaptive history closure. Induct over outer insertions and
over gaps. Thus the extra comparisons do not alter the order inventory,
although they do increase the actual comparison count of the fixed network.

In particular, sorted input in the fixed network merely repeats some of
(A16), so its inventory remains exactly `H_D(S)`. More general full-chain
sorting networks also satisfy the uniform equality if every comparator
operates inside the current gap's residue chain: on globally sorted input,
every token remains in its residue chain during that pass, so every recorded
arc connects initial token positions at a multiple of that gap. Their
history is contained in `R_S`; correctness supplies the reverse inclusion
by (A14). Arbitrary extra **cross-chain** diagnostics are outside this
equality statement: they can reveal additional relations even on sorted
input. The universal upper bound still holds for such augmented history.

**Effect on the proposed research gate.** For a deterministic completed
prefix `Q`, the condition

\[
 \Psi(\pi,P)=O(D\log D)\text{ for every input}
\]

is equivalent to `H_D(<Q>)=O(D log D)`. The history terminal alone is therefore
not a softer condition. It retains a useful pointwise and composable role:
the input attaining maximum `Psi` is sorted and pays zero prefix moves,
whereas high-cost inputs may have much smaller remaining inventory. A
joint certificate for `prefix cost + Psi` can exploit this correlation;
separately maximizing the prefix cost and the final inventory loses it.
The pair-marginal dual of Lemma B is an interface for that joint question,
not a proof that useful asymptotic certificates exist.

The parent verifier independently checked the uniform equality through
`D=6`, across 63 descending gap-subset prefixes, 25,181 actual inputs and
251,084 forced semigroup arcs. As an additional check, an inline audit
compared adaptive insertion against unconditional adjacent insertion for
all descending gap-subset words and all input permutations through `D=5`
(2,141 cases): both final token words and history transitive closures agreed.
No new verifier script was added for this follow-up.
