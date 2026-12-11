# Unit runner-front perturbations can have a large rough-pass fee

## FS1. Exact same-rank-set version, superseding the raw boundary example

Fix q>=2, N=q^2 and physical sites r+qk, 0<=r,k<q. Group the sites
by their diagonal d=k-r. Assign to each diagonal a consecutive block
of numeric labels, with every label of diagonal d smaller than every
label of diagonal d+1. On a diagonal let A assign those labels in
increasing r order, and let B assign the SAME labels in decreasing r
order. Thus both are literal permutations of0,...,N-1.

Both arrays are genuinely q-held, since a step q increments k and
hence d. The g=q+1 chains are exactly the diagonals: an interior step
increments both k and r, and a residue wrap leaves the finite array.
Consequently A is g-held, whereas in B every diagonal is reversed.
The exact actual complete-pass prices are

    W_g(A)=0,
    W_g(B)=binom(q,2)+2 sum_(ell=1)^(q-1) binom(ell,2)
          =q(q-1)(2q-1)/6 =Theta(Nq).                         FS1

For EVERY original numeric threshold tau and EVERY runner r, however,
the counts of keys <=tau in A's and B's r-runner differ by at most1.
Indeed completed diagonals have identical occupancy in both arrays,
and the unique partially counted diagonal contains at most one site
in each runner. Thus their normalized q-fronts have pointwise
L-infinity distance at most1, while preserving their total low-key
count exactly at every tau.

This excludes dimension-free complete rough-pass cost stability even
with the same numeric rank set and genuine q-heldness at both inputs.
Independent direct counts at q8,16,32,64 checked every threshold/run
bound, both retained orders, and the exact FS1 formula. The real
all-held-mixer restriction is essential to any proposed coarse-front
certificate reduction; q-heldness alone cannot justify it.

The construction has a compact resonant certificate (one affine
diagonal frame and monotone/reverse internal order). It therefore
still motivates a proof extracting short descriptions from EVERY
costly actual core. It does not prove such extraction, nor imply
that an arbitrary retained expander permits this core.

## FS2. Earlier raw-chart construction (weaker scope)

2026-10-19. This marks a precise boundary for the proposed compressed
front cover, while leaving the all-held-mixer and bad-core certificate
routes active. It is a construction of actual ordinary q-held entries,
not an assertion that their whole prior acquisition is free.

Take q=2m and H=q. In each runner r=0,...,q-1, use the H increasing
raw labels

    A_(r,k)=q(k-r)+r/(q+1),  k=0,...,H-1.

Place these at physical sites r+q(k+1), with one initial row of labels
below every raw A label and one final row above every raw A label.
All labels are distinct. Both auxiliary rows are individually ordered
by r. The resulting finite array has length N=q(q+2), is q-held,
and is also held at g=q+1: inside an actual g-chain k and r increase
together, so k-r is fixed and the small remainder increases. At a
residue wrap k-r increases, so the comparison remains ordered; the
low and high vacuum rows do not invert.

Now move each of the first m runner sequences up by one row: its old
first interior key occupies the initial vacuum row, and its last
interior site is filled by a high vacuum label. Leave the last m
runner sequences fixed, with their original vacuum rows. This defines
another literal finite ordinary array B after one global rank
compression. It remains q-held. In raw-label threshold coordinates,
each runner front has changed by at most one row.

For r<m<=s, write d=s-r. The original physical sites r+q(k+1) and
s+q(k+d+1) differ by d(q+1), and their raw B labels are

    q(k+1-r)+r/(q+1),
    q(k-r)+s/(q+1).

For k=0,...,H-1-d, both are real interior labels and the first exceeds
the second. They are therefore entry inversions on the same g-runner.
Every such pair is exchanged exactly once by the complete g-insertion
pass, irrespective of other keys or intermediate physical pair distances.
The resulting actual unweighted move lower is

    W_g(B) >= sum_(r=0)^(m-1) sum_(s=m)^(2m-1) (2m-s+r)
             = m^3 = q^3/8.

In contrast W_g(A)=0. Thus normalized raw fronts within one row can
change this rough complete-pass price by order Nq, even when both
entries have the same true q order. The rank-compressed label sets
of the two finite entries need not be the same as raw multisets;
this example directly excludes a dimension-free stability statement
for raw threshold-front charts. A stronger statement demanding identical
global numeric threshold counts would need its own separate analysis.

The shear is a very small algebraic certificate: its diagonal slope
resonates with the requested gap q+1. Holding many genuinely mixed
rough orders can exclude this large ramp. The appropriate constructive
continuation is to extract and count such actually admissible resonant
cores under ALL retained orders, rather than assume an arbitrary
q-coordinate unit perturbation costs O(N).
