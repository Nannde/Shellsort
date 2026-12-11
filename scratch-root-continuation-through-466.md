# Root continuation through §466

2026-10-16. Main/ledger registered through §466, goal ACTIVE, no subagents. Safe aggregate has 1057 paired unique formula tags, 1080 matching hashes, zero controls/mismatches after the chapter-layer repair. Do not rerun older mutating registration drivers.

## §466 result

For coprime p<r, the affine periodic source
y_i = i - (r-1)((i+s) r^{-1} mod p)
is simultaneously p/r-sorted after one local rank normalization. Its Apéry-hole phase count is exactly p-(h r^{-1} mod p) for a hole h of <p,r>; target g sees only holes divisible by g, with weighted mean fee
sum_{h in H_{p,r}, g|h} (H-h)(p-(h r^{-1} mod p))/p.
A maximizing phase, repeated in increasing H-rank blocks, gives one ordinary all-size input. With H>=2pr and N>=2H, all retained p/r and all gaps>=H are genuine zero-move passes, while the target g pass pays the same actual fee in every complete block. The lower is on one history; no independently maximized phases are summed.

A fixed word''s first gap outside <p,r> can therefore be charged on one source while every earlier semigroup gap is held; arbitrary later suffixes only add moves. The implementation returns UNKNOWN when the finite source/phase limits fail, and NO_ESCAPE_CERTIFICATE when the word never leaves the semigroup. The genus is not an equal-weight lower: r=p+1 and g=pr-p-r leaves one high hole with weight 1/p.

Verification passed: 2790 semigroup/density cases, 549086 literal phase-distance tests, 162 full sources, 2077 interleaved passes, 45 arbitrary suffix histories, 5 gcd-robust complete-sort witnesses, 47 nonuniform-hole boundary cases, 4 honest UNKNOWNs and 2 certificate absences. New result is not Lean verified.

## §423/§424 audit status

The local §423 min-plus/basis identities and §424 shared-paid-prefix record identities are algebraically valid under their stated hypotheses. The model error is semantic: their generic band-closure fee cannot be treated as completed-sort suffix value. §425''s same-input suffix reversal is the authoritative correction. §466 keeps paid prefix and actual residual history, so it does not repeat that error.

## Main boundary

This closes the two-generator coprime gap in §465''s single-target gcd method, but it does not solve supports such as {1,2,3} or {2,3,5}, where every target can lie outside the gcd certificate for one pair yet no pairwise barrier may be summed across different sources. The next problem is a shared multi-generator Apéry/endpoint transport source for the first escape from an arbitrary retained semigroup, with actual traffic preserved across later passes. A general all-schedule O(N log N) construction or superlinear matching lower remains open; the uniform-random-original-input expected-total direction remains separate and open.

No466 onward theorem is registered.

## 467 working interface: record-low versus semigroup escape

A read-only independent check of the generic record-low branch used 13,520 random legal words for 12<=N<181. For each of 11,179 words with a strict record-low target g after a previous minimum H, the reverse contiguous H-block input held every earlier pass exactly, and the target pass matched
W=(floor(N/H))*I(H,g)+I(N mod H,g)
on all 44,421 prefix/target passes. No cross-block move occurred.

This gives an exhaustive interface split for a first new gap: if g<H, the block source is valid for any earlier gap set; if g>=H, it is not a record-low and must be handled by the same-modulus retained-semigroup retraction/signed-credit machinery of §433. The two branches must not exchange sources or add independently maximized costs. The check is a calibration of the already-proved block formula, not a new global lower bound, and is not Lean-verified.
