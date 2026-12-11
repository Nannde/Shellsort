# Exact isolated-edge generator of the harmonic common-field cost

2026-10-19 root. Live analytic derivation, not a whole-color drift theorem.
The common-field initial estimate is proved in the joint balanced-threshold
note. The present identity isolates the genuinely unpaid remote terms.

For q vertical columns with distinct L_i<R_i, fix one nondecreasing cut
field t. A high-left erroneous source i has

    d_i = #{j>=i:R_j<L_i},   m_i = #{j>=i:R_j<t_i},
    f_i = C + H_(d_i)-H_(m_i),    H_0=0.

Correct columns have zero contribution; erroneous low-right columns use
the mirrored prefix counts. This note analyzes one source contribution
under isolated successful comparisons (k,j), k<j, L_k>R_j, each applied
separately to the SAME entry. It does not serialize them as a trajectory.

The sum of changes at i over all comparisons using source i is exactly

    d_i + (C-1)m_i.                                      HG1

Proof: its d_i inverse partners have numeric indices b=0,...,d_i-1.
For the m_i below-cut partners the source becomes correct, giving
C+H_d-H_m each. For the remaining partners b=m_i,...,d_i-1 its
new contribution is C+H_b-H_m. Summing uses

    sum_(b=m)^(d-1)(H_d-H_b)=(d-m)-m(H_d-H_m).

Now define for any numeric cut v

    U_i(v) = sum_(j>=i,R_j<v)
                 #{k<=j:k!=i, L_k>=v}.

Every isolated successful gate with source k!=i can only increase
a right key. It deletes one d_i candidate exactly when R_j<L_i<L_k,
and deletes one m_i denominator member exactly when R_j<t_i<=L_k.
Consequently the FULL isolated-edge generator of this source cost is

    G_i = d_i+(C-1)m_i
             + U_i(L_i)/d_i - U_i(t_i)/m_i.              HG2

A term with zero denominator is defined as zero: its U is also zero.
Strict inequalities at L_i are equivalent to the displayed weak ones
after excluding k=i, because all keys are distinct. Excluding k=i in
U is essential; its effects have ALREADY been included in HG1.

The mirrored low-right formula is identical after reversing position
and numeric order. Summing the first d_i terms across erroneous sites
pays at least the number of all actual inverse edges: each inverse
edge has at least one erroneous endpoint for a nondecreasing field.
The remaining signed remote terms cannot be discarded. They are
precisely where the common-field optimality or an additional reserve
must enter.

There is also an exact inverse-edge path representation of the whole
harmonic part. For every actual inverse edge (i,j), i<j, put

    wR_ij = 1 / #{h>=i:R_h<=R_j},
    wL_ij = 1 / #{h<=j:L_h>=L_i}.

Then

    F_t = C errors(t)
          + sum_inverse(i,j) [wR_ij 1(t_i<=R_j)
                               + wL_ij 1(t_j>L_i)].     HG3

This follows by expanding each H_d-H_m into its reciprocal ranks.
The threshold at a source pays a suffix-right rank exactly when it
lies below that competitor; the threshold at a sink pays a prefix-left
rank exactly when it lies above that competitor. A path running inside
the inverse rectangle contributes neither reciprocal term there, but
both endpoints are erroneous and its base cost remains. This formula
retains the remote visibility that a mere endpoint-classification
ideal would lose. No edge weights are recomputed at an independent
state: HG3 is an identity at one actual entry, and after a real pass
all weights must be recomputed at that same pass's actual output.

Whole physical colors contain disjoint comparators, but several of
them may alter the same remote d_i or m_i in a single phase. Their
harmonic differences are not the sum of isolated-edge differences.
No nonnegative batch rebate is assumed. A correct proof must bound
that exact correction jointly with HG2, retaining the same entry and
the one minimizing field.
