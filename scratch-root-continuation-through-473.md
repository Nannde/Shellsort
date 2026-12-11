# Root continuation through §473

2026-10-16. Main/ledger/README/roadmap registered through §473; goal ACTIVE. Safe aggregate: 1081 paired unique formula tags, 1090 matching hashes, zero controls/mismatches.

## §473 high-first profile stitching

If the first gap q=2r+1 satisfies the stronger condition m+r<2q, equivalently q>(2m-1)/3, then the first fold has only d=0 or d=1 on the finite window. For suffix profile B=A_Q:
A_(qQ)(e)=B(e) for e<=r;
1+B(q-e) for r<e<q;
1 at e=q;
1+B(e-q) for q<e<=m.
This exact four-piece profile gives all prefix sums and the §273 worst functional V on the same history. The weaker q>m/2 condition is insufficient because d=2 can occur.

Verification passed 4,956 exhaustive profile/function cases and 9,991 random suffix cases. An initial verifier failure exposed the missing d=2 boundary and was corrected before registration. New result not Lean verified.

## Current frontier

Sections 470–473 now provide exact quotient fee, residual multiplicity, high-q pair lower, and high-q profile-to-V stitching. The remaining task is to extend profile stitching through d>=2 layers and derive a cross-scale lower or upper for V, preserving comparisons and signed deficits. Main unrestricted matching and uniform-random-input expected TOTAL remain open.

