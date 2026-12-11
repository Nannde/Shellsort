# Exact fractional inversion loads for the coupled contraction bank

2026-10-27. Root identity for the new CB common-input bank. No general
service bound is asserted. This replaces a redundant comparator-network
charge with exact entry inversions of the actual complete insertion pass.
Unregistered, not Lean verified.

2026-10-28 scope correction: CI1--3 remain exact identities, but the
universal same-original-law service target in CI4 is now RULED OUT by
the existing519.1 random-word theorem and finite Fubini. See
`scratch-root-oct27-universal-law-fixed-word.md` and the lower lane's
common-law quantifier correction. It is not an open constant-factor
payer on that fixed CB law: some fixed complete word has O(nlogn)
mean TOTAL on the law. A worst-case lower must permit a hard input or
law depending on the whole prescribed word. Historical CI4 below must
be read with this correction; no identity is withdrawn.

## CI1. Whole-pass cancellation at one actual runner

Take any two real arrays A,B of the same finite length and a fixed g.
For a real thresholdz and an actual g-runnerR define

    P_R(z)={i inR:A_i<=z<B_i},
    M_R(z)={i inR:B_i<=z<A_i}.

Write p_R,m_R for their cardinalities. The threshold representation of
absolute differences and the sorted endpoints give exactly

    ||A-B||_1-||F_g A-F_g B||_1
       =2 sum_R integral min(p_R(z),m_R(z)) dz.         (CI1)

Before sorting the binary low indicators disagree atp_R+m_R sites;
after sorting each runner has only the disagreement due to the DIFFERENCE
of its two low counts, namely|p_R-m_R|. Their difference is2min.
This proof concerns actual complete-pass endpoints. It does not assume
the two adaptive insertion executions use a common comparison trace.

## CI2. Every fractional pair has exactly one actual inversion owner

When p_R m_R>0, use min(p_R,m_R)=p_R m_R/max(p_R,m_R).
Enumerate ALL unordered opposite-sign pairs of sites in that runner,
giving each weight1/max(p_R,m_R). For a pairi<j:

* i inP,j inM implies A_i<=z<A_j and B_j<=z<B_i;
  thus B, and only B, has the entry inversion(i,j).
* i inM,j inP implies B_i<=z<B_j and A_j<=z<A_i;
  thus A, and only A, has the entry inversion(i,j).

Ties on finitely many thresholds do not affect the integral. Hence
CI1 has an EXACT fractional expansion over true entry runner inversions
ofA andB. These are precisely the pairs counted by the actual successful
shifts of their complete insertion passes. Extra comparisons in a fixed
sorting network play no role. No matching premise is required.

## CI3. Exact same-original-law charge, with normalization explicit

Use CB's uniform original parameter spaceOmega and its perfect matching
of samples for every parameter bitd=(j,l), with amplitudeqDelta_d.
Keep every original matching through the full ACTUAL common word.
At the current pass entry, for a sampleE and one of its actual runner
inversions e=(i,j), define

    L_E(e)=sum_d integral 1{E owns this opposite-sign pair for its
                  ORIGINAL d-neighborF at thresholdz}
                    /[qDelta_d max(p_R(z),m_R(z))] dz. (CI2)

A term with no opposite signs is0. The sample arrays in this formula
are their actual CURRENT arrays; the neighbor map remains the original
parameter-bit involution. Both orientations give the same runner counts.
Each pair in one matching has probability2/|Omega|. Combining that
factor with2 inCI1 gives the exact CB bank identity

    Phi_before-Phi_after
        =(4/n) E_(E uniformOmega)
                    sum_(e inInv_g(A_E)) L_E(e).      (CI3)

The cardinality ofInv_g(A_E) equals ACTUAL W_g(A_E). This is an equality
for a whole complete pass on the finite original arrays, with all sample
correlations and finite endpoints retained. It holds after arbitrary
previous rough passes, sinceCI1--2 hold for arbitrary current arrays.

## CI4. The remaining repeated-charge obligation is now explicit

CB's desired service bound would follow from

    E sum_(actual entry inversions e) L_E(e)
         <=C[n+E W_g]/4.                            TARGET, UNPROVED

Large opposite-sign populations discount each pair through1/max(p_R,m_R).
If they become sparse, a single inversion can receive contributions from
many original parameter couplings and resolutions. The common marginal
law by itself does not control that accumulation. A bound on the loads,
or a true whole-history extra credit for producing such sparse errors,
is still required. CI3 is not that bound and is not a new final lower.

## Independent exact check

The new companion checker integrates over the finite combined set of
integer raw values, using exact rational interval lengths and weights.
It separately sorts real runners, counts actual insertion moves, and
verifies the unique inversion owner and full load identity. It carries
the original sample-pair matchings through actual mixed complete passes;
it does not resample pairings or assume affine outputs. Old validators
and CB's own audit are not run or overwritten.

Fresh independent run completed:18 whole-law passes,1230 coupled pass
instances and21980 fractional opposite-sign site pairs were checked
exactly, over K2/3/4 on finite arrays oflength4q. These shorter lengths
are used ONLY to test CI1--3, which hold at every finite length. They
are not substituted for CB's much larger common N in its small-terminal-
bank lower-bound construction. No load upper bound was inferred.
