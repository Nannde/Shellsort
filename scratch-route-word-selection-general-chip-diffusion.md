# General anchor chips and an exact two-grid coarsening

2026-10-17. Unregistered forward structural theorem and literal verification.
It extends the actual diffusion theorem; it does not claim a low-fee merger.

Fix q>=1,b>=1 and the retained anchor R=bq+1. For a q-count ideal a set

 z0=b+1+a_(q-1)-a0,     zr=b+a_(r-1)-ar (r>0).

These are nonnegative precisely when the R-order holds; their total is
M=bq+1=R. Extend a_(r+q)=a_r-1 and z periodically. For g=tq+s,

 e_r=a_r-a_(r-s)-t-1_(r<s)
     =b*s-t-sum_(j in (r-s,r]) z_j.

Assume additionally2g,3g are retained. The actual binary matching pass is
u=e_+, a'_r=a_r-u_r+u_(r+s). The entire symmetric doubly stochastic
construction from scratch-route-word-selection-majorization.md applies
unchanged: e_r-e_(r-1)=z_(r-s)-z_r and held2g controls the paired secants.
Thus all convex chip sums decrease, for any baseline b. This statement
keeps the full real entry state and charges a complete insertion pass.

EXACT COARSENING. Let q=2Q. Restrict the actual array to its even and odd
physical positions, each read with its own ordinary integer index. The
subarrays retain Q and R=(2b)Q+1: their Q-order comes from the original
q-order, and their R-order from the original2R-order. Their count vectors
are a^even_j=a_(2j) and a^odd_j=a_(2j+1).

The two coarse chip configurations, at baseline2b, are exactly

 Z^even_j=z_(2j-1)+z_(2j),
 Z^odd_j =z_(2j)+z_(2j+1),

with cyclic indices. Both have the SAME total M=R as the original fine
grid. This is a pair of shifted pair-sum grids; they are not independent
inputs and neither total is divided by2.

Every even complete gap pass2h decomposes literally into the complete h
pass on these two physical subarrays. If the original2h pass is matching,
the two coarse h passes are matching as well: the original retained4h,6h
give coarse2h,3h. The diagram consisting of the actual fine pass, the two
pair-sum maps, and the two coarse passes commutes exactly. There is no
statistical approximation and no choice of a different worst input.

In particular a bit-reversal residue word

 T_q=(2*T_Q, 2*T_Q+1)

executes all of its even-gap subword before all of its odd-gap subword.
The even part therefore has a genuine recursive description with q halved,
b doubled, and total chip mass fixed. The odd part couples the shifted
grids. Proving a low shared cost for that coupling remains essential.

A natural bounded resource is the conditional pair entropy. For x,y>=0,

 0 <= (x+y)log(x+y)-xlogx-ylogy <= (x+y)log2.

Consequently, for either pair partition, its coarse entropy minus its
fine entropy lies in[0,Mlog2]. This is a fixed O(M) resource at one
resolution; it avoids paying Mlogq independently at every resolution.
This bound is elementary, but no assertion is made that it already pays
the odd coupling's actual ordinary moves. A correct proof must establish
that fee inequality on the same trajectory and control transfers between
the two shifted grids. This note isolates an exact recursive structure
on which that proof can operate.

The new verifier sampled q2..16,b1..8,30 retained ideals each:3600 exact
Fraction diffusions and3600 literal binary matching passes agreed;1920
shifted pair coarsenings and1920 commuting even-pass diagrams agreed.
All tests passed. The proof supplies the parameter-uniform statement;
finite computations are independent checks, not an asymptotic fee proof.
