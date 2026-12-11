# Backward fibers must retain earlier paid costs

2026-10-14. Unregistered continuation after§343. All jobs finished exit0,
goal active, no subagents. No all-input upper, asymptotic lower or exhaustive
worst-input certificate is asserted by these heuristic searches.

## Genuine inverse histories

Start from the final identity array. For gapq, a candidate prestate is a
permutation within each q-chain's exact poststate rank set. Consequently
completeqsort returns that exact poststate. Require that the candidate
prestate is sorted at EVERY earlier original gap. Old constraints are
checked on affected edges after each mutation and globally on each chosen
prestate; the chain image and inversion fee are independently checked by
the C++ runner. Repeating this backwards constructs one honest original
source and its entire fixed-word history. No conditional stage state is
substituted without a compatible adjacent checkpoint.

The first search takes locally high current-gap fees, eight restarts,
10000 proposals per stage, atN128/256/512/1024/2048. Best saved total moves
are511/1130/2425/4811/8578. Independently literal insertion replays allfive
entire sources:110passes,17455shifts,93273keycomparisons,800374 intermediate
old-order coordinates. Data SHA256
3771c206151da7da96455a7e9dfc4306350302da84ad4d0ec54a22525d63c007.

These sources are legal but less expensive than the earlier unrestricted
forward search. A literal pair atN1024 is useful: the backward source pays
354moves in its finalgap1 and4811moves over the whole candidate; the saved
forward source seed344062 pays297finalgap1moves but12952wholewordmoves.
Both fixed words are identical and both final outputs are the identity.
The laststage-fee ordering reverses the complete-cost ordering. This does
not prove that a globally optimal backward optimizer fails, since the
local maximizations here are heuristic. It does prove that a larger
conditional terminal fee alone does not order complete costs on these
actual candidate inputs.

## Cumulative-fee beam, explicitly incomplete

The second version retains up to eight distinct actual inverse states,
four proposed children per parent,5000 mutations per child, and also the
genuine no-op inverse. Every child carries its exact accumulated suffix
fees and its original stage fee vector. Duplicate states with different
claimed suffix costs trigger failure, because the remaining fixed word is
deterministic. The search truncates by cumulative paid suffix fee; it does
NOT certify earlier prefix cost or exhaust all inverse states. Branch and
kept-state counts are saved for every layer.

AtN128/256/512/1024/2048 the saved total moves are523/1118/2308/4078/6561.
Only the first size improves on the separate greedy run; the search uses
different proposal budgets and seeds, so this is not a controlled dominance
comparison. Independent literal replay checks anotherfivecomplete sources,
110passes,14588moves,90754actualcomparisons and800374old-ordercoordinates.
Data SHA2566ea44dc7f4d4e277fef66cc3d9312481d813dd24ab67e2b0312f12f35d3466d6.

The result changes the next action: increasing suffix-focused beam width
without accounting for the value of the remaining earlier fibers has not
found the known forward witnesses. A proof needs an actual paid temporal
state potential or complete cost-to-go bound. The existence of inverse
states, their retained static guards, or the observed fee of the current
suffix does not provide that bound. This agrees with registered§270's
cost-weighted fiber boundary; it is not a new universal complexity lower.

Mutable files:

- `scratch_root_burst_backward_history_search.cpp/exe` (supports both modes)
- `scratch-root-burst-backward-history-search.py/json`
- `scratch-root-burst-backward-history-beam.py/json`
- `verify_root_burst_backward_history_search.py` (default or `--beam`)
- `scratch-root-burst-backward-history-search-audit.json`
- `scratch-root-burst-backward-history-beam-audit.json`

The original C++ code was extended for the second mode after its first
data/audit; first-mode semantics remain available, and no frozen file was
modified. The independent verifier was extended to select a dataset,
then run only on the new beam dataset. Earlier audits were not overwritten.
Registered state remains§343/ledger194, no§344. Final all-fixed-word moves
and comparison matching remain open.
