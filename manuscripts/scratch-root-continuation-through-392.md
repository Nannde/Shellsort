# Root continuation through section392

2026-10-14. Supersedes the historical through390 checkpoint. Goal ACTIVE;
work ALONE. Do not spawn/resume agents. New results NOT Lean-verified;
no concrete Lean source or high-school guide read.

Main: matching worst-case moves/comparisons for all legal fixed gap words,
arbitrary order/repetitions/pass counts. Secondary USER extension: fixed
gap family with expected TOTAL O(NlogN) on uniform INPUT permutations.
Goal API cannot edit objective text; extension is in
scratch-root-goal-average-case-addendum.md and frontREADME/roadmap.
Neither direction solved. Do not complete/replace/mark blocked.

## Authoritative frozen state

- Main through392, ledger243, indexes synchronized.
- Safe aggregate scratch-root-sections-174-392-audit.json:
  743 paired unique tags,799 matching hashes,zero controls/mismatches.
- Safe check: python verify_registered_sections_root.py.
- Registration391/392 SUCCEEDED. NEVER rerun any registration.
- Registered notes/algorithms/verifiers/audits/labJSON are FROZEN.
  Frozen standalone verifiers and algorithm __main__ drivers rewrite
  their audits/labJSON: do not routinely rerun. Safe imports allowed.
- No393 registered. At checkpoint creation no live process.
- Old3173/95166 handles terminated, never restart based on old summaries.

## Main direction inherited from through390

385 fullsupport static initial-held-large-gap inversion certificate
Inv/(2M-1)<=N for ALL inputs. Report13 moves optimum can have fullsupport,
each gap once,1last: universal moves need real order/history mechanism.
387 ALL-input band-entry span<2m turns gaps[m,2m) into fixed-role matching
with no new initial inversion edges. Conditional harmonic lemma gives
E_WORD W=O(Nlog²N), not deterministic minimax. Fullsupport comparisons
scan N(N-1)/2.386 fixed-positive-lambda word-risk remains quadratic.
388 H7 unsorted-halves counterexample exceeds sorted-half exact maximum
by1/840; does NOT exclude a looser general O(H) macroband expectation.
389 signed first-collision p+−p− along ONE input correction path gives
exact disorder interface; linear NEGATIVE NET bound remains unproved.
390 same-word block lift gives k/840 excess over its OWN sorted-halves
version, not over the global all-H sorted-half maximum.
See through390 checkpoint for full instances and frozen files.

##391: joint marker/background depletion

Frozen scratch-root-marked-rank-joint-background-depletion.md and verifier/
audit; macro-rank-credit-envelope-lab cpp/py/json are ALSO frozen.
Three colors low0/marker1/high2; alpha=1L>0R, beta=2L>1R, U=2L>0R.
At every prefix alpha+U+b=b0,beta+U+c=c0,alpha−beta=ell0−ell,
b−c−ell=a−H. Marker never revisits departed slot. Across SAME input ranks
W=sumalpha=RightRankGain−sumU. Both terms can be quadratic for W=H
(halfrotation with diagonal0 first), so background cannot be separately
priced by O(W). H4 actual rank3 input(4,5,3,6|0,7,1,2), diagonals1,2,3,0
has realalpha2 versus frozenothers alpha1. Freezing NOT pointwise upper;
no all-H averaged domination proved. Structured reflection gives A<3/2,
B<1 only for sorted-half central markers. H1..7 marginal finite peaks
1,1,7/6,5/4,13/10,49/36,167/120; separate maxima need not share an input.

##392: exact coupled greedy matching and state law

Frozen files:
- scratch-root-greedy-matching-rank-sensitivity-state-compression.md
- scratch_root_coupled_greedy_matching_rank_credit.py
- verify_root_greedy_matching_rank_sensitivity_state_compression.py
- scratch-root-greedy-matching-rank-sensitivity-state-compression-audit.json
- scratch-root-coupled-greedy-matching-rank-credit-lab.json

Threshold binary successes form greedy matchings in chain graph
Li/Rj,i<=j,colorj−i. Adjacent thresholds differ by deleting ONE initial
source or adding ONE sink. EVERYprefix symmetric difference is ONE
simple alternating path from initial marker to current marker; common
background edges are disjoint. alpha=lower-only edges, beta=upper-only.
For oddH2m+1 descendingoddsleft/descendingevensright markerH and ascending
diagonals: alpha=m+1,beta=m,pathlengthH,cardinalitydifference1. Thus size
difference does not bound recourse; badword probability1/H! under uniform
colors does not reject constant mean.

Alreadyprocessed color cannot contain CURRENTeligibleedge in either
matching, since unmatched endpoints have never matched. Ineligible
colors stay inert as unmatchedsets shrink. First GLOBALactivecolor is
uniform conditional on exposedprefix; currentLOWmask+markerpos suffice,
no remainingcolorsubset. Must retain FULLbackground colors. Exact
Fraction recursion is DAG; explicit state/time limits return UNKNOWN
with NOvalue. Still exponential in vertexsets, not general polynomial.
This simulates a presampled word conditionally, not adaptive Shellsort;
inert actualpasses continue paying comparisons.

Import expected_rank_credit for NEW diagnostics without running frozen
__main__.11 selected exact rows,H7peak167/120=45states; H8/10/12/14
particular masks1751/1344,2427109/1814400,328023961/239500800,1012799/768768
with61/116/200/355states. Not allmaskupper. Audit:26116histories,
156100gate/pathchecks,78148noeligibleprocessedcolors,1252smallstates,
25796smallwords,4808conditionalfuturelaws,4108same-state historyagreements,
65linear witness parameters;forcedUNKNOWN checked. New derivations
not Lean verified.

## Next meaningful research

Directional random-COLOR greedy chain matching sensitivity or amortized
sensitivity along ONE rank-input path. Preserve background depletion and
chain geometry; independent edgepriority results need separate premise
checking. Constant all-H expectation remains open. Even a macrolinear
WORD mean needs general fullband embedding,crossbandcompatibility and
deterministic ALL-input word choice. Secondary uniformINPUT total goal
separate; these dense words still pay quadratic comparisons.

Known baselines unchanged: Poonen comparisons lower
Omega(N(logN/loglogN)^2), Pratt O(Nlog²N),187 unrestricted moves lower
Omega(NlogN). Earlier false gates367/368 remain false. Balanced347 moves
excluded via371/372; comparison candidate still unproved/unexcluded.
