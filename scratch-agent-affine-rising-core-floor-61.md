# A lattice obstruction to the proposed trimmed rising-core slope floor

This independent note does not change the frozen trimmed-core contraction note.
It separates a proved local-interface counterexample from exact finite source-orbit
diagnostics. Neither result is a lower bound for the full registered sorting word.

For a minimal weak rising arm, remove its first and last edges. For the remaining
gradients `g`, write

\[
D_{\rm rise,core}(v;q)=
\max_{I\text{ a contiguous block of }g}
\left(\frac q2 |I|-\sum_{j\in I}g_j\right)_+.
\]

The hoped-for bound `D = O(d Delta)` cannot follow solely from reflected
unimodality, retained positive and negative sortedness, and small falling-core
slack. Interior lattice plateaus survive trimming.

## Exact local counterfamily

Fix `d=16`, `q=32s-1 >= 63`, `p=q+2`, and `Q=2q+1`. Let

\[
H=(-9,-10,-6,-2,2,6,10,9,7,5,3,1,-1,-3,-5,-7),
\quad t=(q+1)/2,
\]
\[
v_a=tH_a+\epsilon_a,
\qquad
\epsilon_a=\begin{cases}7-2a,&0\le a<8,\\0,&8\le a<16.\end{cases}
\]

The vector sums to zero and satisfies `v_(7-a)=-v_a`, with indices modulo 16.
Since `t` is divisible by 16, the affine residues `a+v_a` are
`7-a` for `a<8` and `a` for `a>=8`. They form a permutation of all residues.
Consequently `n -> n+v_(n mod 16)` is an integer affine bijection.

The minimal rising arm has five edges, all of gradient `2q`. The minimal falling
arm has eleven edges, with gradients

\[
\left[-\frac{q+5}{2},\;-q+6,\;
\underbrace{-q-1,\ldots,-q-1}_{7\text{ entries}},\;
-q+6,\;-\frac{q+5}{2}\right].
\]

Thus the input is strictly `+p` sorted and strictly `-Q` sorted. Its falling
trimmed core slack at `p` is

\[
C(v;p)=2\cdot8+7\cdot1=23<16\cdot2=d(p-q).
\]

The exact negative-residue `q` sort produces

\[
w=\left[-2q,-\frac{3q+5}{2},-\frac{q+7}{2},0,0,
\frac{q+7}{2},\frac{3q+5}{2},2q,2q,
\frac{5(q+1)}2,\frac{3(q+1)}2,\frac{q+1}2,
-\frac{q+1}2,-\frac{3(q+1)}2,-\frac{5(q+1)}2,-2q\right].
\]

For a direct exact-selector certificate, take phase lifts
`y_j=v_(-j)+qj`, `j=0,...,15`, with period `16q`. The increasing residue order is

\[
(3,4,5,6,7,15,14,0,8,13,12,1,9,11,10,2).
\]

The sum of the lift quotients is `-3`. The conserved-sum canonical lift therefore
starts at residue-order position 13, placing its last three residues one period
lower and its first thirteen residues at their displayed residues. Subtracting
`qj` yields exactly `w`. All residue comparisons are strict for `q>=63`; there is
no selector tie. The plateaus are equal output offsets, not equal affine keys.

The minimal rising arm of `w` begins at index 14 and ends at index 9. After its
two shoulder edges are removed, its nine core gradients are

\[
\left[0,\frac{q-5}{2},q-1,\frac{q+7}{2},0,
\frac{q+7}{2},q-1,\frac{q-5}{2},0\right].
\]

The first two edges have total gradient `(q-5)/2` and hence deficit `(q+5)/2`.
Scanning the exact doubled prefix increments `2g_j-q` shows this is the maximal
block deficit. In particular,

\[
D_{\rm rise,core}(w;q)=\frac{q+5}{2},
\qquad
\frac{D_{\rm rise,core}}{d(p-q)}=\frac{q+5}{64}\longrightarrow\infty.
\]

The central zero gradient, between indices 3 and 4, lies strictly inside the
minimal rising arm and independently gives deficit `q/2`. Thus conventions for
the trimmed endpoint shoulders cannot repair the proposed estimate.

This family proves failure of the stated *local* interface estimate. It does not
prove that these exact vectors occur on the registered reflected-source orbit.

## Faithful first-band diagnostics

The independent verifier also follows a single reflected-source trajectory for
each row: start at `m0=2^k`, execute its mandatory negative anchor, execute every
registered midpoint regular pass in the first band, and execute the next
mandatory negative anchor. No profile is replaced along a trajectory. Divisible
anchors are inert. Every ending core satisfies its verified `d Delta_max` cap.

| k | registered first-band passes | D_core/q | D_core/(d Delta_max) |
|---:|---:|---:|---:|
|128|317|1/2|9.90625|
|256|549|1/2|17.15625|
|512|968|1/2|30.25|
|1024|1730|1/2|54.0625|
|2048|3130|1/2|97.8125|
|4096|5714|1/2|178.5625|
|8192|10510|1/2|328.4375|

These are exact rational computations, cross-checked against the closed inversion
formula at the final negative anchor. They strongly identify the lattice issue
on the actual source orbit but remain finite diagnostics, rather than an
asymptotic theorem about that orbit.

The verifier additionally checks 262 members of the static family, including
arbitrary `q=32s-1` and large powers-of-two-minus-one. The generic exact-selector
calculation above supplies the proof for the entire static family.

Artifacts: `verify_agent_affine_rising_core_floor_61.py` and
`scratch-agent-affine-rising-core-floor-audit-61.json`.
