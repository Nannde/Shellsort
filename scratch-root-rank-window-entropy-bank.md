# One actual rank-window entropy bank and its exact periodic zero class

2026-10-17. Unregistered research tool. This uses the two-state matching
contraction proved in scratch-route-word-selection-two-state-contraction.md.
It does not yet bound ordinary whole-word moves or settle the active goal.

Let X be the genuine rank-separated extension of an ordinary permutation
of length N, so X(i+N)=X(i)+N, and assume q-order. Let p(v)=X^{-1}(v).
For each integer rank u, let

    d_(u,r)=#{v in [u,u+q): p(v)=r mod q}, 0<=r<q.

These are occupancies of ONE rank interval on the actual q-runners.
Their sum is q. Increasing u by N rotates runner names by N, so every
symmetric occupancy statistic is N-periodic even when q does not divide N.

Define

    Psi_q(X)=(1/q) sum_(u=0)^(N-1) sum_r d_(u,r) log d_(u,r),

with 0log0=0. Since d is integral and nonnegative,

    0<=Psi_q(X)<=N log q.                                  (RW1)

On every actual complete g-pass with genuinely held 2g and3g, the
two-state theorem applies to the lower sets at u and u+q in the same
physical gauge. Hence d'_u=D_u d_u for a doubly stochastic D_u. Convexity
therefore gives Psi_q(Y)<=Psi_q(X), for ALL the rank windows simultaneously.
Over any word satisfying the real matching premises its losses telescope
against one initial bank at most Nlogq. This is not independent maximization
of different windows or different passes.

For each u let R_u=q-#{r:d_(u,r)>0} be its missing-runner defect. The
occupied q-tuples have

    sum_r (d_(u,r)-1)_+=R_u,
    sum_r d_(u,r)log d_(u,r)>=2log2 * R_u.                (RW2)

The second inequality follows from klogk>=2log2(k-1) for integers k>=2.
Thus sum_u R_u <= q Psi_q/(2log2). Every window's defect is itself
nonincreasing, because integer majorization cannot increase its number
of zero coordinates. A balanced window, once reached, stays balanced
along the entire actual matching history. It is not reset at a new band.

ZERO CLASS. Psi_q(X)=0 iff X(i+q)=X(i)+q for all integer i.
Indeed zero entropy requires d_(u,r)=1 at every u,r. Comparing successive
windows gives p(u+q)=p(u) modq. Along its increasing q-runner these are
consecutive keys: no intervening rank uses the same runner. Therefore
p(u+q)=p(u)+q. Inverting proves the stated q-periodicity of displacement.
Conversely such a q-periodic affine bijection has every consecutive q
rank window occupying every runner once, so Psi_q=0.

This zero class includes nontrivial q-periodic affine sorting trajectories.
Ordinary actual moves can be positive there. Consequently the bank cannot
pay every move by its entropy loss. Its role is to isolate rank-runner
mixing from a periodic residual that must also be paid by the chosen word.
The large-period rank-cycle examples are not automatically represented
by that residual, and no additive reduction to short periods is asserted.

QUANTITATIVE TRANSPORT. For each window choose the exact two-state D_u
from its common real interpolation. On triples (u,i,j), define

    A_(u,i,j)=D_u(i,j)d_(u,j)/(Nq),
    B_(u,i,j)=D_u(i,j)d'_(u,i)/(Nq).

Both are probability measures, including zero occupancies with the usual
0log0 convention. Their relative entropy is exactly

    KL(A||B)=[Psi_q(X)-Psi_q(Y)]/N.                       (RW3)

For |f|<=1, Pinsker consequently bounds their observable discrepancy by
sqrt(2[Psi_q(X)-Psi_q(Y)]/N). Along P actual passes its entire sum is at
most sqrt(2P logq). This is a true shared discrepancy budget. The missing
fee bridge is to identify the nonperiodic part of ordinary successful
moves as such a bounded transport observable while paying the periodic
part on the SAME word and original input. RW3 alone does not do that.

The pure script scratch_root_rank_window_entropy.py checked 43725 actual
ordinary matching histories through N7, 299688 window profiles, monotonic
entropy and balanced-window retirement, and the exact periodic zero class.
It writes no audit or registered file. Finite checks confirm formulas;
they are not a uniform growing-q moves bound or a reason to stop research.
