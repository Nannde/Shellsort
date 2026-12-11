# Independent ordered q-chain hull audit

2026-10-11. PASS. This is the human-readable audit of a new independent proof/verifier/JSON set. The files listed below are frozen after their successful finite verification and hash capture. No old frozen file, main manuscript, or index was edited; no Lean source or high-school guide was read.

## Reviewed mathematical scope

For integer H>=0, integer R>=ceil(N/q), and positive integer b with lambda q=-b mod g, every complete q-chain meeting E_H lies in E_(H+b(R-1)). An unaffected input chain has identical sorted output, so Q_qy and Q_qx differ only in this hull. The inversion statistic is counted on fixed physical d-pairs before and after the q-pass. Its edit transfer is

    |Delta I_d(y)| <= U_src
       +(C(H)+C(H+B))(ceil(N/d)-1)
       <= U_src+2(2H+B)ceil(N/g)ceil(N/d),

where B=b(R-1), C(T)=min(N,min(g,2T)ceil(N/g)), and U_src>=|Delta I_d(x)|. The whole bound can additionally be capped at the exact total pair count P_d=d a(a-1)/2+t a for N=ad+t, 0<=t<d.

The proof handles H=0, R=1, q>=N, g=1, odd/even g, noncanonical b, truncated q-chains, nondivisible N/g, and full-circle hulls. Real boundary estimates require integer rounding; the displayed coefficient uses an integer H. When H>=ceil(g/2), the boundary is already full and does not give a localized support estimate.

The explicit ordered-source formula with the denominator dg assumes gcd(d,g)=1 in addition to gcd(lambda,g)=1. The abstract transfer uses only the latter. For arbitrary d the note separately proves the period d(g/gcd(d,g)) replacement; that generalized source formula is an analytic statement and is not included among the source finite checks below.

## Finite verification evidence

Execution: `python verify_agent_ordered_q_hull_61.py`, exit code 0. Standard library only; no old verifier imported, no project mathematical file read by the script.

| Check | Count |
|---|---:|
| Geometry parameter cases | 402,400 |
| Complete q-chains | 3,160,179 |
| Exact color fiber checks | 4,003,486 |
| Ordered source instances | 17,226 |
| Explicit source I_d bounds, gcd(d,g)=1 | 211,542 |
| Exhaustive boundary-confined input permutations | 59,816 |
| Seeded larger boundary-confined permutations | 400 |
| Edit transfer and fixed-pair bounds | 419,089 |
| Full-circle hull cases | 357,840 |
| Empty-boundary cases | 58,027 |
| Cases with N mod q != 0 | 296,215 |

The JSON audit states each exact finite domain. The seed is 611011. Exhaustive geometry uses g<=13 and N<=20; source instances use g<=13 and N<=22; every boundary-confined permutation is exhausted for g<=7 and N<=5 at the stated H values. Larger deterministic cases use N<=80, g<=41 and include inflated R and noncanonical positive b. All tested edit instances include every d from 1 through N+2, so d>=N cases have zero pair count as required.

The verifier also gives the elementary real-width counterexample g=5,h=0.2: the boundary contains one color, exceeding 2h. This is a rounding warning about a count used in the derivation; it is not claimed to refute the final transfer for arbitrary real parameters.

## Frozen hashes and limitations

| Artifact | SHA-256 |
|---|---|
| scratch-agent-ordered-q-hull-61.md | `ac2e0e3a471a7ebc494547d376260ceb90476e92c431d75537f9501fef090e06` |
| verify_agent_ordered_q_hull_61.py | `b881f18aa7b331835a605801d95a60f7264ca5abccef9910efb942a9dcfbb6ad` |
| scratch-agent-ordered-q-hull-audit-61.json | `73071351e2baa9bed4db5f086945c9fe69f4e6ad3c47e3da38f91a13f43acecf` |

The hash of this audit note is supplied with the delivery, since it cannot be embedded as its own hash. Finite checks supplement the independent general proof. The improvement is conditional on a small boundary regime: with H=Theta(R log R), fixed b and H+B=o(g), the generic AR edit correction loses a factor of order R. The note does not supply any new H bound, actual word certification, spectral/AL3 certificate, full-word cost bound, or optimal complexity claim. No schedule selection conclusion is inferred from the full-circle cases.
