# Universal fixed-lag key-span monotonicity under a complete gap sort

This note concerns arbitrary finite numerical inputs. No initial d-sortedness,
affine profile, or retained-gap condition is required for the monotonicity
theorem. The diagnostic payment checks below are a separate, restricted
question; they are not an all-input running-time theorem.

For an array A of length N and a positive physical lag L, write

    F_L(A) = sum_{0 <= i < N-L} max(A_i - A_{i+L}, 0).

For a positive integer d, set S_d(A) = sum_{k >= 1} F_{kd}(A), with the
finite convention that terms with kd >= N vanish.

**Theorem.** If Q_q sorts every q-chain completely in increasing order, then
F_L(Q_q A) <= F_L(A) for every L > 0. Consequently S_d(Q_q A) <= S_d(A)
for every d > 0 and every positive gap q.

## Padded binary proof and canonical alignment

Fix a threshold theta and put b_i = 1{A_i > theta} on [0,N). Extend b to
all integer positions by b_i = 0 for i < 0 and b_i = 1 for i >= N. Sorting
the numerical q-chains commutes with thresholding: the output threshold
bits are exactly their binary q-chain sorts.

For any binary sequence with these ordered tails, define

    D_L(b) = sum_i b_i (1-b_{i+L}),
    U_L(b) = sum_i (1-b_i) b_{i+L},
    H_L(b) = sum_i |b_i-b_{i+L}|.

All three sums are finite. Telescoping, or splitting Z into its L residue
classes, gives U_L-D_L = sum_i (b_{i+L}-b_i) = L. Thus

    D_L(b) = (H_L(b)-L)/2.                     (1)

The padded q-sort is well defined intrinsically on Z. On each q-chain,
there are finitely many deviations from an increasing step sequence.
The conserved finite charge uniquely determines the sorted step's
transition location. Equivalently, choose any sufficiently large finite
window containing all deviations and sort its chain subsequences;
enlarging the window merely adds initial zeroes and terminal ones and
does not change the whole-line result. In particular its restriction to
[0,N) is exactly the ordinary finite q-sort.

For two padded binary sequences x,y with potentially different finite
active intervals, use one common enlarged window containing both active
intervals. On each q-chain the sorted output distance is the absolute
difference between the two one-counts, which is at most the number of
input disagreements. Summing the chains proves Hamming nonexpansiveness:

    ||Q_q x-Q_q y||_1 <= ||x-y||_1.           (2)

The intrinsic padded operation commutes with physical translation T_L,
where (T_L b)_i = b_{i+L}. Translation relabels q-chains and translates
their order and conserved charge. The finite active interval of T_L b is
[-L,N-L); it must be translated along with the bits. One must not clip
that translated sequence back to [0,N). A common enlarged window for b
and T_L b gives a finite formulation of the same claim.

Apply (2) with x=b and y=T_L b. Translation equivariance gives

    H_L(Q_q b) = ||Q_q b-Q_q T_L b||_1
               <= ||b-T_L b||_1 = H_L(b).

Equation (1) proves D_L(Q_q b) <= D_L(b). Ordered padding contributes no
directed descent outside [0,N-L): on the left b_i=0, and on the right
b_{i+L}=1. Hence D_L(b) is exactly the finite binary descent count.

Finally, layer cake gives

    max(A_i-A_j,0) = integral 1{A_i>theta>=A_j} dtheta.

Integrating the binary descent inequality proves F_L monotonicity.
The constant L in (1) cancels before integration, so no divergent
threshold integral is being used. Summing the finitely many lags kd
proves S_d monotonicity.

This is a complete-pass proof. It neither assumes nor asserts
monotonicity under each individual q-adjacent swap. Ordinary unweighted
I_d for arbitrary numerical inputs can increase during a complete pass;
that is compatible with this theorem because I_d is not this layer-cake
key-span functional.

## Exact binary drop identity

For fixed L and each q residue r, let

    P_{r,L} = sum_{i = r mod q} b_i(1-b_{i+L}),
    M_{r,L} = sum_{i = r mod q} (1-b_i)b_{i+L}.

These counts include the ordered padding. The sorted step sequences on
that q-chain have directed disagreement count
max(P_{r,L}-M_{r,L},0). Therefore

    D_L(b)-D_L(Q_q b) = sum_r min(P_{r,L},M_{r,L}).       (3)

Summing (3) over L=kd gives an exact binary expression for the S_d drop.
It isolates the missing issue in a drop-payment proof: a current-state
d-inversion witness supplies a P event, but a drop charge must also
control an opposite M event on the same q residue and lag, with bounded
reuse. The existence of an inversion witness alone does not establish
that extra matching condition.

## Independent finite diagnostics

The companion verifier checks every binary array of lengths 1 through 9
and every q from 1 through N, totaling 8,194 complete passes. It checks
each fixed-lag inequality and the exact identity (3). It additionally
checks every physical lag and every S_d on 5,000 random integer arrays
of lengths 6,8,10,20,40.

For fine retained-gap payment diagnostics it exhaustively enumerates
binary upward filters for (d,q,p,h,N) equal to

* (4,5,9,7,17): 2,102 filters, 128 with long q inversions;
* (4,5,9,7,20): 3,357 filters, 468 with long q inversions;
* (4,9,13,11,29): 182,250 filters, 6,576 with long q inversions;
* (2,5,7,3,17): 150 filters, no long q inversion.

Here long means offset tq with t >= 3. In the first three cases the
minimum observed ratio (S_d before-S_d after)/long-span was respectively
3,3,5. All cases have p == q == 1 mod d, h == 3 mod d, and
3q-h >= 2(p-q). These finite minima do not prove any uniform payment
inequality.

The theorem permits telescoping S_d over an arbitrary word of complete
gap sorts. Even for distinct ranks 0,...,N-1 the initial budget is only
bounded crudely by O(N^3/d); universal monotonicity by itself does not
compress it to the target N log^2(N)/log log(N) scale. A long-move drop
inequality, if obtained, would still leave that initial-budget problem.
