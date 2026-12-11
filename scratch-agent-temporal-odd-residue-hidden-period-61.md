# Bounded odd-residue mixers do not uniformly contract all affine lifts

Take the reflected affine source of true dyadic period (g=4), repeat it in an
advertised window (d\in\{8,16,32,64\}), and apply alternating gaps

\[
q_s=M-d+s,qquad s\in\{3,5\}.
\]

Modulo the hidden period four, these residues are (3\equiv-1) and
(5\equiv1). Every fold therefore remains period four. For (M\gg d^2), each
gap differs from the corresponding unit-residue normalization by only (O(d)),
so the exact fold loses only (O(d/M)) relative energy per bounded number of
mixing rounds.

The verifier carries the same period-four state through four alternating rounds
for (d=8,16,32,64) and (M=2^{20},2^{24}). The smallest observed energy ratio
is (0.9997749), and the ratio tends toward one as (M) grows. This is an exact
hidden-period obstruction, not a near-triangle approximation.

Thus adding the bounded odd set \\{3,5\\} cannot produce a uniform contraction over
all affine phase lifts or all hidden dyadic conductors. Any temporal criterion
must exclude growing common conductors (or use a residue set with no nontrivial
common (\pm1) conductor), and must still account for nonperiodic affine states.
The audit makes no full-word complexity claim.
