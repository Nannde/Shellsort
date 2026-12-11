# Root continuation through section423

2026-10-14. Supersedes through422. Previous goal turn is PROGRESS:
new exact generator marginals and explicit correction of an invalid
comparison upper, with an independently executed literal counterexample.
Main unrestricted matching moves/comparisons and secondary uniform-INPUT
expected TOTAL O(N log N) remain OPEN; goal ACTIVE. Work alone, no agents.
No concrete Lean/high-school guides; new results not Lean-verified.

## Authoritative frozen state

- Main through423, ledger274; README/roadmap synchronized, with prominent
  correction notice at their fronts.
- Safe aggregate scratch-root-sections-174-423-audit.json:830 paired
  unique tags,907 matching hashes,zero controls/mismatches.
- Registrations through423 succeeded. NEVER rerun registration scripts.
- Registered notes, verifiers, JSON audits/labs are frozen. Standalone
  verifiers may overwrite frozen outputs; don't routinely rerun them.
  Safe aggregate: python verify_registered_sections_root.py.
- No424 drafted/registered. No live process. Verifier423, registration
  and final aggregate all completed terminal exit0.

## Critical correction superseding422

Section422.4, source note equation422.2 and through422 checkpoint's total
package comparison upper are INVALID: they omitted actual acquisition
excess E_A for the q/q+1 prefix A. Correct formulas, with
E_A=C_A-[(N-q)+(N-q-1)]>=0, are

    N>2H/all gaps>=2H held: C_(A,B)<=P+E_A+floor(N/2)|B|;
    N=2H:                 C_(A,B)=P+E_A.

E_A<=W_A is a transfer bound, not payment of W_A. Literal counterexample:
N7,Hq2,t1,x=(0,1,2,3,5,6,4), all gaps>=4 held, basis empty. gap2 W1/C6,
then gap3 W0/C4. Total10 exceeds old upper9; E_A1 corrects it.

422 basis, scan identities and basis-only matching bounds remain valid.
The old verifier checked only these and never checked the wrong total
upper; its pass did not certify that upper. Frozen history is preserved;
423's explicit correction takes precedence. Also correct removal count:
adding q+1 relative to q alone removes min(t,q-1) obligations at H=tq,
not q-1-t. The latter is the number remaining when t<q-1.

##423 exact new generator marginal interface

Frozen files:
- scratch-root-apery-marginal-update-and-422-correction.md
- verify_root_apery_marginal_update_and_422_correction.py
- scratch-root-apery-marginal-update-and-422-correction-audit.json

Retained S with q=minS; new legal g>=q leaves minimum unchanged.
Apéry thresholds w_r (infinity allowed), S'=<S,g>,m=q/gcd(q,g):

    w'_r=min_(0<=k<m)[k*g+w_((r-k*g) mod q)].

This is standard min-plus arithmetic, not claimed new semigroup theory.
Any representation with k>=m can discard m copies while preserving
residue and lowering value. Actual membership queries are below N.
If g<q rebase the minimal window; the old q-window is not necessarily
minimal, even though the arithmetic membership update still works.

For N>=2H>=2q, e_r is the representative in[H,H+q). Exact420 basis scan:

    V_(N,H)(S)=sum_r(N-e_r)[e_r<w_r];
    D_g V=V(S)-V(S')=sum_r(N-e_r)[w'_r<=e_r<w_r]>=0.

g+newbasis vs oldbasis mandatory scan difference is(N-g)-D_g V.
At N=2H each basis total comparison is its scan, so for EVERY held entry

    C_(g,B_S')(x)-C_(B_S)(x)=C_g(x)-D_g V(S).

Thus actual acquisition cost is retained exactly in a local comparison.
Both options close the generic band but have potentially different
outputs/retained orders, so later common suffix fees may differ. For
N>2H additional same-history basis move terms cannot be dropped.

## Complementarity boundary

Saving need not be submodular: S=<4>,N20,H10,B={10,11,13},weights10/9/7.
V_empty26,V_6=16,V_7=17,V_6,7=0 because13=6+7. Marginal6 initially10
but17 after7. F6+F7=19<26=F6,7+Fempty. Subtracting modular acquisition
scan prices keeps the violation. Scaling q4d/H10d/N20d/g6d,7d leaves
unreachable residues unchanged and gives violation7d for all d>=1.
No general submodular-greedy guarantee without an additional premise;
not a proof that all greedy strategies fail or any final complexity lower.

Audit423:7260 independent generator updates;17963 LEGAL priced window
marginals;10396 ALLsmallheld-entry actual local comparison identities;
82184 corrected actual package bounds;1 literal old-upper counterexample;
64 scaled complementarity witnesses;1152 corrected removed counts.
All pass. Proofs all-size via min-plus and420, not finite extrapolation.

## Main direction next

Return to affordable prefix acquisition and actual rank/residue traffic.
The exact local net fee C_g-D_gV is now available; the missing estimate is
an analytic all-input bound on C_g and later output-compatible costs across
scales. Update S after EVERY actual pass including basis passes. Summing
marginals computed at several unchanged hypothetical base semigroups is
not one actual history. Large positive/negative local savings alone don't
certify a full sorting budget. Preserve deterministic ALL-input word
selection, arbitrary word scope, and comparison transfer obligations.

Secondary uniform-INPUT costs may average this identity only under actual
prefix pushforward;421 rules out a free uniform-image reset. Fullsupport
WORD random means are different and have quadratic scans. Keep the
user's average-case extension in goal addendum/front README/roadmap.
Main Poonen--Pratt matching gap and arbitrary-pass move optimum remain
open; do not mark complete or blocked merely at a checkpoint.
