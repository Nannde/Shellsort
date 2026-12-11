# Actual-history audit and corrections to the recent resonance summary

2026-10-28. This turn repairs proof scope and supplies actual finite
executions; it is not a new complexity theorem. Authoritative corrected
sources are scratch-root-oct28-universal-resonance-dichotomy.md and
scratch-root-oct28-whole-suffix-service-boundary.md.

1. At the first-gap-below-d cut, a prefix gap equal to d has
   floor((g-1)/d)=0. The zero-allowance set need not be empty. It contains
   only d, so gcd(d,zero-allowance gaps)=d and the resonance application
   remains valid. Empty prefixes are valid too.
2. The arithmetic product cases are exclusive, not the resulting numerical
   lower bounds, which can both hold. The active-gap upper follows from
   c_g<=floor(A/2)-1 and is exactly g<=d floor(A/2), without a +1 loss.
3. On the SAME resonance witness, the prefix performs no moves but one
   failed key comparison per scan. Thus C_Q(x)>=B_prefix+R_move is safe.
   A previous statement requiring new root-record analysis even for this
   disjoint-pass lower transfer was unnecessarily restrictive. This does
   NOT justify C_Q>=B_Q+W_Q, which is false in general.
4. Let R_move=NdA/[8192(2G-1)] and S_scan=N log(d/16)/(2log A). If only
   the bare disjunction W*>=R_move OR B>=S_scan is retained, its universal
   TOTAL consequence is min(R_move,2max(0,S_scan)), at most NlogN/log32.
   Optimizing THAT scalar consequence cannot yield super-NlogN. Actual
   certified branches and compatible multi-cut arguments remain separate.
5. The WS summary's displayed WS4 was REVERSED and had a question mark.
   Its actual source says Phi_entry<=8(K-1) E I_entry/(nq)+3/(8K), not
   an upper bound on E I_entry in terms of Phi. Correct substitution gives
   the already existing small-gap suffix lower, but does not directly
   control signed refunds between TWO executions. That stronger wording
   is withdrawn. The source FS theorem is not changed or re-proved.

The fresh checker verify_root_oct28_resonance_actual_audit.py imports
no old constructor or checker. It uses integer collision bins, ONE rank
compression, literal standard complete insertion, and an independent
Fenwick inversion counter. It checked11 full ordinary source histories,
73 actual passes and8159447 successful moves. Cases include no prefix,
gap-d/repeated prefixes, active phase constraints, odd A, uneven N and
nonmonotone suffixes. Every prefix identity and its exact comparison bill,
source inversion lower, per-pass drop bound and same-witness C transfer
passed. Another75 integer-arithmetic cases check the precise branch/floor
boundaries. These counts replace none of the old finite evidence; the
new result has its own JSON and explicit scope.

The prior arithmetic-only synthetic audit did not execute any constructed
input and used floating ceil/log. It cannot support an actual-orbit claim
by itself. This new audit supplies that missing finite evidence, while
the all-size resonance theorem still comes from the OLD source proof.
No final Shellsort optimum or new universal superlogarithmic move lower
has been established. Goal remains active; next progress must preserve
word-specific branch geometry or move to a genuinely stronger mechanism.
