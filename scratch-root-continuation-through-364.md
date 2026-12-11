# Root continuation through section364

2026-10-14. LATEST AUTHORITATIVE checkpoint. Goal ACTIVE; no status mutation.
Work ALONE; do not spawn or resume agents. No concrete Lean or high-school
guide read. New results NOT Lean-verified. Final all-legal-fixed-word
worst-case moves/comparisons optimum remains unresolved.

## Authoritative frozen state

- Main manuscript through **§364**; ledger **215**; README/roadmap synchronized.
- Safe aggregate `scratch-root-sections-174-364-audit.json`: **665 paired
  unique tags, 705 matching hashes, zero controls/mismatches**.
- Safe check: `python verify_registered_sections_root.py`.
- Registration `scratch-root-register-364.py` completed SUCCESS. Never rerun
  it or any prior registration. Registered proof/verifier/audit bytes frozen.
- The new standalone verifier writes its audit; do NOT routinely rerun.
- All commands this turn completed with exit0 except a harmless early
  exploratory import of a nonexistent placeholder (removed from the lab).
  Nothing live needs polling. **No §365 exists.**
- Prior latest checkpoint363 remains useful for §§357–363 and candidate
  status; its "no364" assertions and the previous continuation summary's
  "exact conditional tail open" status are now superseded.

## §364: the all-k exact conditional nondivisor tail is PROVED

Frozen sources:

- `scratch-root-exact-flagged-nondivisor-tail.md`
- `verify_root_exact_flagged_nondivisor_tail.py`
- `scratch-root-exact-flagged-nondivisor-tail-audit.json`

For N=4k, k>=1, on true permutations simultaneously sorted by gaps 2k and
2k+1,

    max [W2(x)+W1(F2x)] = (7k^2-3k)/2.

This closes the exact conditional upper left open in §§154–156, beyond
their already-proved quadratic leading coefficient. It does not determine
the unrestricted Shellsort optimum or an exact unconditional four-pass max.

### Same-source decomposition

Original tokens A_r at r and B_r at 2k+r. True old arcs A_r<B_r and, r>0,
A_{r-1}<B_r. R=W2, S=Inv(F2x), C=same-parity B-before-A rank pairs;
L_A+L_B=within-layer same-parity ascending index pairs. Exactly

    R=2k(k-1)-L_A-L_B+C.

Smaller loss L0 is the count of even A_{2i}, i>0, ranked after A0 plus even
B_{2i}, i>0, ranked after B0. L_A+L_B>=L0. New theorem proves

    S+C-L0 <= (3k^2+k)/2

on the original rank path, by an explicit discrete potential.

### Flagged relaxation and exact potential

Counts (a,b,c,d) are evenA/evenB/oddA/oddB in increasing rank; alpha/beta
record selected A0/B0. Constraints are the ones in the preexisting mutable
flagged diagnostic: beta<=alpha; b<=a; d<=c,a; b<=c+beta; box counts<=k;
alpha<=a, beta<=b; nonanchor availability a-alpha,b-beta<=k-1.

delta=a+b-c-d. S selection fee: even (-delta)+, odd (delta-1)+.
C selection fee: evenA b, oddA d. Ordinary evenA/B pay loss alpha/beta;
their anchors pay zero. Total fee EXACT S+C-L0.

For delta>=0 define V:

- a>=c,b>=d: ac+ad-b²/2+bc-c²/2-d²/2.
- a<c: ab-b²/2+c²/2+cd-d²/2.
- b<d: ac+ad-b²+bc+bd-c²/2-d².

For delta<0 exchange (a,b)/(c,d). Continuous on all branch boundaries.
H0=(a+c-|b-d|-|delta|)/2.
H1=2k-(a+c)/2-3|b-d|/2+|delta|/2.
Phi=V+H_beta/2. Phi uses beta only, but alpha is essential to legal
releases and to loss rewards. Initial0, final(3k²+k)/2.

The proof gives a COMPLETE 12x4 exact ordinary-edge residual table and
analytic nonnegativity using source/endpoint constraints, valid for all k.
Unit integer edges do not cross branch sign planes internally. A0 uses
alpha=0, no artificial anchor fee. B0 ordinary switch is paid by
H1-H0>=2(k-max(a,c))>=0. Exceptional endpoint b=c+1 has temporary
residual -1, flag jump k-c, net k-c-1>=0 since c<=k-1.

Old §154 literal attainer O^k(EO)^kE^k has L_A=L_B=L0=C=0 and reaches
the upper. The flagged count relaxation ALSO has this exact max for all k.

### Verification

Independent verifier imports no previous constructor/DP/lab/verifier.
Derives base quadratic from the old backward polynomial separately; passes
48 symbolic difference identities, 7 symbolic branch-continuity identities,
exceptional anchor identity; 276913 admissible states/1150326 integer
edges/5416 exceptional births; 1838 true compatible inputs/57052 original
rank edges; k1..64 literal equality witnesses; 256 arbitrary full words.
All-k theorem is the analytic table and inequalities, not finite fits.

Discovery-only mutable files (NOT theorem evidence, not registered):
`scratch-root-discrete-tail-potential-lab.py` used SciPy fits to recognize
the linear corrections; prior original-rank and flagged finite probes
remain untouched. Do not confuse their finite diagnostic status with the
new separately proved/frozen theorem.

## Exact boundary of the unconditional implication

For full Q=(2k+1,2k,2,1), prefix costs<=4k-1 and old sortedness is preserved.
Therefore (7k²-3k)/2 <= max W_Q <= (7k²+5k-2)/2. Comparisons are on each
same input between W and W+12k-4. Leading coefficient remains 7N²/32.
No exact joint paid-prefix optimizer is claimed.

A useful NEXT interface, immediate algebra from364, is to define on the
actual compatible prefix output z

    D_k(z)=(L_A+L_B-L0) + [(3k²+k)/2-(S+C-L0)] >=0.

The second term is EXACT the sum of Phi-edge residuals on its original
rank path. Then tail(z)=(7k²-3k)/2-D_k(z), so for each actual preimage x

    full_cost(x)=(7k²-3k)/2 + prefix_cost(x)-D_k(Px).

This preserves the common-input coupling explicitly. It does not grant
flat cost fibers for this nondivisor prefix. Optimize/certify the residual
joint budget only if it advances the global problem; avoid spending turns
merely refining a quadratic example's linear term.

## Global task and next research focus

Retain the full scope and baselines: Poonen comparison lower
Omega(N(logN/loglogN)^2), Pratt O(N log²N), unrestricted moves lower
Omega(N logN). Worst-case O(NlogN) comparisons excluded; matching bounds
and move optimum open. Do not conflate average-case user's side question.

§347 fixed-seed balanced constructor remains unexcluded and lacks an
all-input upper. Original burst §345 and deterministic residue-targeted
§350/353 constructors rejected. Read352 before using351's corrected fold
rationale. §§357–363 do not themselves pay a small joint multiscale budget.

The new constructive lesson is a small number of actual boundary flags
PLUS a genuine same-input LOSS reserve, rather than four counts alone or
independent stage maxima. Next investigate whether an analogous reserve
survives rank/residue multiscale transitions of the remaining candidate.
The difficult requirements remain a uniform small state/potential across
growing boundaries, paid-prefix coupling, and summable unit costs. A
local certificate with O(k²) terminal value is not a near-linear schedule.
