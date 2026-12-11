# Complete coset adversarial orbits: band traffic persists, then cleans up

This independent experiment continues the fixed-prefix far-birth diagnostic through the **entire prescribed word**. It records successful moves and positive net home-cut birth traffic on the same numerical orbit at every pass. The observations below are finite diagnostics. No worst-input upper, asymptotic lower, fitted growth law or circulation theorem is inferred.

All frozen notes, phase audits, constructors and verifiers are read-only. The new executable is `scratch_agent_coset_full_birth_orbit_61.cpp`; its new verifiers are `verify_agent_coset_full_birth_orbit_61.py` and `verify_agent_coset_full_birth_sweep_61.py`.

## 1. Complete execution of the four original numerical inputs

Reuse the complete 1695-gap word and four source hashes from the earlier N=524288, q=65393, K=7 diagnostic. All 394 earlier passes remain inert, and the designated target insertion still makes seven exchanges. Continue through every smaller scheduled gap, ending at identity.

At each paid pass the runner independently reconstructs rank positions and records

\[
W,\quad\Delta F,\quad\beta,\quad\beta^{\rm near},\quad\beta^{\rm far},\quad T.
\]

It checks the exact endpoint identity \(q(W+T)=\Delta F+2\beta\), \(0\le T\le W\), the nonnegative near/far split and the universal near-capacity bound. The Python verifier additionally sums the integer data with exact rational denominators and checks the whole-word ledger and \(\sum\beta^{\rm near}/q\le2B\).

The common budget is B=785668421. Complete-orbit results are:

| topological priority mode | full-word W | W/B | full normalized far traffic | far/B |
|---:|---:|---:|---:|---:|
| 0, smallest position | 51,468,207 | 0.065509 | 1,067,152.841332 | 0.001358 |
| 1, largest position | 126,776,736 | 0.161362 | 19,276,300.202089 | 0.024535 |
| 2, increasing residue priority | 133,930,040 | 0.170466 | 19,723,254.803350 | 0.025104 |
| 3, decreasing residue priority | 199,367,356 | 0.253755 | 41,640,269.394972 | 0.053000 |

These are now **full-word** far/B ratios, unlike the previous target-only table. All four source hashes exactly match that earlier experiment. The word has AL3 and quasiuniform phases; the additional weighted spectral selection is not assumed.

## 2. Band concentration on the strongest original source

For mode 3, all 128 paid passes in the numerical band [32768,65536) have positive far birth. The band contributes

\[
W_{65536}=121041344,\qquad
\sum_{\rm band}\beta^{\rm far}/q=41473599.587.
\]

That is 99.5997% of the full-orbit normalized far traffic. The far traffic is therefore not merely a single exceptional target event: it persists through the full band on one fixed rank assignment and one actual trajectory.

The next band [16384,32768) contributes W=3833512 and normalized far=166659.290. Its first two paid gaps, 32767 and 32702, contribute 95.3396% of that next band's far traffic. The actual home footrule is 37619975252 after the coset band and 2598130310 after the next band.

Here is the complete band summary for this source; zero-prefix bands are grouped only in the display, while every actual pass is present in the audit:

| numerical band upper endpoint M | actual moves | normalized far traffic |
|---:|---:|---:|
| 524288, 262144, 131072 | 0 | 0 |
| 65536 | 121,041,344 | 41,473,599.587 |
| 32768 | 3,833,512 | 166,659.290 |
| 16384 | 4,504,544 | 0 |
| 8192 | 6,428,733 | 0 |
| 4096 | 6,833,907 | 0.005 |
| 2048 | 7,795,497 | 0 |
| 1024 | 9,248,587 | 0 |
| 512 | 13,311,767 | 8.286 |
| 256 | 12,224,819 | 2.227 |
| 128 | 7,001,777 | 0 |
| 64 | 3,553,396 | 0 |
| 32 | 1,786,444 | 0 |
| 16 | 983,747 | 0 |
| 8 | 427,071 | 0 |
| 4 | 299,492 | 0 |
| 2 | 92,719 | 0 |

The later large move counts predominantly use near traffic already covered by the universal budget lemma. This is a concrete rapid-cleanup pattern, not a proof that every source or every valid phase choice cleans up this way.

Modes 0,1,2 likewise concentrate 96.3817%, 99.7063%, 98.4821% of their total far traffic in the same coset band. The small residual traffic below it is recorded, rather than rounded away in the ledger.

## 3. Source, length and target-band sweep

Six additional complete orbits use decreasing residue priority. Four reuse the already validated word, truncating gaps at the new array length where necessary. In those rows, d is the priority/congruence parameter and K=d/2-1; the original phase points remain the d=16 selection, also congruent to 1 modulo 4 and 8. Thus these four cases vary the source and physical length, not the old random phase experiment.

The two remaining cases create new central-coset phases at smaller target scales, reuse all valid old lower data, and validate only the five newly generated phase sets. The complete words still have every required anchor and baseline gap.

| array N | target-band M | priority/congruence d | forced K | target q | W/B | full far/B | main-band fraction of far |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 131072 | 65536 | 4 | 1 | 65393 | 0.138234 | 0.000328 | 100% |
| 262144 | 65536 | 8 | 3 | 65393 | 0.194399 | 0.014523 | 99.8978% |
| 524288 | 65536 | 4 | 1 | 65393 | 0.072186 | 0.000068 | 100% |
| 524288 | 65536 | 8 | 3 | 65393 | 0.144509 | 0.015245 | 99.9537% |
| 16384 | 4096 | 8 | 3 | 4089 | 0.255053 | 0.028910 | 99.8489% |
| 131072 | 16384 | 16 | 7 | 16353 | 0.296546 | 0.067874 | 99.8458% |

The two newly selected words have budgets 13838696 and 162092007 respectively. Every designated forced-chain insertion has exactly K exchanges and every earlier actual pass is inert, as verified by the runner. Across these six cases the main band has 128 paid passes, with 127 or 128 having positive far traffic.

This sweep reproduces within-band persistence and subsequent cleanup at more than one physical scale. Its finite W/B and far/B values remain below one. They do not prove a uniform bound or establish an asymptotic rate.

## 4. Reproducibility and open analytic step

Run:

```
C:\Python313\python.exe verify_agent_coset_full_birth_orbit_61.py
C:\Python313\python.exe verify_agent_coset_full_birth_sweep_61.py
```

The first script reuses the saved complete word and source data without repeating any modulus checks. The sweep reuses old phase data and checks exactly five new central-coset phases, totaling 38907 new AL3 moduli. All 10 complete orbits end at identity. There are 15640 prescribed passes and 11345 paid-pass exact ledger rows in the two new audits. Source hashes, complete words, per-pass integer ledgers and per-band summaries are saved.

The analytic resource problem is now visible on actual trajectories: many paid passes can keep regenerating far transport in one coset band, while a small part of the next band's chronology removes almost all remaining far traffic. A proof would need to charge this circulation to the band's available rank traffic or show that old-prefix constraints force cleanup before such circulation can repeat expensively across many bands. Neither statement is proved by this diagnostic. The rank-LCA packet recurrence being developed separately is a possible interface for that missing argument.
