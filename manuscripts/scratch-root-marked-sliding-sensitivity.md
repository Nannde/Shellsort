# Same actual marker orders every sliding chip distribution

2026-10-17. Unregistered research lemma. This supports the active fee
problem; it is not an ordinary whole-prefix fee estimate or a stopping
result. No registered artifact is changed.

Retain q,q+1,2g,3g at BOTH adjacent rank states. Write g=tq+s and use
the exact underloads e_j=a_j-a_(j-s)-t-1_(j<s), u_j=(e_j)_+.
The actual binary update is b_j=a_j-u_j+u_(j+s). Its chips z,z' have
the same mass M=q+1. The same proof works at anchor bq+1, mass bq+1.

For a legal marker at r, let k be its actual output residue. For any
1<=L<q define the backward and forward masses at the marked cut:

    A_L=sum_(j=0)^(L-1) z_(r-j),
    B_L=sum_(j=0)^(L-1) z_(r+L-j).

Define A'_L,B'_L using z' and k. These are always from the SAME actual
binary update and its genuine marked rank edge.

If the marker moves left, k=r-s and e_r>=0. Then exactly

    A'_L=A_L+X_L, B'_L=B_L-Y_L,
    X_L=(-e_(r-L))_+-(e_(k-L))_+ >=0,
    Y_L=(-e_(r+L))_+-(e_(k+L))_+ >=0.                 (MS1)

For example summing the chip update over an L-window gives

    W'^L_j=W^L_j+u_j-u_(j-L)-u_(j+s)+u_(j+s-L).

Also e_r-e_(r-L)=W^L_(r-s)-W^L_r. Substitute j=k and e_r>=0,
e_k<=0 to obtain MS1. Each nonnegativity follows from held2g:
e_j+e_(j+s)<=0. This covers the e_r=0 charged tie.

If the marker moves right, k=r+s and e_k>0. Exactly

    A'_L=A_L-X_L, B'_L=B_L+Y_L,
    X_L=(-e_(k-L))_+-(e_(k+s-L))_+ >=0,
    Y_L=(-e_(k+L))_+-(e_(k+s+L))_+ >=0.             (MS2)

For a stationary marker, k=r, the retained actual terms are

    A'_L=A_L-u_(r-L)+u_(r+s-L),
    B'_L=B_L+u_(r+L)-u_(r+s+L).                     (MS3)

They may have either sign and are not discarded.

Consequently, on every left event ALL backward cumulative loads measured
from the moving marked cut increase; on every right event all decrease.
Equivalently the rotated chip measure is ordered by first-order stochastic
dominance on that step. The forward inequalities are also equivalent to
the complementary backward ones, since A_(q-L)+B_L=M.

For the all-window factorial entropy E_L=sum_j log(W^L_j!), the exact
rank-edge gradient is theta_L=log(A_L/(B_L+1)) for -E_L. MS1 and MS2 give
theta'_L>=theta_L on left events and the opposite on right events, at
ALL L simultaneously. Thus any nonnegative multiscale mixture has the
same directional mixed-derivative sign. With weights 1/L at dyadic L,
its rank gradient has absolute value below 2 log(M+1).

The unpaid obligation remains the gross left-event count along an entire
actual prefix. Right events can reset these gradients, stationary events
can move them, and neutral left events exist. Directional monotonicity
alone cannot be summed as a positive fee bank. Current work is to combine
the genuine sliding-profile diffusion credits with this marked stochastic
order and a word that limits regeneration.

There is a useful exact displacement normalization. Put

    S(a,r)=sum_(L=1)^(q-1) A_L
          =q(q-1)/2+q-1+sum_j a_j-(r+q*a_r).

For anchor bq+1, replace q(q-1)/2 by bq(q-1)/2. This follows by
telescoping z_j=b+a_(j-1)-a_j with its wrap unit. The binary update
preserves sum a in the true physical gauge. The real marked site moves
by -g on a left event and +g on a right event. Consequently

    sum_L(A'_L-A_L)=g on left, -g on right, 0 stationary. (MS4)

Combined with MS1/MS2, the marker-relative cumulative distributions have
L1 difference exactly g on either moving event. In particular a charged
event cannot be neutral at ALL sliding lengths, even when its L=1
factorial gradient is unchanged. This does not yet control gross action:
right resets remain, and a stationary event can redistribute the CDF with
signed total zero. It identifies the exact size of the transport that a
future multiscale fee proof must pay, without replacing it by rank span.

The pure companion scratch_root_marked_sliding_sensitivity.py checked
405596 complete actual marked passes and 2351454 sliding-window formulas
through q7, including 1530 left and 1530 right events, with all stationary
terms retained. It writes no audits or registered files. These are checks
of the analytic formulas, not an asymptotic fee certificate.
