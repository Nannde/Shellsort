# Independent large-period collision falsification run

2026-10-28. Completed finite experiment only. No new all-size lower bound
is proved here, and no conjecture is promoted to a theorem.

The current sufficient conditions are TC3 (maximum record-fiber bound)
and the weaker PS4 (late-layer same-record pair bound). This run tries
to falsify them on larger actual CT histories using an independent trace
representation, rather than appending another equivalent condition.

## Representation and exactness

Each token carries two unsigned64-bit masks: moved marks every pass
where it moves; right marks those where its motion is to the right.
The remaining moved bits denote left motion. Thus the ordered pair of
masks is an injective representation of the COMPLETE signed record,
provided the band has at most64 passes. This is explicitly checked.
The test range stops at m20; it does not truncate longer records.

Masks travel with the actual token during each simultaneous matching
swap. Equality classes are formed by exact equality of both64-bit words,
not by a hash. The total popcount of moved equals twice the move bill,
and right is verified to be a subset of moved. Each matching's endpoints
are checked disjoint. All operations use integer states and gaps.

The vectorized residue computation takes low m bits, with R=2^m. For
any intermediate inverse multiplication, reduction modulo2^64 before
masking does not change reduction modulo R. State entries themselves
are within the previously proved O(R²) bounds, within signed64 range
for the stated m<=20; collision dot products are at most R²<=2^40.
The implementation is not licensed for arbitrary larger periods.

The script checks m4,7,10 against the existing scalar token-label
implementation's saved actual moves, maximum fiber and collision counts.
All21 overlapping layer cases agree. It then checks the selected larger
periods m13,16,17,18,19,20, all layers1<=k<=m. It does NOT claim that
every integer m between the endpoints was executed in this run.

## Completed outcome

The persisted status is COMPLETED. Neither TC3 nor any applicable PS4
condition fails in the selected cases. At m=k20:

    R=1048576,
    band moves=10021860,
    distinct complete records=1001556,
    maximum record fiber=2,
    same-record ordered pairs=1142616.

These are periodic orbit computations. They do not represent an ordinary
finite array of length1048576, because that period is attached to a raw
source with larger displacement; the separate RF theorem handles finite
embedding once a periodic uniform lower is proved.

The script saves completed sizes incrementally as PARTIAL and changes
the status to COMPLETED only after every requested size finishes. No
resource cutoff or partially generated word is treated as a certificate.
The final JSON includes all per-layer results and actual wall time.

## Proof boundary and next action

No additional brute-force enlargement is justified by this run alone.
It found no counterexample, but that is not a proof that collisions stay
bounded uniformly. The outstanding obligation is still a structural
bound along the actual late-layer CT states, keeping their phases and
charges. Earlier counterexamples to per-layer halving and monotonicity
remain valid and are not erased by these larger successful cases.

The all-size identities and finite transfer already available would
apply if PS4 (or another sufficient uniform estimate) is proved. This
experiment supplies no such proof and does not change the best known
unrestricted upper/lower bracket. The goal remains active and incomplete.
