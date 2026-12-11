# Root continuation through section373

2026-10-14. Latest authoritative checkpoint. Goal ACTIVE, no status
mutation. Work ALONE; do not spawn/resume agents. No concrete Lean or
high-school guide read. All new results NOT Lean-verified.

## Full goal and user-authorized extension

Main objective remains matching worst-case moves/comparisons bounds
over ALL legal input-independent fixed Shellsort gap words, including
arbitrary orders, repetitions and pass counts. Do not narrow to a
single architecture or substitute scanning for actual movement.

NEW explicit user secondary direction: existence of a gap word family
with expected TOTAL standard insertion Shellsort time O(N log N) on a
uniform random permutation of distinct keys. Monitor this alongside
main work. Words may depend on N, not the realized input. The goal tool
exposes status updates only and cannot edit its existing objective;
scope extension is persisted at the FRONT of README/roadmap and in
scratch-root-goal-average-case-addendum.md. The existing goal remains
active; never mark it complete merely to replace its objective text.

Worst-case Poonen comparison lower does NOT exclude this average-case
target. A single resonant bad input also gives no expectation lower.
Need an actual all-N expected upper or distributional-mass lower.
Existing Report30 and audited Jiang/Vitanyi limitations remain scoped.

## Authoritative registration

- Main through373, ledger224, README/roadmap synchronized.
- Safe aggregate scratch-root-sections-174-373-audit.json:
  692 paired unique tags, 732 matching hashes, zero controls/mismatches.
- Safe check: python verify_registered_sections_root.py.
- One-shot registration372/373 SUCCEEDED. NEVER rerun registrations.
- Registered proof/verifier/audit bytes frozen. Standalone frozen
  verifiers overwrite their audits; do not routinely rerun them.
- No374 exists, no tool process live. The older through371 checkpoint's
  no372 assertion is historical. Old amplitude sessions3173/95166 were
  interrupted to terminal exit1; do not resume them.

##372: full-support source removes ordering escape

Frozen scratch-root-order-free-resonance-move-lower.md, matching
verify_root_order_free_resonance_move_lower.py and audit.

For entire support S choose M>=1 and E={ALL g in S:g>M}, including
later gaps. Impose370 source constraints on E, with d>=2/A>=32/dA<=N.
If its k>=16L box certificate holds, one ordinary finite input has
Inv>=NdA/8192 and ALL E orders initially. Classical preservation through
EVERY complete pass keeps those larger orders forever. All large
passes have W0 but pay comparisons; early small passes may genuinely
act and all successes have gap<=M. Thus

    max W >= NdA/[8192(2M-1)].

No actual cut/descending/order/repeat assumption. Extra arbitrary
gaps<=M cannot repair the obstruction; extra larger connectors may
invalidate common source and are a real escape. Different sources
only MAX, never summed actual move bounds.

371 balanced support with M=d-1 inherits actual NB^(3/2)/2097152 lower
for ANY fixed reordering/repetitions of its support and any extra
gaps<=d-1, along N=2^(K2^K). Reordering alone cannot fix its NlogN
movement target. Comparison NB² target remains unexcluded/no upper.

Independent372 audit24 whole histories/504 passes/132 inert large
passes/2274 held-order checks/11429476 moves/14186014 comparisons.
Every history starts with active paid small pass;12 add dense small
gaps. All-K source existence reused explicitly from371.

##373: universal effective-support and scan necessity

Frozen scratch-root-universal-move-support-scan-tradeoff.md, matching
verify_root_universal_move_support_scan_tradeoff.py and audit.

Assume ANY fixed legal word has worst W*<=NU/U>=1; A=ceil32768U.
EVERY d>=16/dA<=N admits372 accounting with M=d-1/E ALLg>=d.
Only zero allowance g=d does NOT change k=d. Exact active window
(d,d floor(A/2)], remove phase-exact multiples of d to get H_*(d).
Necessarily product_(H_*) ceil(A/floor((g-1)/d)) >d/16, else
source forces W/N>dA/[8192(2d-3)]>A/16384>=2U.
All factors<=A, hence |H_*|>log(d/16)/logA.

Let L maximal nonnegative with16A^L<=N, or0 whenN<16. Disjoint
d_j=16A^j/j0..L-1 windows need>=j+1 heads each, all<=N/2. Thus

    s=#distinct gaps<=N/2 >=L(L+1)/2,
    EVERY input C>=sum_(distinct g)(N-g)>=Ns/2>=NL(L+1)/4.

SUM is legitimate for support constraints from ONE uniform cost upper,
NOT a sum of move bounds from different initial sources. Every actual
pass costs at leastN-g comparisons; distinct baseline omits repeat fees.

t(s)=floor((sqrt(8s+1)-1)/2), integer triangular inverse. Since
L<=t and A<=32769U,

    U>(N/16)^(1/(t(s)+1))/32769,
    U>(N/16)^(1/(sqrt(2p)+1))/32769 for p actual passes,
    N<16(32769U)^(2sqrtV+1) for V=C*/N.

These recover CLASSICAL Poonen-order comparison and logarithmic-pass
movement obstructions, no novelty/improvement claim. WorstW O(NlogN)
forces Omega((logN/loglogN)²) distinct small increments and same-order
timesN deterministic scanning on EVERY input. Rich support and few
successful shifts remain possible; unrestricted move optimum open.

Secondary scope implication: averageC<=cNlogN forces s<=2clogN via
deterministic baseline, so same word MUST have worst moves
Nexp(Omega(sqrtlogN)). This is conditional slow-worst/fast-average
coexistence, NOT exclusion of averageNlogN. Never replace uniform
worst premise of373 with expectation solely from single-source proof.

Independent373 audit560 endpoint cases/2744 local implications/468
disjoint windows/10001 integer triangular inverses/5040 rational
ceiling checks. Four genuine histories/60passes/28 inert large/
360 held-order checks/22989767 moves/23530290 comparisons. Each
starts with active d-1. Draft d/2 fixture was corrected because its
phase can be exact0, no theorem change. Synthetic supports only
saturate SELECTED window counts; no upper/certificatefailure at
ALL thresholds claimed. All-N existence explicitly reuses370/372.

## Main next work

The order-free common-source barrier now says a low-move design needs
rich EFFECTIVE support, with near-window heads weighted by log of
their actual bin. Many distant gaps near the height-free cutoff pay
little phase entropy; raw count alone can miss that (balanced371).
Do not only improve one architecture's exponent as if this solved
the unrestricted problem. Need either common-input actual movement
across rich supports or constructive all-input traffic/potential bound.

If studying secondary average route, use shared rank/traffic identities
and genuine random-input conditional laws; do not assume later passes
see fresh random permutations or freely add unrelated stage extrema.

Keep baselines: Poonen comparison Omega(N(logN/loglogN)²), Pratt
O(Nlog²N), unrestricted movement187 Omega(NlogN). Balanced347 is
rejected asNlogN-move design even under reordering; still open as
comparison-target candidate. Original345/350/353 rejected; scalar
positive/negative gates367/368 both false. Read369/371 for details.

No goal completion or repeated blocking condition. Full main and
secondary objectives remain open. Continue meaningful research.
