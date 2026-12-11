# Root continuation through §342

2026-10-14. Authoritative continuation checkpoint. Research remains active;
the optimum over all input-independent fixed legal Shellsort gap words is
unresolved. Work alone, without spawning or resuming subagents. The user's
average-case question did not change the worst-case objective. No Lean
source or high-school guide is needed; these new results are not Lean-verified.

## Registered state and safe verification

- Main manuscript through §342; ledger through entry193; README and roadmap
  synchronized through342.
- `scratch-root-sections-174-342-audit.json`:604 paired unique tags,
  615 matching hashes, zero control characters or mismatches.
- Registered proof, verifier, certificate, witness and audit bytes are frozen.
  Do not rerun one-shot registration scripts or frozen standalone verifiers
  which overwrite audits. Safe aggregate: `python verify_registered_sections_root.py`.
- Frozen `scratch_root_fast_affine_pass.py` can be imported read-only.
- No §343 exists at this checkpoint. All experimental files listed below
  remain unregistered and mutable. All previous research jobs are terminal.
- Goal is active. No status mutation is justified by mathematical difficulty.
- Baselines: Poonen comparisons Omega(N(logN/loglogN)^2), Pratt comparisons
  O(Nlog²N), unrestricted moves lower §187 Omega(NlogN). Worst-case
  O(NlogN) comparisons is already excluded; moves remain a separate question.

Read through337 for genuine-checkpoint-law obstructions and finite positive
potentials, and through340 for the detailed §338–340 proofs. The final part
of through340 is stale: its statement that §341 does not exist is superseded.

## Registered advances §338–342

§338: entry Fix(3,4), actual suffix(2,1), N>=4, exact simultaneous maxima
W=N-1-I(Nmod4=1), C=3N-6. Integer spatial potential on25 five-position
states/61 six-position edges includes finite boundaries. Scaled Fix(3d,4d)
suffix(2d,d) also proved. Both matching stages can saturate leading costs;
entry unpaid. Frozen note `scratch-root-anchor34-uniform-local-potential.md`.

§339: entry Fix(4,5), actual suffix(3,2,1), allN>=4,
W<=floor(7N/5), C<=floor(7N/5)+3N-6; sharp densities7/5 and22/5.
56-state/140-edge larger-endpoint rank potential proves a genuine whole-word
saving over the9N/5 independent-stage budget. Real20-color cycle yields
N=20t+3, stage moves(16t,8t+1,4t+1). Contains a two-shift insertion.
No uniform growing-arity or paid-entry claim. Frozen note
`scratch-root-anchor45-nonmatching-rank-potential.md`.

§340: same-source completion lower on Fix(k,k+1), N>=2k²,
W>=N(k²-1)/(16(2G-1)) when every gap is <=G or belongs to<k,k+1>.
Arbitrary order/repeats/pass count allowed. Pure dyadic/minus-one backbone
therefore has maxW>=N^(3/2)/192 for N>=32. Select m as largest power2
<=floor(sqrt(N/2))+1, k=m-1. Burst connectors outside this semigroup are
not excluded. Frozen note `scratch-root-two-anchor-small-gap-completion.md`.

§341: coprime k,p normalized rank states biject with slack compositions
sum sigma=p; rank-color steps move one slack unit along a directed circle.
Closed normalized cycles advance every color equally and repeat on one
real input. At k256/p257, actual suffix255,...,1 has legal ascending-color
cycle fee74576, density4661/16>257. No arbitrary normalized-state potential
with price256 or257, even with finite cyclic phase, can pay these edges.
Exact finite family N=256t+8438, W=74576t+1038322; t125 exceeds256N.
Does not exclude larger Ck or other words. Frozen note
`scratch-root-slack-circulation-price-obstruction.md`, witness
`scratch-root-arity256-cycle-witness.json`; independent audit includes255
direct periodic passes and four complete finite literal histories.

§342: for any finite words P,Q and one real input, let w=W_P,c=C_P,
A=sum global numerical rank spans of successful P swaps. Then
W_Q(x)-2(A-w)<=W_PQ(x)<=W_Q(x)+2A and
C_PQ(x)>=C_Q(x)+c+w-2A. This is a necessary savings capacity, not a
cost upper or a useful-saving guarantee. If every rank span is1, paid moves
cannot decrease and paid comparisons increase by at least c-w. Factor2
sharp with reverse source/P=(N-1)/Q=(1). Physical distance and chain-local
ranks are not the hypothesis. Exact slack arc guards distinguish one cut
from a whole ascending-color cycle. Connector1791 excludes the §341 cycle
but costs one global adjacent-rank swap per period: old suffix74576,
modified suffix74577, paid total74578. Four literal finite histories also
increase moves/comparisons. Frozen note
`scratch-root-rank-span-connector-savings.md` and its witness/audit.

## Candidate and unregistered evidence

Constructor unchanged: `scratch-root-burst-gap-candidate-experiment.py:candidate`.
H=ceil(log2N), K=ceil(log2(H+2)), R=ceil(H/K); retain every dyadic m/m-1;
only every Kth band gets R fixed PRNG cell gaps in[m/2,m). Seed
332061+N*1000003; descending/deduplicated/final1. ScansTheta(N(H/K)^2)
proved, actual all-input whole-word move bound unproved.

- `scratch-root-growing-arity-descent-boundary-update.md`: k9/p10 exact
  suffix rate28/5, actual90-color/504-move cycle, familyN90t+33/W504t+90;
  rejects fitted11/2 fromk3..8. Slack-marker/variance searches and cubic
  moment diagnostics remain finite evidence. All jobs finished.
- Whole-prefix envelope sources:56 tests, four independent orbit replays
  with2566 passes and8974336 prefix coordinates. Larger12-source sweep
  not independently quadratic-replayed. Odd-anchor guard audit236152
  identities/24022 whole-cycle equivalences/24 full-prefix sources;
  guard verification is not independent full-cost replay.
- `scratch-root-burst-connector-reserve-update.md`: triangular source
  executes full candidate atN128..1048576; early effective connectors
  often remove50–90% initial inversion reserve.67 small literal passes
  independently replayed; larger rows structural checks only.
- `scratch-root-burst-paid-connector-counterfactuals.py/json` and independent
  verifier/audit: §341 source, H64/128/256, period moves3884/5644/4998;
  beneficial/harmful/neutral deletion counts11/15/1,9/20/2,11/20/3.
  2056 actual checkpoint pass replays/92 separate delete-one tests; direct
  global rank-span sums independently agree with energy drop. Separate
  counterfactual deletion savings cannot be added. Empty/noncompleting
  suffixes are legitimate; require sorted terminal only when suffix has1.

## Latest: certified all-input tail reserves

`scratch-root-burst-allinput-terminal-genus-probe.py/json`, independent
`verify_root_burst_allinput_terminal_genus.py` and audit. At a real prefix
containing k=m-1,k+1=m, exact Apéry values of all old gaps give genusG.
§304 implies every actual checkpoint has Inv<=floor(NG/2). Ordinary
inversions decrease by at least one per successful exchange; thus the
entire actual remaining suffix has W<=floor(NG/2), C<=that+tail scans.
Earlier prefix cost remains unproved. No allN asymptotic claim.

| H (N=2^H) | m | Prefix passes | Tail passes | G | Tail W/N upper |
|---|---:|---:|---:|---:|---:|
|32|16|87|6|95|95/2|
|64|128|205|12|351|351/2|
|128|128|498|12|312|156|
|256|64|1313|16|1953|1953/2|
|512|2048|3655|20|5736|2868|

Independent reconstruction of candidate, primal parent paths and dual edge
inequalities, no imported Dijkstra:52 certificates,56248 residue states,
56196 parent edges,3782615 dual inequalities,68838 safely discarded gaps.
Data SHA256 c0a1eb41b9ad1b488e0bcf7e590e5433509b1e3af3c53979a2fce1d9facb41a7.
Old gaps>k²-1 cannot improve the known Apéry ceiling; min gap per residue
covers all larger same-residue gaps. Largest tested affordable anchor is
selected, not a globally optimal cutoff.

## Next obligation and proof boundaries

Later same-turn completed hierarchical paid-source test:
`scratch-root-burst-hierarchical-paid-source-update.md`.12 centered affine
bit-hierarchy sources execute the entire unchanged candidate; H32/d64,
H64/d1024,H96/d4096. Highest move/scan ratios.282710/.692419/.587379;
up to243 active passes on one input. Independent direct full replay of
highest H32 and H64 histories:310 passes, source law checks for all12.
H96 ledger/source structural checks only. No all-input upper or candidate
counterexample. Driver/data/verifier/audit are mutable; jobs terminal exit0.

Need uniform paid budget for earlier prefix on every input, retaining all
old gaps and finite boundaries, or an honest full-word counterexample / a
stronger lower over every schedule. Tail reserves isolate an obligation;
they do not redefine the final objective. Do not replace quantitative
all-scale progress with more exact-state reexpressions or finite fits.

Never add source/stage maxima or separate deletion gains. Prefix image
equals common fixed set, but cost-weighted histories require real temporal
pushforward. Slack mass alone does not pay circulation; excluding a cycle
can increase paid cost. Numerical rank-span capacity is necessary only.
Periodic source density is not an all-input upper. Finite graph formulas
are not uniform growing-arity theorems. Final complexity remains open.
