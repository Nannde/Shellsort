# Reverse-time deletions with all prices on one actual baseline history

2026-10-27 solo continuation of CD1--4. Unregistered, not Lean verified.
This supplies a fixed executable multi-deletion construction and removes
an input-compatibility ambiguity. It does not prove a new optimal order.

## RD1. A certificate is chosen before seeing the input

Start from a fixed baseline word G=(g_0,...,g_(p-1)). For every candidate
deletion i, its ORIGINAL baseline prefix must universally establish
2g_i and3g_i, so the g_i pass is matching on every original input.
This premise is available, for example, for parent-ready words.

Inspect positions from right to left. To delete a=g_i, choose a positive
proper divisor d of a such that in the CURRENT retained suffix, the
block from immediately after i through a retained d-pass consists only
of multiples of d. Keep that d endpoint. Remove a and record the exact
surviving block as the certificate. This rule uses only integer gaps and
the current word, never the input keys or an observed trajectory.

Earlier indices are still untouched at this step. Therefore the actual
state x_i at the deletion point is EXACTLY the original baseline state
on that same input. In particular the matching premise really holds,
although the final pruned word may fail to hold those parents there.
CD's common-endpoint proof applies to the current suffix certificate.
After the deletion its output at the retained d endpoint agrees with
the preceding word, so their arbitrary remaining suffixes agree as well.

This bypasses the unsafe argument that every later deletion should
inherit the ORIGINAL word's matching premise. It uses that premise
only when the prefix is still literally original in the comparison.
No final-word matching assertion is made.

## RD2. All replacement prices use a single original input history

On ONE original input x, run the baseline once. At each deleted index i,
record the actual a-pass fees w_i,c_i,s_i,R_i=w_i+s_i-c_i. For the
certificate's divisor d_i, compute D_i in the true d_i-parent intrinsic
rank metric between x_i and F_a(x_i), and X_i=D_i-w_i. CD proves

    0<=X_i<=2(a_i/d_i-1)N.

These quantities all come from the SAME baseline trajectory, even
though the common suffix used at the time of deletion has already
been altered. CD's bound is uniform over such suffixes. Summing its
true word-to-word differences telescopes to

    W_pruned(x) <= W_baseline(x)+sum_i X_i,
    C_pruned(x) <= C_baseline(x)+sum_i(X_i-s_i+R_i),
    scans_pruned = scans_baseline-sum_i s_i,
    TOTAL_pruned(x) <= TOTAL_baseline(x)
                     +2sum_i X_i-2sum_i s_i+sum_i R_i.     RD2

No incompatible intermediate maxima or fresh actual inputs appear.
For bounded divisor ratios these give uniform O(N) cost control per
deletion; for a growing number of deletions a useful shared sum bound
is STILL required. The baseline term is also real and must be accounted
for; its known quadratic-log fee cannot be made smaller by renaming it.

## RD3. Reproducible actual-word compiler and checks

scratch_root_oct27_reverse_cleanup_deletion.py implements the rule for
candidate ratios2and3. It tests both numeric descending smooth words
and descending2-adic columns with descending powers3 within a column.
Each original word is parent-ready. For each actual source it records
the full original prefix states, verifies every recorded shared module
endpoint, executes every successive pruned word by ordinary insertion,
and checks both the individual and summed W/C/scans bounds.

Ninety-six ordinary inputs through N256 passed448individual deletion
checks. For one N256 column-order input,27passes became13; actual moves
changed1191->1461, comparisons6094->3903, scans5106->2577. The coherent
cross price was792, removed scans2529, and original records121. These
are finite actual values, not worst-case maxima or asymptotic claims.

Pruning these examples keeps their support smooth, so the existing AW/MR
worst-moves obstruction is not evaded. Their purpose is to validate the
general substitution rule on real legal words, not to propose them as
the final improved family. RD also applies to an appropriate rough
parent-ready baseline, provided its ORIGINAL matching premises and the
retained suffix divisibility certificates are actually established.

The next substantive question is a construction with a useful joint
cross-price/signed-fee estimate, or a broader interleaving module that
does not force the already-excluded complete barriers. Neither is
assumed solved here. Main goal remains active.
