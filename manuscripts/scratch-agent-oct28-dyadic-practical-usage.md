# Practical three-gap dyadic Shellsort: implementation and measured limits

2026-10-28. The default implementation now uses THREE random distinct odd
gaps per dyadic scale, all generated before inspecting the input. Every
scale is used down to the final1; the huge analytic threshold is not an
algorithmic fallback to plain insertion. Four gaps remains an option.

The analytic proof is `scratch-agent-oct28-dyadic-practical-small-k-proof.md`.
Its scope is conditional on the stated binary monotonicity/Fourier/footrule
lemmas and the classical large sieve. It is not a formal verification.
Under those premises, the k3 law satisfies

    sup_input E_word TOTAL <= 2^33 N ceil(log2 N)+2^62 N.

For k4 the proved constants are2^32 and2^60. The key practical progress
is k3/4 at ALL scales, not the magnitude of these numerical upper bounds.
The proof's high-scale threshold is2^30, down from the supplied2^70;
below it the entire practical tail is paid using its entry inversion
inventory plus every scan. The algorithm itself has no threshold switch.

## Run it

Generate a word using fresh system randomness:

    python scratch-agent-oct28-dyadic-practical-small-k.py 1048576

Generate a reproducible fixed word and save all gaps/cost metadata:

    python scratch-agent-oct28-dyadic-practical-small-k.py 1048576 --k 3 --seed 281028 --output dyadic3-word.json

Run a modest complete literal demonstration with exact moves/comparisons:

    python scratch-agent-oct28-dyadic-practical-small-k.py 4096 --k 3 --seed 281028 --demo

The generator uses Floyd uniform-subset sampling, O(k) temporary memory
per scale, and arbitrary-precision integer bounds. It never materializes
the interval[h,2h). Gaps are globally strictly decreasing and all<N.
The included sorter is standard complete insertion, with an early exit
on a failed key comparison, and records successful shifts, comparisons,
scans and TOTAL separately.

The theorem's random law is exact uniform sampling. `secrets.randbelow`
is the practical fresh-randomness path; a supplied Python PRNG seed is
for reproducibility. The mathematical Fubini argument establishes that
some fixed support word has uniform-original-INPUT meanTheta(NlogN), but
the generator does NOT efficiently identify or certify that optimal word.
No particular displayed seed is asserted to inherit that theorem.

## Independent audit

    python verify_agent_oct28_dyadic_practical_small_k.py

The saved audit reports PASS for:

* 3,055 exact conditional order-statistic histories and26 good-event populations;
* 13,293 exact rounding checks for the measurable good-history criterion;
* 19 exhaustive Floyd sampler populations;
* 135,156 binary monotonicity checks and8,876 Fourier/residue checks;
* 1,792 same-entry adjacent-odd reference drift checks;
* 23,688 complete ordinary/binary histories;
* 4 huge-integer schedule-generation cases, explicitly not huge array runs.

All certificate constants use fractions, including the original supplied
k700 parameters. The Fourier diagnostic uses floating complex arithmetic
with an explicit tolerance; it is not mistaken for an exact analytic
proof. The theoretical Fourier identity is a retained premise.

The parent independently ran `verify_root_oct28_small_k_acceptance.py`:
80,730 subset histories through population25 and the exact rational
contraction, bad-event and complete-tail accounting passed. This is
additional independent evidence, not peer review or formal verification.

## Reproducible C++ comparison

    g++ -O3 -std=c++17 scratch-agent-oct28-dyadic-practical-benchmark.cpp -o scratch-agent-oct28-dyadic-practical-benchmark.exe
    .\scratch-agent-oct28-dyadic-practical-benchmark.exe
    .\scratch-agent-oct28-dyadic-practical-benchmark.exe --uniform-means

The benchmark runs the SAME standard insertion implementation for dyadic3,
dyadic4, Knuth's3h+1 gaps, and the full Pratt support. Array copying and
gap generation are outside the timing. Every output is checked sorted.
Exact W,C,B are reported separately. Fixed dyadic seeds281028 and281029
are chosen before any input. The uniform-means mode uses16 separately
shuffled original permutations per size, with the SAME originals supplied
to each method. These are pseudorandom samples, not an exhaustive mean.

At N=1,048,576, the completed16-input means were:

| method | passes | mean TOTAL/(N log2 N) | mean seconds |
|---|---:|---:|---:|
|dyadic3, seed281028|54|5.98350|0.12122|
|dyadic3, seed281029|54|6.00574|0.12301|
|dyadic4, seed281028|71|7.53370|0.13951|
|dyadic4, seed281029|71|7.54482|0.13670|
|Knuth3h+1|13|6.50959|0.10569|
|Pratt|142|13.59736|0.22080|

Thus k3 had fewer counted TOTAL operations than these baselines on the
sampled million-element uniform originals, but Knuth was faster in wall
time. It would be false to claim a universal speed win. At N262144,
Knuth also had fewer counted operations (5.36944 versus dyadic3 about5.87).
Reverse, nearly sorted and3-residue examples were additionally run in
the96-row general benchmark; Knuth was substantially faster there.

Raw outputs:

* `scratch-agent-oct28-dyadic-practical-benchmark.csv` —96 complete runs;
* `scratch-agent-oct28-dyadic-practical-uniform-means.csv` —192 complete runs;
* `scratch-agent-oct28-dyadic-practical-uniform-means-summary.json` —12 mean rows.

These experiments demonstrate an executable modest-pass algorithm on
practical sizes and give comparative evidence for choosing k3 overk4.
They do not prove asymptotic INPUT means for the selected seeds, optimal
practical performance, or a deterministic worst-case bound. No testing
cost is hidden inside a claim about an efficiently synthesized optimal
fixed word.

## What is still not solved

The current reference-drift proof cannot cover k2 because its ideal
per-pass rho exceeds1/2 and two such steps do not beat the dyadic1/4
energy requirement. This is not an algorithmic lower bound. More
generally, identifying a practical deterministic mean-optimal fixed word
efficiently, tightening the remaining huge certified cost constants, and
establishing a competitive deterministic worst bound are separate open
tasks. The main all-schedule worst-case goal is unchanged.
