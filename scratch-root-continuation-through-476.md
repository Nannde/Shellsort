# Root continuation through §476

2026-10-16. Goal ACTIVE. Work alone; no agents, concrete Lean source, or
high-school guides. New results not Lean verified. Main unrestricted matching
and separate uniform-original-input expected TOTAL question remain open.

## Progress classification and user rule

Previous goal turn is PROGRESS: §476 supplies a proved positive all-N theorem
closing the explicitly open unequal-chain static gap in §428, with independent
literal verification and actual first-two-pass attainers. §475 alone was only
a local reverse/boundary result and does not justify stopping.

User explicitly added: "反向结果不会结束对话，只有真正的正向结果才可以结束对话。"
This is persisted in scratch-root-goal-average-case-addendum.md, README, roadmap.
Goal API has no objective-edit operation; do not mark complete and recreate it.
No partial positive result completes the full ALL-schedule goal.

## Authoritative registration

Main through476, ledger327; README/roadmap synchronized.
Safe aggregate scratch-root-sections-174-476-audit.json:
1101 paired unique tags, 1096 matching file hashes, zero controls/mismatches.
All registrations through476 succeeded: NEVER rerun registration scripts.
Registered notes/code/verifiers/audits are frozen; standalone verifiers often
overwrite registered audits. Safe aggregate may be rerun when justified.

## §475 boundary result (not an endpoint)

Source is §424's q-major profile, L=2t, q>=2t, N=Lq, H=tq.
New gap g=2q-1 has exact

    W=t(t+1)(2t+1)/6,
    C=W+2tq-2q-2t+2,
    D=h(t-1)q+h(h+1)/2, h=floor((t+1)/2).

For q=2t, t>=8, C-D<0. This is a same-source local comparison; it does
not compare completed sorting suffixes or exclude every generator/schedule.
Initial verifier mistakenly equated remaining B' with filled representatives;
corrected B'={H+r:1<=r<q-h}. Literal285 cases passed, no Lean.
Missing display tags in initial registration were repaired and §475 in main
synchronized. Safe aggregate now passes. Do not repeat this repair.

## §476 positive all-N quantile theorem

New frozen files:
- scratch-root-allN-quantile-block-rounding.md
- scratch_root_allN_quantile_block.py
- verify_root_allN_quantile_block.py
- scratch-root-allN-quantile-block-audit.json

N=hL+a, a first residue chains have lengthL+1, othersL. For any entry
x in Fix(h), use ONE U uniform[0,1), representative in chain r at
floor(U*chainlength). Their actual key order pi_U defines an ordinary
whole-chain block input b_pi_U. All nonnegative distance inversion energies
are simultaneously dominated in expectation:

    E_lambda(x)<=E_U E_lambda(b_pi_U).

Thus max_Fix(h) E_lambda=max_pi E_lambda(b_pi), exactly for EVERY N;
the old padding error A_pad is unnecessary.

Key proof for long A earlier than short B:
 S0={i<L:A_i>B_i}, S1={i<L:B_i>A_(i+1)};
 forward c>=0 count n_c <=(L-c)|S0|/L;
 reverse c>=1 count n'_c <=(L-c+1)|S1|/L.
Conditional floor(UL)=i, floor(U(L+1)) in{i,i+1}. Thus shared quantile
probabilities dominate both |S0|/L and |S1|/L simultaneously. Equal chains
use the existing interval-run proof. This is all-size, not sample extrapolation.
Long chains being the FIRST residues is required; no arbitrary unequal-list
generalization was claimed.

Pure integer weighted oracle exact via M_rs matrix and subset DP,
O(h²2^h+h*nonzeroDistances), O(2^h+h²) memory; size limit =>UNKNOWN
without optimum value. It does not handle a whole sequential suffix.
Weights d multiple ofg give exact M_(N,h,g)=max_Fix(h) W_g.

Reverse each h-chain of a block maximizer to one original z. First h-pass
has W=C=U_h=sum_r binom(chainlength_r,2), outputs exactly that maximizer:

    max_z W_(h,g)(z)=U_h+M_(N,h,g),
    U_h+M <= max_z C_(h,g)(z) <= U_h+M+N-g.

First-pass compatibility does not carry to arbitrary earlier prefixes or
joint retained semigroups. Multiple energies here share ONE checkpoint,
not successive independent maxima. Convex coordinate-monotone objectives
of these static energies also maximize on block inputs by Jensen.

Verification:
43863 ALLtiny held inputs, 44163 common quantile instances,
314550 per-distance inequalities, 140 independent ALL-entry optima and
same-original two-pass attainers, 91 ALL-original two-pass optima,
2400 independently counted weighted matrices, 300 larger joint optima.
Explicit sequential boundary retained: Fix2 N6 x=(2,0,4,1,5,3), suffix(3,1)
cost5 versus both block inputs at most4. No whole-suffix compression.

Example exact outputs (new oracle):
 N17,h4,g5: next14, firsttwo42, low-to-high[0,3,2,1].
 N31,h6,g7: next40, firsttwo105, order[0,5,4,3,2,1].
 N47,h7,g8: next80, firsttwo215, order[4,3,2,1,0,6,5].
 N101,h10,g11: next285, firsttwo745.
 N1009,h10,g11: next21527, firsttwo71927.

## Unregistered exploration: preserve but do not promote

1. scratch_root_bitreversal_joint_budget_probe.py and its JSON:
 H4 actual witness W9 (not8), H8 W27. z3 UNSAT at10/28 independently
 matches §193's 3^k upper at these sizes. H16 annealed witness74,
 solver threshold75 UNKNOWN at15s, no upper/optimum claim there.
 This rules out the proposed cheap improvement by substituting F4=8;
 the proposed F4 value was false before any theorem used it.
 Process session35569 ended terminal0; no solver live.

2. scratch_root_quantile_comparison_frontier.py and JSON:
 Averaged comparison transfer is FALSE:
 N6,h3,g2,x=(0,1,3,5,2,4), actualC6 vs shared-quantile meanC11/2.
 Do not extend §476's averaged W proof to averaged C.
 N<=8 direct exploration and N9 exhaustive comparison max search found
 no counterexample to existence of a block comparison maximizer.
 At N9, 2,796,536 entry/g checks passed but this is NOT an all-N theorem.
 Stronger unregistered check C_g(x)<=max_U C_g(b_pi_U) had no failure
 throughN9 across3,097,214 cases. Its command session26748 ended0.
 It remains unproved.
 Even among block inputs, common maxW/maxC may FAIL:
 N7,h3,g2 maxW5; bestC at Wmax is7, while block maxC8 attained atW4.
 N9,h5,g2 analogous maxW12, C at Wmax14, block maxC15 atW11.

3. Unregistered adjacent-gap oracle scans:
 For equal N=qL, q2..10,L1..30, descending residue blocks maximize
 W_(q+1) in every tested case. For N5..94,q2..10, at least one cyclic
 rotation of descending blocks attains the exact all-entry DP maximum.
 No proof, no all-N closed-form claim. §429 only proves its stated
 L=m(q+1) or minus1 family. Do not silently enlarge it.

## Main next work

Use positive §476 to remove artificial all-N boundary losses in actual
single-checkpoint atom envelopes and first acquisition prices. The principal
unresolved work is sequential same-input residual compatibility, all atoms,
rank/residue transport and comparison records across scales. Do not spend
another continuation only auditing registrations or extending small examples.

If pursuing comparison block maximization, the averaged proof is false;
the stronger max_U domination is an explicit candidate, not established.
If pursuing binary merger moves, §§278/284 capacity/deficit remain universal
only at certified finite heights; §§469–474 give exact orbit interfaces,
not an all-height matching theorem. Do not assert O(N) merger.

Known current baseline remains Poonen worst comparisons
Omega(N(logN/loglogN)^2) and Pratt O(Nlog²N); worst O(NlogN) comparisons
already excluded by that baseline. Arbitrary-pass move optimum independent.
Secondary random INPUT TOTAL must retain actual prefix pushforward and scans.
No final matching result, no blockers, no goal-status change.
