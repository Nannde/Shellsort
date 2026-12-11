# Every sliding chip-load profile diffuses on the same actual pass

2026-10-17. Unregistered theorem. This strengthens the single-site chip
majorization and preserves the actual whole-word input trajectory. It does
not yet supply the ordinary-fee inequality needed for conductor compression.

Use the general anchor q,R=bq+1 and chips of
scratch-route-word-selection-general-chip-diffusion.md. Fix any integer
window length1<=L<=q and define the cyclic sliding-load profile

 W^L_r=sum_(j=0)^(L-1) z_(r-j).

THEOREM. Every actual matching g-pass (retained q,R,2g,3g) sends W^L to
D^L W^L for a symmetric nonnegative doubly stochastic matrix D^L. This
holds SIMULTANEOUSLY for all L, on the same binary trajectory. Therefore
W^L_before majorizes W^L_after, at each L and every actual pass.

Proof. Write g=tq+s, e as before, u=e_+. Summing the actual chip update
z'_r=z_r+(u_r-u_(r-1))-(u_(r+s)-u_(r+s-1)) over L consecutive sites gives

 W'^L_r=W^L_r+u_r-u_(r-L)-u_(r+s)+u_(r+s-L).

Also e_r-e_(r-L)=W^L_(r-s)-W^L_r. Let alpha^L_r be the secant slope of
ReLU between e_r and e_(r-L), with the same symmetric zero convention.
Then the previous identity becomes

 W'^L_r=(1-alpha_r-alpha_(r+s))W^L_r
            +alpha_r W^L_(r-s)+alpha_(r+s)W^L_(r+s).

The two held2g inequalities at r and r-L give alpha_r+alpha_(r+s)<=1.
All coefficients are nonnegative. The off-diagonal weight on the edge
r<->r-s is alpha_r in both directions, so this is symmetric stochastic.
Coinciding indices are combined. Jensen's inequality proves all convex
profile sums decrease. QED.

Consequences. For every convex Phi, E_L(z)=sum_r Phi(W^L_r) decreases
pass by pass, including odd passes coupling the two parity grids. In
particular this controls the entire spatial concentration profile, rather
than merely maximum load or acquired gap membership. The two shifted
pair-grid entropies together are exactly the L=2 profile entropy.

For Phi(x)=xlogx, define normalized coarse entropy F_L=E_L/L. Whenever
2L<=q, pairing the two consecutive L-arcs and summing over all cyclic
shifts gives

 0<=F_(2L)-F_L<=Mlog2,       M=bq+1.

Thus conditional entropy at one resolution has an O(M) range. All F_L
are individually monotone in binary time. The differences F_(2L)-F_L
need not be monotone; a fee proof must account for their transfers.

There is also an exact rank-edge drift. If the legal rank edge transfers
one chip from r to r+1 and 1<=L<q, precisely two L-windows change: the
window ending r loses a chip and the one ending r+L gains it. With
Phi(x)=log(x!), A=W^L_r>=1 and B=W^L_(r+L),

 Delta[-E_L]=log(A/(B+1)).

For q a power of2, the concrete vertex potential

 H(z)=-sum_(L=1,2,4,...,q/2) (1/L) sum_r log((W^L_r)!)

therefore has absolute rank-edge drift at most2log(M+1), while H itself
is nondecreasing on every actual binary matching pass. The coefficient
1/L matters: without it, z_r=1,z_(r+1)=M-1 makes every listed scale
contribute -log M on the same rank edge, giving negative drift of order
logq*logM. This would already require a quadratic-log baseline when M~q.

The theorem and normalized potential are exact tools. Ordinary moves
are still gross rank variation of the actual binary swap fields. No
uniform low-fee inequality is inferred from profile majorization alone.
The intended next obligation is a shared whole-prefix inequality relating
that variation to these spatial credits and a legitimate rank potential.

Verification:1144 structured and random retained binary passes at
q2..12,b1..4; all8888 sliding-window matrices were exact symmetric
stochastic, their outputs agreed with the actual binary update, and all
sorted prefix-sum majorization inequalities held.630 profile square sums
strictly decreased. The general-anchor companion separately checked the
actual update against literal finite binary insertion passes.
