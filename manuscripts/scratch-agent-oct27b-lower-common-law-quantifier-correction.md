# Quantifier correction: no fixed common law can force super-N-log-N mean cost

2026-10-27. Immediate lower-route correction after independently rereading
the existing sections 517--519 and the 518--519 proof audit. No old audit,
frozen registry, goal, shared handoff, index, or source is changed.

## QC1. The finite minimax implication of the existing random-word theorem

Section 519.1 constructs a finite-support, input-independent random word
distribution R_N such that EVERY support word really sorts EVERY ordinary
permutation, and

    sup_(x in S_N) E_(w in R_N) TOTAL(w,x) <= c N log(N+1).

Here TOTAL includes actual successful shifts, actual comparisons, and
actual root scans; the complete final gap one and all finite boundaries
are already paid by 519. No reordering of a sampled word is allowed.

Let mu_N be ANY fixed probability law on ordinary original inputs. It
need not be uniform, computable, product, or schedule-oblivious in how it
was originally described; once fixed for this assertion it is independent
of the word sampled from R_N. Finite Fubini gives

    E_w E_(x in mu_N) TOTAL(w,x)
       =E_(x in mu_N) E_w TOTAL(w,x)
       <= c N log(N+1).

Therefore SOME actual fixed sorting word w_mu in the finite support obeys

    E_(x in mu_N) TOTAL(w_mu,x) <= c N log(N+1).      QC1

For an arbitrary law this is an existence statement. If mu has finite
rational weights, one may define w_mu to be the lexicographically first
exact mean minimizer over that support; it is computable by finite
enumeration, with no claim of efficient offline synthesis. Every selected
word remains fully input-independent at execution time.

Thus, under the already established 519.1 theorem, NO fixed common
original input law can prove an all-fixed-words expected lower of
omega(N log N). In particular it cannot prove Omega(N log^2 N),
Omega(N log^2 N/loglog N), or any other super-N-log-N order.

## QC2. Exact impact on this continuation's proposed lower bank

The original CB Walsh law has N=64 K^2 2^(3K), so log N=Theta(K). The
initial bank K(K-1)/2, terminal <=1/(8K), and all-history monotonicity
remain correct. AK, KA, KP and KV remain correct mathematical lemmas.
Their proposed universal actual-fee export was nevertheless impossible:
QC1 applies to the ORIGINAL complete 2^K-pattern Walsh law itself.

It also applies to ANY immutable random permutation pi of those residue
patterns, whether conditioned on pi or averaged over an original pi law.
Making a stronger schedule-independent input law does not evade QC1.
The short-period collapsed-column counterfamily is therefore only an
additional structural example; full joint Walsh independence is NOT a
sufficient repair of the universal fixed-law service target.

In the collapsed-column note, statements that a service theorem “must
use full joint independence” were necessary-condition diagnostics for
the then-proposed target. They must NOT be read as saying full joint
independence makes the universal target possible. QC1 rules it out.

Likewise a nonnegative carried localization correction cannot repair the
all-word O(1) service bound if its total initial-to-final credit is
o(K^2). Summing such a bound on QC1's fixed mean-cheap word would still
contradict the exact K-squared CB demand. A valid correction would have
to supply the missing Theta(K^2) credit, in which case it would no longer
yield the intended super-N-log-N lower on that common law.

## QC3. Independent proof dependency review and its limits

This continuation independently reread the mathematical sources
scratch-root-dense-band-digit-drift.md (517),
scratch-root-binary-large-sieve-drift.md (518),
scratch-root-logarithmic-mean-shellsort.md (519), and
scratch-root-518-519-proof-audit.md. It rederived the critical bounds:

* 517's binary lag-inversion contraction uses sorting the original and
  a translated copy with the same actual runner operator; it charges
  energy/span, not unit insertion moves.
* 518.2's Fejer dual row sum gives an absolute finite separated-frequency
  constant. The restricted estimate splits at L, sqrt(M), and Lsqrt(M);
  its middle-shell count is O(log L), independent of full input span.
* The 518 high primitive denominator weights give a summable
  (log R)/R moment term and an O(hm) mass term. Low denominators transfer
  to the same input at fixed T, where 517 supplies positive drift.
* 519's deterministic temperatures and independent pre-input gap samples
  preserve the energy induction. Actual W_g is bounded by the real
  entry footrule/energy, C<=W+B, scans are retained, and final gap one
  is paid by the terminal expected energy.

No specific error was found. This is independent internal proof review,
not external peer review or Lean verification. If a future concrete
failure in that dependency chain is found, QC1's conditional application
must be revisited; no such failure is asserted here. The Fubini argument
itself is exact and finite and does not depend on those analytic details.

## QC4. Correct next quantifier for a worst-case lower

The intended unrestricted deterministic worst-case target has the form

    for EVERY fixed sorting word w, THERE EXISTS x_w
      with TOTAL(w,x_w) large.

One may equivalently seek a law mu_w chosen AFTER the fixed word is
specified, or a pointwise adversary construction producing one original
input from the entire given schedule. Its law/input then follows the
entire actual history unchanged. Rechoosing conditional laws or
resampling residue layouts at successive prefixes remains invalid.

The route must now use how the complete prescribed schedule constrains
its hard input, rather than prove a stronger universal common-law
assertion contradicted by QC1. No main matching lower has been obtained.
