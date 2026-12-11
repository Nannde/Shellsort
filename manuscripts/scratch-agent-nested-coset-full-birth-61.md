# Nested coset phases preserve actual far traffic across several bands

This is a controlled finite experiment following the complete-orbit diagnostic. Keep the same original numerical inputs, the same target q=65393, the same 394 inert earlier passes, and the same first coset band. Change only the smaller phase sets so that their congruence moduli remain nested. This tests the proposed cause of the earlier rapid cleanup. It does not assert a worst-input asymptotic lower or an O(B) counterexample, and the word is not claimed to satisfy the additional spectral selection.

## 1. Controlled phase change and independent execution

The array length is N=524288. For each dyadic phase M, regular points are selected in central half-cell windows with the following modulus:

| phase upper endpoint M | regular congruence |
|---:|---|
| M>=8192 | g=1 mod 16 |
| 4096 | g=1 mod 8 |
| 2048,1024 | g=1 mod 4 |
| 512 | g=1 mod 2 |
| 256 and the baseline | previously valid full small band |

Every larger nonzero modulus is a multiple of every subsequent smaller modulus. Thus regular generators from higher bands remain congruent to 1 modulo the current smaller modulus; mandatory records remain 0 or -1. The lower phases no longer abruptly destroy the coset character at M=32768.

All phases at M>=65536 are unchanged. Previously checked coset phases at M=32768 and 16384 are reused, as is the checked M=4096 phase. Only four new phase sets are generated and checked: M=8192/d16, M=2048/d4, M=1024/d4, M=512/d2. They require 5884 new AL3 modulus checks in total. Each has exactly r_M points and satisfies the same min/max quasiuniform spacing.

The baseline and all original deterministic triples are retained. The new word has 1695 distinct gaps and budget B=785669722, compared with B=785668421 for the prior word. The difference is only phase values and their sum; no gap-cost monotonicity is assumed.

Execute both saved numerical sources, priority modes 3 and 0, through the entire new word. Their hashes match the original sources exactly:

- mode 3: 10577671703548447619;
- mode 0: 129366749557270667.

The prefix and first target pass also match the original costs and integer birth inventories exactly. Every subsequent paid pass has its endpoint traffic reconstructed and its exact ledger checked; both final states are identity.

## 2. Far traffic now persists across bands

The complete-orbit comparison on the same input is:

| source | smaller phase choice | full W | W/B | full normalized far traffic | far/B |
|---|---|---:|---:|---:|---:|
| mode 3 | prior unconstrained lower jitter | 199,367,356 | 0.253755 | 41,640,269.394972 | 0.053000 |
| mode 3 | nested cosets | 589,830,394 | 0.750736 | 152,031,240.058021 | 0.193505 |
| mode 0 | prior unconstrained lower jitter | 51,468,207 | 0.065509 | 1,067,152.841332 | 0.001358 |
| mode 0 | nested cosets | 163,695,597 | 0.208352 | 34,546,563.634117 | 0.043971 |

For mode 3, full moves increase by a factor 2.95851 and normalized far traffic by 3.65106. For mode 0 the corresponding factors are 3.18052 and 32.37265. These are exact-input finite comparisons, not fitted rates.

Here is the nested mode-3 band ledger:

| band upper endpoint M | d | paid passes | full band moves | normalized far traffic | home footrule after band |
|---:|---:|---:|---:|---:|---:|
| 65536 | 16 | 128 | 121,041,344 | 41,473,599.587 | 37,619,975,252 |
| 32768 | 16 | 129 | 78,144,826 | 22,607,908.208 | 16,885,264,578 |
| 16384 | 16 | 129 | 116,974,068 | 38,013,921.519 | 10,109,395,204 |
| 8192 | 16 | 129 | 105,040,686 | 32,061,060.923 | 4,746,622,288 |
| 4096 | 8 | 129 | 61,271,601 | 11,772,640.743 | 1,265,276,032 |
| 2048 | 4 | 129 | 23,403,128 | 1,853,209.100 | 344,002,560 |
| 1024 | 4 | 129 | 33,113,489 | 3,732,663.849 | 182,886,436 |
| 512 | 2 | 128 | 25,620,913 | 510,578.755 | 64,791,928 |
| 256 | unrestricted baseline | 120 | 12,031,475 | 5,657.374 | 26,752,366 |

Every paid pass in every listed coset band has positive far traffic. The initial three numerical bands above 65536 remain entirely inert. Far traffic then vanishes in all bands at and below M=128, although ordinary moves continue.

For mode 0, far traffic similarly persists across all these coset bands; every one of their 130 or 131 paid passes has positive far traffic. The original first-band inventory is unchanged, but later bands now contribute normalized far traffic 4025949.241, 9802850.747, 12273824.692, 5024914.615, 717714.711, 1454599.884, 215970.752 for M=32768 through 512.

Thus the previous rapid cleanup at the first lower band was not forced merely by descending gaps or a dyadic scale transition. On these same numerical sources, preserving the slow residue structure prevents that cleanup and permits actual far-traffic recurrence across multiple bands. This remains an observation about the recorded trajectories, not a universal structural theorem.

## 3. A strict dense-prefix cleanup lemma

There is an analytic explanation for the final disappearance of far traffic in the small baseline, valid for every input.

Suppose the completed old prefix orders every physical lag at least q+1. At position i, all positions below i-q have smaller ranks and all positions above i+q have larger ranks. Counting those positions yields

\[
\max(0,i-q)\le x_i\le\min(N-1,i+q).
\tag{NC1}
\]

Hence every rank has home displacement at most q. A new complete q-pass preserves all old lag orders, so its poststate also satisfies (NC1).

For any actual net movement, the number of far wrong-way crossings is at most the poststate excess home displacement. In particular,

\[
\boxed{\beta_q^{\rm far}\le
\sum_a\bigl(|p'_a-a|-q\bigr)_+.}
\tag{NC2}
\]

For left motion, the far birth interval is the part of the net interval strictly more than q to the left of home; its length is at most \((a-p'_a-q)_+\). Right motion is symmetric. The bound follows rank by rank and uses no cost or source assumptions.

Combining (NC1) and (NC2) gives \(\beta_q^{\rm far}=0\). A sufficient semigroup condition is that the prefix contains the entire interval of generators q+1,...,2q+1. With m=q+1, the generators m,...,2m-1 generate every integer at least m: write a number as (k-1)m+(m+r) using its quotient and remainder modulo m. The standard preservation of all old sorted orders supplies the required physical-lag orders.

Because the word contains the complete baseline 1,...,255, at each q<=127 its earlier passes include q+1,...,2q+1. Therefore

\[
\boxed{\beta_q^{\rm far}=0\quad\text{for every input at every baseline stage }q\le127.}
\tag{NC3}
\]

This lemma proves the final dense-baseline cleanup, not the intermediate cleanup previously observed at M=32768. It does not pay far recurrence through the larger nested-coset bands.

The separate verifier `verify_agent_dense_prefix_far_cleanup_61.py` exhaustively executes this dense prefix and the target pass on every permutation through N=7, checks all forced long-lag orders and both endpoint displacement caps, and enumerates wrong-way physical cuts directly. Its 34406 actual prefix/target cases execute 152410 completed prefix passes and have zero far cut births. These finite checks supplement (NC1)--(NC3)'s analytic proof; they do not replace it.

## 4. Reproducibility and unresolved scope

Run `C:\Python313\python.exe verify_agent_nested_coset_full_birth_61.py`. It uses the separate full-orbit C++ runner, reads old validated phase data without modifying it, validates only the four new phases, checks the unchanged prefix/source hashes, executes all 1695 passes on each input and verifies the global ledger using exact rational arithmetic.

The audit records 3390 actual prescribed passes and 2571 paid-pass ledgers, complete gap data, phase moduli, source hashes, every integer birth split and every dyadic-band summary. It is saved as `scratch-agent-nested-coset-full-birth-audit-61.json`.

The finite full-word ratios remain below one. These experiments neither prove O(B) on all AL3/quasiuniform words nor disprove it. They do show that a general far-traffic argument cannot assume rapid cleanup whenever the physical scale halves, and that repeatedly compatible residue structure can carry far transport through several bands on one actual input. Additional spectral selection, or a rank-packet circulation bound, remains a substantive extra ingredient.
