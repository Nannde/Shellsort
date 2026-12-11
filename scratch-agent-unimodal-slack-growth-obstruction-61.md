# Large inherited slack can grow by two gap units in one regular pass

Independent anchor_61 obstruction, 2026-10-11. This is not a point on the registered reflected triangular orbit. It shows why a proposed nonaccumulating slack inequality cannot be deduced from unimodality, reflection, and old stability alone. It does not contradict a small-core-slack invariant for the particular trajectory.

Take d=16, C=7, and an integer H>=10. Starting at the valley residue0, take the seven positive edge weights

    (1,H,H,H,H,H,1)

followed by the nine negative edge weights

    (2H,1,1,1,H-4,1,1,1,2H).

Their sums agree at 5H+2. Multiply every edge weight by16 and center the resulting height vector b at meanzero (valley value -40H-16). Add the reflected permutation correction pi_a-a, where pi_a=7-a for a<8 and pi_a=a for a>=8. The resulting affine vector v has distinct numerical residues, meanzero, exact v_(7-a)=-v_a, and cyclic unimodality. Its range is R=80H+18 and its strict falling-edge count is L=9.

Put p=32H+1 and q=p-32=32H-31, both1mod16. The entering v is p-sorted: the largest forward drop is32H-7<p. The only input periodic q-inversions are the two adjacent edges at residues7 and15, each having positive key span24. All k>=2 q-chain comparisons are ordered. Their complete swaps lower both peak-end values by24 and raise both valley-end values by24. The extrema move to residues6 and1, so the output range is R'=80H-10 and the strict falling-edge count becomes L'=11. The actual periodic pass costs exactly2, with energy drop96q.

Using the strict-edge slack S_p=pL-R and S_q'=qL'-R', we have exactly

    S_p=208H-9,
    S_q'=272H-331,
    S_q'-S_p=64H-322.

For large H this increase approaches2q, although the range changes by only28. In particular S_q'>max(S_p,2q+d(p-q)) once H is sufficiently large. Thus a generic bound S_next<=max(S_old,2q+dDelta) is false when the entering negative arm already has large slack. Two tiny positive endpoint edges can be swallowed into the falling arm without saturating its interior.

The long reflected triangular diagnostics instead have slack of about2q or less and a much more structured negative core. The obstruction therefore identifies the hypothesis needed by that possible proof: preserve the core and control endpoint shoulders, rather than treating any wide unimodal reflected vector as an interchangeable state.
