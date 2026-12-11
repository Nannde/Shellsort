# Dual-runner frontier interpretation of the chip simplex

2026-10-17. Unregistered exact geometric bridge. No low-fee estimate follows
merely from changing coordinates.

Let q,R=bq+1 be retained, with b>=1. At a fixed actual binary threshold,
let B be the set of smaller-key sites and a its q-runner counts. Work
with the true infinite lower-set extension if necessary. The q first-HIGH
frontiers are p_r=r+q a_r. The R first-HIGH frontiers have the exact form

 f_j=j+R c_j,      0<=j<R,

where c_j are counts on the R runners. These are actual physical frontier
sites, with their actual key values attached; they are not artificial
particles with independent inputs.

The R-frontiers whose site is congruent to r modulo q are exactly

 p_r, p_r+q, ..., p_r+(z_r-1)q,

where z0=b+1+a_(q-1)-a0 and zr=b+a_(r-1)-ar. Indeed an R-frontier f
satisfies f not in B and f-R in B. Write f=p_r+kq. Since R=bq+1,
its predecessor belongs to runner r-1; the two inequalities are precisely
0<=k<z_r. For r=0 the cyclic wrap gives the extra1. Their total number
is sum z=R, as required.

A valid next-key rank edge at p_r therefore selects the BOTTOM frontier
of pile r. Adding it to B advances that same R-runner's frontier by R.
Its destination is the TOP new frontier of pile r+1: the chip coordinate
step z_r--,z_(r+1)++ is an exact cyclic FIFO operation on actual runners.
Other frontiers in the old pile are not legal next q-rank corners: adding
them alone would skip a missing smaller site on that q-runner.

For a uniform R-frontier atom, its pile distribution is z_r/R and its
conditional distribution inside pile r is uniform on z_r real sites.
Selecting the actual endpoint is a single-atom event, with selector cost
log R. Its exact chain decomposition is

 log R=log(R/z_r)+log z_r.

This identity helps distinguish coarse pile transport from within-pile
selection. It is not a proof that costs can be paid separately after a
pass: the coherent bijections between real frontier sets still matter.
In particular the global CDF-monotone quantile matching need not preserve
g-chains, whereas a g-chain-preserving matching can fail CDF monotonicity.
Any fee argument using both properties must construct the coupling and
pay its carry/rewiring terms rather than assume them simultaneously.

A useful first-moment identity concerns a LEGAL actual marker p_r. Put
P_L=sum_(j=0)^(L-1)z_(r-j). Then

 sum_(L=1)^(q-1) P_L
   = bq(q-1)/2+q-1+sum a-p_r.

The actual binary count sum is conserved by each pass. Hence, for the
same marker following that pass, this quantity increases exactly by g
on a left move, decreases exactly by g on a right move, and has zero
signed change when stationary. Combined with the marked sliding-CDF
order, moving events have CDF L1 transport exactly g. Stationary CDF
changes can cross and have positive gross variation even though their
signed first moment is0; they remain an unpaid regeneration term.
