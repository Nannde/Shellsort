# Frontier mask inequality: optional diagnostic, not a complexity bottleneck

Scope correction (2026-10-28): for SORTING words in a product alphabet,
paid completion before final 1 already transfers the full-grid lower to
every mask. See scratch-root-oct28-product-mask-completion.md; the fixed
2/3 case was already AW10/MR section 5 on October 19. The stronger
claim below also considers incomplete words without 1 and remains
unproved, but it is not needed to exclude sparse sorting masks.


Let (A,B\ge2) be coprime, (R=A^m), and use the full rectangle
frontier source with (K) columns of height (m).  The proved frontier
theorem says that a maximal-cell order of the full rectangle pays exactly

\[
\text{base}=A^{m-1}\ell(A,B)
\]

per cell and reaches the corresponding smaller frontier after each pass.

The following extension is under investigation:

> For every selected cell mask in the rectangle, in every execution order,
> total periodic successful moves from the full source are at least
> `base * number_of_selected_cells`.

This would be a route beyond Ferrers masks.  It is not a consequence of
ordinary inversion monotonicity alone: nonmaximal passes can remove future
cell activity, and no independently chosen pass maxima may be summed.  A
proof must assign the removed frontier activity to actual moves on the same
history, with a uniform multiplicity bound.

`verify_root_oct28_frontier_mask_submodularity.py` is a saved diagnostic
audit.  It checks every nonempty 3-by-3 mask for bases (2,3) and (3,2), with
two sampled orders per mask, and 1,500 random 4-by-4 masks for each base
pair.  Every checked history satisfies the candidate inequality, with
minimum ratio 1.  These finite checks are not a proof and are not entered as
a new asymptotic lower bound.

The next proof obligation is an exact atom/no-free-removal statement for a
nonmaximal cell pass, including the frontier inventory it destroys.  Until
that is established, arbitrary non-Ferrers masks remain open.

