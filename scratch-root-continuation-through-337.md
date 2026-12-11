# Root continuation through §337

2026-10-14. User explicitly authorized continued research, working alone.
Do not spawn/resume agents. Scope remains the worst-case optimum for standard
insertion Shellsort over all input-independent fixed legal gap words,
arbitrary order/repeats/pass counts. The average-case question did not change
scope. Final matching optimum and the burst candidate's all-input budget
remain unresolved. Baselines unchanged: Poonen comparison lower
Omega(N(logN/loglogN)^2), Pratt O(Nlog²N), §187 moves lower Omega(NlogN).
No new result is Lean-verified.

## Authoritative state

- Main `scratch-chebyshev-prime-weighted-critical-refresh.md` through **337**.
- Ledger `40-proved-results-and-prior-art-ledger.md` through entry **188**.
- README and long-term roadmap synced through337.
- Safe aggregate audit `scratch-root-sections-174-337-audit.json` passed:
  **582 paired unique tags, 595 matching hashes, zero control characters**.
- No subprocess/session from this turn remains running. Old unrelated
  Python processes were observed but not touched.
- Registered proof/verifier/audit/certificate/witness bytes are frozen.
  **Never rerun** `scratch-root-register-336.py` or `...-337.py`.
  Do not rerun frozen standalone verifiers casually: they overwrite audits.
  Safe global check remains `python verify_registered_sections_root.py`.

Read through335 checkpoint for §331–335, candidate definition, finite
heuristic adversary searches, affine fast runner, and unregistered labs.
The stale incoming summary said no336; that is no longer true.

## Goal tool state

`get_goal` at this turn's start returned paused, while the user's current
instruction explicitly says continue. The available `update_goal` accepts
only complete/blocked/paused and explicitly prohibits using it to resume;
there is no active/resume argument. No invalid status call was made and
the goal was not completed, blocked, or newly paused. Research continued
under the user's renewed authorization. Do not claim the UI status was
restored to active. Do not try create_goal against the unfinished goal.

## §336 exact genuine-checkpoint temporal gap and positive finite potential

Frozen:

- `scratch-root-coherent-checkpoint-temporal-gap.md`
- `scratch-root-coherent-checkpoint-temporal-witness.json`
- `scratch-root-coherent-checkpoint-pair-dual-certificate.json`
- `verify_root_coherent_checkpoint_temporal_gap.py`
- `scratch-root-coherent-checkpoint-temporal-gap-audit.json`

N6 word(5,3,2,1) exact rational law witness: five genuine stage laws with
support sizes14/8/5/5/1, all supported on permutations retaining **every**
earlier sorted gap. All individual rank-chain residue distributions
conserved, all ordered fixed-lag two-threshold tail means nonincreasing,
yet stage fees1,23/11,36/11,21/11 sum91/11>actualworst8. All720 original
inputs enumerated; histogram0..8=1,13,60,144,201,171,92,32,6. Its own
initial law honestly pushed through word has mean62/11. First pair
chain-law failure already at gap5 for ranks(0,1). Transitions5/3/2 fake,
gap1 genuine. Static matching/odd-set/permutation facets all hold because
each checkpoint law is genuinely supported. Missing information is temporal.

Full allocation A_q(x)=(p_a modq)_a is injective on q-sorted permutations.
For genuine laws mu,nu with nu q-sorted:
nu=Q_q*mu iff A_q*nu=A_q*mu. This is §335 chain uniqueness in measure form,
not an efficient compression. Risk masses must first be tilted by
exp(theta*c_q); reuse §270 common-original-input pushforward.

Analytic fixed-order ambiguity: t=max(k+1,3), N2t, disjoint adjacent rank
pairs swapped by bits; uniform even/odd parity laws have identical <=k
joint **physical positions**, identical all pair-position laws/tail means,
but every q>=2 pass is identity and cannot change parity. Full law TV=1.
Only disproves exact law closure by fixed-order marginals, **not** useful
upper certificates or arbitrary polynomial relaxations. Adjacent version
has equal expected unit cost t/2, no expected-cost gap at every order.

Positive: discovered and simplified an **integer eight-term dual** for the
N6 order2 law relaxation; no tail prices required. Define
A3=I(p5mod3=0)+I((p0mod3,p1mod3)=(2,0))
   +I((p2mod3,p3mod3)=(2,0));
B2=I(p0mod2=p2mod2=1).
On actual retained-gap stages:
W5<=1, W3<=3−A3, W2<=2+A3−B2, W1<=2+B2.
A3 invariant at gap3, B2 at gap2. Explicit pointwise remaining potential
Phi=(8,7,4+A3,2+B2,0) telescopes. All1169 stage columns/1168 actual edges
independently checked in Fraction/literal arithmetic. Genuine worst8
attains this bound, so **this** order2 relaxation optimum is exactly8,
now backed by exact dual rather than floating status. No general closure.

Standalone audit also24 unary checks/300 tail checks/2912 independent costs/
5040 allocation checks; parity k1..6 gives8564 higher-position laws,
2660 ordered tails/260 pair-position laws. General parity proof analytic.

Mutable discovery script `scratch-root-coherent-checkpoint-pair-dual.py`
builds finite LP and minimizes L1 of dual under exact bound8 to obtain
simple terms. SciPy only discovers certificates, independent frozen
verifier establishes exact claims. Script is not registered/frozen.

## §337 scaled parity: true cost distribution and risk ambiguity

Frozen:

- `scratch-root-scaled-parity-risk.md`
- `verify_root_scaled_parity_risk.py`
- `scratch-root-scaled-parity-risk-audit.json`
- `scratch-root-coherent-checkpoint-seven-sparse-dual-experiment.json`
- `verify_root_seven_sparse_dual_experiment.py`
- `scratch-root-seven-sparse-dual-experiment-audit.json`

For fixed k, t=max(k+1,3), d>=1, N2dt. Consecutive rank blocks of size2d,
each either identity or increasing high half then low half. Bits select
halves. Uniform parity H=tmod2 includes allones; L opposite. Position of
rank2di+u depends solely on bit_i, with u→(u+d)mod2d if swapped.
All <=k position joint laws and complete two-rank position laws agree.
Allq>=2d truly inert, actual fixed legal complete word(2d,1):
W=d²Σbits; means bothtd²/2; supportworsts td² versus(t−1)d².
Difference d²=N²/(4t²), quadratic for **fixed k**.

For theta>0,s=exp(theta d²):
M_H=((1+s)^t+(s−1)^t)/2^t,
M_L=((1+s)^t−(s−1)^t)/2^t.
Coefficient inequality t*C(t,2j)>=C(t,2j+1) proves M_H/M_L>=s/t, hence
logriskgap>=theta d²−logt. Same summarized law data cannot exactly recover
both risks; two-sided logmoment error at least max(0,gap/2). Whole-word
comparisons C=d²Σbits+2N−2d−1−bit0, supportworst difference d²−1.

DO NOT call this an all-input Shellsort complexity lower bound, a candidate
counterexample, or an expected-cost relaxation gap. One word, two specified
initial support laws. It does not prove candidate uniform-prefix risk
measures realize these parity ensembles, and does not exclude safe slack
budgets, different nonlinear observables, or sparse pointwise supersolutions.

Audit k1..5/d1,2,3,5:460 bit marginal identities/3064 position laws/
7179 full pair laws/512 literal full-word costs/80 rational moment checks.
All general assertions analytic, not extrapolation.

Second positive finite certificate: N7 word(5,3,2,1), trueworst12 with three
maximizing originals. R3=I((p1mod3,p6mod3)=(1,2))
                    −I((p2mod3,p3mod3)=(2,0));
B2=I(p1mod2=p3mod2=0).
W5<=2,W3<=4+R3,W2<=4−R3−B2,W1<=2+B2,
Phi=(12,10,6−R3,2+B2,0).
Seven integer dual terms, no tail prices. Independently checked6491 columns,
all5040 originals and20160 literal costs. This upgrades the prior saved
floating12 diagnostic to exact finite bound12. The other N7 word
(6,4,3,2,1) diagnostic10 still has no independently verified exact dual.

## Candidate and next useful direction

Candidate unchanged: all dyadicm/m−1; onlyeveryKthband getsR fixed PRNG
cellgaps, descending/dedup/final1; Hceil log2N,Kceil log2(H+2),RceilH/K.
Mandatory scansTheta(N(H/K)^2) proven, actual all-input moves unknown.
No final matching complexity theorem from336/337.

Positive research direction: sparse **pointwise** potentials built from
selected rank-chain allocation indicators and their exact pass invariance.
The finite duals demonstrate that sharp cost budgets may exist without full
ensemble reconstruction. Need an analytic multiscale family uniform in N,
using actual retained anchors m,m−1, and pay occupation/rank fragmentation
on one original trajectory. Do not settle for more exact-state reexpression,
bounded-N certificates, or interpolating these two examples to growing N.
If exploring risk, preserve tilted common-source measures or prove a valid
envelope; fixed-order marginal equality cannot alone identify exact risk.
