# Complete-pass threshold majorization under a retained anchor

Independent audit of the temporal rank-residue energy interface.  The
statement is checkpoint-level; the threshold energy need not decrease after
each individual q-swap because the intermediate state can lose the old
m-sortedness.

Let (x) be m-sorted, (q<m), and let (x') be the state after the complete
q-insertion pass.  For a rank threshold (ell), let

\[
c_r(\ell)=\#\{k:x_{r+km}<\ell\},\qquad 0\le r<m.
\]

The vector (c(\ell)) has total mass equal to the number of ranks below
(ell).  Its tail sums satisfy

\[
\sum_r(c_r-k)_+
 =\#\{\text{tokens below }\ell\text{ in physical positions }[km,N)\}.
\tag{TM1}
\]

During a complete q-insertion pass, every token below (ell) moves only to
the left along its q-chain, while every token above (ell) moves only to the
right.  Hence each quantity in (TM1) is nonincreasing from the m-sorted
checkpoint before the pass to the checkpoint after the pass.  Since the total
mass is fixed, (c'(\ell)) is weakly majorized by (c(\ell)).  Karamata then
gives, for every convex (f),

\[
\sum_r f(c'_r(\ell))\le \sum_r f(c_r(\ell)).
\tag{TM2}
\]

In particular (sum_r c_r(\ell)^2) is a valid complete-pass Lyapunov
quantity.  Summing (TM2) over (ell) is exact but may carry an (N)-scale
threshold multiplicity; a weighted or multiscale compression is still needed
for an (O(N\log N)) target.

This is not a per-swap claim.  Example (N=6,m=3,q=2): the m-sorted state

\[
(4,0,1,5,2,3)
\]

has first q-swap ((0,2;4,1)), producing an intermediate state that is no
longer m-sorted; the complete q-pass restores m-sortedness.  The checkpoint
majorization argument applies only to the completed pass (or whenever the
endpoint is known to retain the anchor).

The stronger claim for arbitrary dyadic rank intervals is false.  For
(N=6,m=3,q=2), (x=(1,2,0,4,5,3)), the first swap is ((0,2;1,0)).  For
(I=[1,4)), residue occupancies change from ((1,1,1)) to ((0,1,2)), and
(sum_r n_{I,r}^2) increases from (3) to (5).  Thus interval Haar
energies require additional correction; only nested prefix thresholds have the
majorization guarantee.

Finally, even prefix-square energy can be flat on a nonadjacent swap before
completion: (x=(0,1,2,5,4,3)), (m=3,q=2), swap ((3,5;5,3)), has no
drop for thresholds (ell=4,5).  This prevents treating the square energy
alone as a per-move far-stall payment.
