# Far birth traffic on actual fixed-prefix coset inputs

This independent diagnostic uses the frozen coset/quasiuniform/AL3 construction at N=524288. It tests the actual home-transport birth ledger on adversarial topological rank assignments. No frozen verifier, constructor or audit is changed. The results are finite target-stage trajectories, not an asymptotic lower or a full-word far-traffic total.

## 1. Same complete prefix and four fixed numerical inputs

The target is q=65393, with K=7. The four saved high-band phases have d=16 and every regular gap congruent to 1 modulo d; the mandatory records have residues 0 or -1. The forced chain positions 0,q,...,7q are an antichain under all earlier gaps. Add their reverse-order arcs and assign ranks using a topological priority queue.

The four queue priorities are, for available position i:

- mode 0: i, the original smallest-position rule;
- mode 1: -i, largest position first;
- mode 2: (i mod d)N+i;
- mode 3: -(i mod d)N+i.

Each chooses one fixed distinct-rank input before any numerical sorting occurs. Every one of the 394 prescribed earlier complete passes is executed and makes zero moves. The target insertion at endpoint 7q makes exactly seven exchanges in every case.

For mode 0, the source hash and target move count agree exactly with the frozen earlier constructor: hash 129366749557270667 and 28 moves. This cross-check confirms that its far-traffic diagnosis uses the same numerical source.

## 2. Positive far traffic and nonmatching chain transport

The independent C++ diagnostic records before/after rank positions and checks

\[
D=\Delta F+2\beta,\qquad
W=D/q-T,\qquad
0\le T\le W.
\]

It calculates near traffic using the actual wrong-way unit-cut intervals and defines far as beta minus near. Here are target-stage results:

| priority mode | target W | turning credit T | normalized total beta/q | normalized far beta/q |
|---:|---:|---:|---:|---:|
| 0 | 28 | 4 | 15.999816 | 12.155873 |
| 1 | 36,890 | 33,216 | 32,845.127827 | 14,527.183062 |
| 2 | 344,244 | 66,448 | 204,291.023565 | 115,509.951050 |
| 3 | 919,308 | 180,260 | 548,384.850290 | 293,360.154695 |

The original mode-0 source already has strictly positive far traffic:

\[
\begin{aligned}
F_{\rm before}&=10915658420,&F_{\rm after}&=10915658396,\\
D&=2092576=32q,&T&=4,\\
\beta&=1046276,&\beta^{\rm near}&=251367,\\
\beta^{\rm far}&=794909.
\end{aligned}
\]

Thus its footrule depletion is only 24 while the pass makes 28 moves, and far birth is not zero. Its forced chain has consecutive ranks 364767,364766,...,364760 at positions 0,q,...,7q. Their homes lie far from several of these positions, which explains why the transport fragments are different from the endpoint-transposition's purely near births.

The other valid topological orders amplify this effect. Mode 3 has more than N target moves and positive far traffic, despite the whole prefix being inert. This is a concrete counterexample to the literal bound W_stage<=N on this AL3/quasiuniform word. It does not exclude W_stage<=CN for some larger constant, and finite mode comparisons do not prove a growing asymptotic ratio.

## 3. Budget comparison and scope

The diagnostic completes the word below q using the previously verified low jitter phases, one directly checked central-jitter phase at M=32768, the saved high coset phases and every original anchor/baseline record. All phase AL3 conditions are checked; the resulting complete-word mandatory budget is

\[
B=785668421.
\]

The ratios of **target-stage normalized far traffic** to this complete-word budget are, for modes 0 through 3,

\[
1.5472\cdot10^{-8},\quad
1.8490\cdot10^{-5},\quad
1.4702\cdot10^{-4},\quad
3.7339\cdot10^{-4}.
\]

These are not full-word far-traffic ratios: the later passes are not run in this experiment. They do not threaten an O(B) bound, and no rate fitting is performed. The word is an AL3/quasiuniform coset selection; it is not claimed to satisfy the additional single-band or weighted spectral selection conditions.

The finite N=1024 ledger's seven tested sources all had far=0 and T=W. This experiment shows why those observations must not be promoted to a universal matching or zero-far assertion. A source fixed by the entire prescribed prefix can already have a nontrivial far ledger and T<W.

Run `C:\Python313\python.exe verify_agent_coset_far_birth_diagnostic_61.py`. It creates a separate executable from `scratch_agent_coset_far_birth_diagnostic_61.cpp`, rebuilds the full word, checks all phase drift conditions, constructs all four inputs, executes their full earlier prefixes and target pass, verifies the exact ledger, and writes `scratch-agent-coset-far-birth-diagnostic-audit-61.json`. The saved audit includes exact source hashes, forced chain ranks, integer inventories and the full complete-word gap list.
