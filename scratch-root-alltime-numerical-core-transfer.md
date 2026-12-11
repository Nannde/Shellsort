# Central numerical keys agree for every pass, without a temporal margin

2026-10-14. Root continuation after§344. This strengthens the finite
realization interface for bounded infinite integer lifts. It uses standard
threshold commutation and constant ordered padding; these are not claimed
as new tools. No Lean verification. The pass-count-independent central
trace statement is analytic, not inferred from finite experiments.

## The precise numerical interval

LetX:Z->Z be a bijection with|X_i-i|<=V for an integerV>=0. Restrict
the same raw keys to0<=i<N. Run ANY one fixed finite positive gap word
on the finite restriction and on the canonical infinite complete-chain
sorting operator. Order, repetitions and pass count are arbitrary. Each
infinite complete pass is the canonical chain sort defined by each key's
finite inversion partners; numerical
thresholds commute with it. In the periodic affine case this is exactly
the established canonical fold, not a different algorithm.

For EVERY original numerical keya with

    V <= a < N-V,

its physical position agrees in the finite and infinite execution at
every complete checkpoint of the whole word. All these keys are present
in the finite restriction initially, by boundedness and the bijection.
Rank-compressing the finite array preserves their physical histories and
all key comparisons, though their finite rank labels may differ froma.

The protected interval is in numerical keys, not positions. No assertion
is made that the entire finite array equals a periodic output or that
finite whole-word cost equals its periodic density. Boundary keys may
contribute additional moves and comparisons.

## Proof by the same binary threshold throughout the word

For integerb in[V,N-V], use the LOW fieldL_b(i)=1[X_i<b]. Fori<0,
X_i<=i+V<=V-1<b, soL_b=1. Fori>=N, X_i>=i-V>=N-V>=b, soL_b=0.
Thus the original infinite field is exactly the finite field with constant
left1/right0 padding, for every suchb.

A complete q-chain sort commutes with comparison at this SAME threshold.
The padded binary q-chain has an infinite low prefix and a high suffix;
its sorted cutoff is determined by the number of low bits in its finite
intersection. Sorting the finite intersection and leaving constant exterior
bits gives exactly this canonical infinite binary output. In particular
the output still has left1/right0 padding. This remains true at every
later pass, independent ofq, its gcd, earlier gaps or the word length.

Induct on the actual word: finite paddedL_b and infiniteL_b coincide at
every checkpoint. For keya in[V,N-V), bothb=a andb=a+1 are permitted;
the differenceL_(a+1)-L_a is its one physical position indicator. The
positions therefore agree. No evolving per-pass locality radius is needed.

For completeness, the canonical infinite threshold sort is well-defined:
bounded lifts have only finitely many inversions involving any key in a
q-chain. Its sorted position is its input position plusq times (smaller
keys to its right minus larger keys to its left). Equivalently each
threshold is a finite perturbation of an ordered step and its charge
determines a unique cutoff. These descriptions commute and match finite
chain sorting with constant padding. The argument does not redefine the
infinite operator to force agreement.

## Actual move lower transfer

At an infinite checkpoint, consider any set of q-chain inversion pairs
whose TWO original numerical keys lie in[V,N-V). Each pair has exactly
the same two physical positions in the actual finite checkpoint. Hence
it is also a finite q-chain inversion. Standard complete insertion makes
one successful shift for each input chain inversion. The finite pass fee
is therefore at least the number of these protected pairs.

Sum these protected pair counts across actual stages on the SAME source.
This gives a genuine full-word finite move lower. It does not bound the
unprotected boundary fees above, or transfer periodic upper bounds. It
also does not allow choosing different protected sources at different
stages. The comparison lower follows fromC>=W for actual insertion.

## Relation to the old margin and verification

The earlier4PV physical locality margin remains a correct conservative
interface. It is not necessary for this numerical-core lower: the binary
initial padding equality persists for the entire word. Non-bijective raw
keys or an attempted full finite upper require separate handling and
are not covered by this statement.

Discovery probe `scratch-root-bounded-lift-core-trace-probe.py/json`
checked292 finite literal histories,17812 checkpoints and1901614 central
key positions against the read-only periodic kernel. These are diagnostics;
the separate independent verifier uses direct pair counting, binary cutoffs
and finite literal execution, and the all-word proof is the induction above.

Completed independent audit:192 periodic raw-source literal histories,
5376 actual checkpoints,477288 central original-key positions,4309200
binary threshold coordinates,258540 exterior padding coordinates and95695
protected actual inversion pairs. Arbitrary numerical residue permutations
and nonzero conserved drift are included. A separate100 finite-support
infinite-permutation histories check50862 central key positions against
large aligned physical extensions, without a periodic kernel. No candidate,
discovery, affine kernel or old verifier imported. Every job exited0.
