# One original pays both axis record sums: corrected inverse-source proof

2026-10-28. This replaces the earlier version of this note.

**Correction and provenance.** RT9 gives a largest-dyadic-jump lower, not
a sum over dyadic jumps. The earlier BA2 formula did not follow from RT9,
and its checker used a source that was not generally 3-sorted. Passing
block-additivity tests did not verify BA2. The corrected argument below
uses CI1--CI8 in scratch-root-oct28-coprime-column-inverse.md for BOTH
axes. Rank-separated stitching and the exact comparison correction are
the existing §486 theorem, not a new stitching principle.

Fix N>=180 and ONE input-independent word w of Pratt gaps containing 1,
with arbitrary order and repetitions. Set n3=floor(N/2), n2=N-n3.

## BA1. Extract actual record chains before defining the sources

For a block of length n, select one of (A,B)=(2,3),(3,2).
Let P be the largest power of B such that 10 A P<=n.
Starting at the virtual threshold P, retain precisely those requests
which are pure powers of B and are strictly smaller than the previously
retained threshold. Since gap 1 occurs, the record chain ends at 1.
Write its reverse as

    1=q_0<q_1<...<q_p=P,    D_j=q_(j+1)/q_j.

The full ORIGINAL word is used in this extraction. Requests >=n are
locally vacuous. Every other Pratt request is either a multiple of A
or a power of B, so these are exactly the cases considered in CI5.

Put J_B=sum_(j=0)^(p-1)(D_j-1). The input may depend on w, which is
allowed for a worst-input lower. It is fixed before any pass executes.

## BA2. Build one genuine inverse history for every record chain

Start Y_0(i)=i on all integers. For j in ascending order set

    T_j(i)=i+q_j[(D_j-1)(A-1)/2
                    -(D_j-1)(q_(j+1)^(-1)i mod A)],
    Y_(j+1)=Y_j composed with T_j.

The modular inverse exists. The centered constant is integral because
A and D_j are coprime. CI1--2 prove that T_j permutes each q_j-runner
with zero flux, that Y_(j+1) holds A and q_(j+1) order, and that one
actual q_j-sort sends Y_(j+1) exactly to Y_j. Its fee per A-period is
ell(A,D_j), independently of the endpoint Y_j, with

    ell(A,D_j)>=(D_j-1)floor(A^2/4)/2.

Also |Y_p(i)-i| <= (A-1)(P-1)/2. Restrict Y_p to n original sites
and rank these n distinct values ONCE. CI4's finite boundary proof
applies because n>=10AP: conductor trim sums to less than 4AP and
at least half the periodic fee remains in the protected interior.

Consequently this one finite ordinary source z satisfies

    W_w(z) >= n/(2A) sum_j ell(A,D_j)
           >= n floor(A^2/4)/(4A) J_B.          (BA1)

Every A-multiple request is permanently inert. Every nonrecord B-power
is at least the current B-record and is its positive multiple, hence
is inert too. These assertions use preservation of held orders after
complete passes. No state is installed midway through the word.

## BA3. Stitch the two actual inputs, with the correct finite constants

Use (A,B,n)=(2,3,n3) on the left and (3,2,n2) on the right.
Concatenate z3 and n3+z2. For EVERY checkpoint, §486 gives

    x_t = z3_t concatenated with (n3+z2_t),
    W_w(x) = W_w(z3)+W_w(z2).

Thus the corrected exact same-original bound is

    W_w(x) >= (n3/8) J_3 + (n2/6) J_2.         (BA2)

For p_B record jumps, product_j D_j=P_B. Arithmetic-geometric mean
gives J_B >= p_B(P_B^(1/p_B)-1). Therefore

    W_w(x) >= (n3/8)p3(P3^(1/p3)-1)
             +(n2/6)p2(P2^(1/p2)-1).           (BA3)

Since both blocks are at least N/3, the weaker common-factor constant
N/24 is valid for the sum of the two displayed record terms.
Here P3 and P2 are the explicit thresholds from BA1; there is no
unspecified virtual logarithmic scale.

Actual comparisons are not exactly additive. At a gap g, each local
prefix minimum in the right block adds one failed comparison precisely
when its global runner has a predecessor before the block:

    E_g = sum_(0<=i<n2) 1{n3+(i mod g)>=g}
                       1{z2[i]<all z2[i-kg], k>=1}.
    C_global = C_left+C_right+E_g.

The z2 in this expression is the ACTUAL pass-entry block. Empty
predecessor sets count as true. Scans instead have the deterministic
correction (N-g)_+-(n3-g)_+-(n2-g)_+. These are §486's existing formulas.

## BA4. What this does and does not establish

This repairs the sum-of-record-jumps implication for both axes. It
does not improve the unrestricted asymptotic bracket: when the record
chains have bounded jumps, BA2 is only of order N log N, and physical
block splitting allocates the N keys between the two banks. It cannot
yield a growing multiplicative gain by replicating independent sources.

The focused independent checker
verify_root_oct28_dual_axis_inverse_stitch.py constructs precisely BA1--2
sources and checks their per-record fee lower, permanent inertness,
per-pass output identity, exact move and comparison corrections, scans,
and final sorting on the same word. It includes 1-first, reversed,
random, sparse, repeated and nonmonotone words. Its JSON audit records
the exact rational lower numerator; numerical tests are calibration,
while the all-size implication uses the stated CI and §486 proofs.

