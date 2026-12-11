# One rank-path logarithmic capacity at a small-anchor checkpoint

2026-10-19. This is an actual-state capacity, not a move upper bound.
It supplements OF3 and the QF whole-pass reductions. All logarithms
are natural. The input is an ordinary permutation of ranks 0,...,N-1.

## HC1. The state and the exact selected queue

Suppose the SAME ordinary state holds gaps h and Q, where

    Q=Lh+c, 0<c<h.

The small-anchor application has h dyadic and Q odd in (h,2h), so
L=1. Write F=sum_key |position(key)-key|. Follow all original ranks
in increasing order, treating exactly the already visited ranks as
LOW. As in OF3, if z_r is the number of LOW keys on residue r mod h,
the canonical head counts are

    d_u=z_u+L+floor((u+c)/h)-z_((u+c) mod h).

They are nonnegative, sum to Q, and the actual rank event at physical
site i departs queue u=(i-Q) mod h. Q-held order ensures that this
departure count is positive.

Let i=r+ah be the physical position of the rank currently processed.
The h-held condition forces z_r=a. Define e_i to be the number of
actual inverted pairs (i,j) with j>i and j congruent to i-Q mod h.
Every LOW key counted by z_u is either to the left of i or is one of
these e_i keys. Since u differs from r,

    z_u <= a+1[u<r]+e_i.

The identity floor((u+c)/h)+1[u<r]=1 now gives the exact useful bound

    1 <= d_departure <= e_i+L+1.                 (HC1)

This uses the actual selected rank event. It is not a maximum over
independently chosen threshold frontiers.

## HC2. One shifted-grid inversion count is paid by footrule

Sum e_i over the N actual rank events. This is exactly the number E
of inverted physical pairs i<j with j-i congruent to -Q mod h. For
such a pair, write A=x_i>B=x_j and delta=A-B. Then

    j-i+delta=(j-B)-(i-A)<=D_i+D_j,
    D_i=|i-x_i|.

Assign the pair to an endpoint attaining the larger D, resolving ties
deterministically. Its physical distance is at most 2D. For any fixed
assigned endpoint, possible partners on each physical side belong
to just one residue class mod h. Therefore that endpoint receives at
most 4D/h+2 pairs. Summing over all actual keys proves

    E <= 4F/h+2N.                               (HC2)

An endpoint may be selected by many different inversions; the residue
spacing bound, rather than an independent charge per inversion, is
what makes this a common capacity.

## HC3. The resulting logarithmic capacity

For the actual OF3 departure log multiplicity

    H_h(x)=sum_(rank events) log(d_departure),

HC1, HC2, and concavity of log give

    sum_rank d_departure <= 4F/h+(L+3)N,
    0 <= H_h(x) <= N log(L+3+4F/(Nh)).           (HC3)

In particular, for h<Q<2h,

    H_h(x) <= N log(4+4F/(Nh)).                 (HC4)

At the modified DE stage checkpoint F<=C Nq and q/h=O(B), this is

    H_h(x) <= N log B+O(N),                      (HC5)

with an absolute constant after fixing the DE constants. Thus the
small-anchor checkpoint has logarithmic capacity N log B, rather
than the general Q-held capacity N log Q.

## HC4. What is and is not available for batch charging

The bound applies whenever BOTH h and Q are held. A complete old-order
preserving pass has legal endpoints for it. A component toggle using
only the retained-Q fiber may fail h-order between those endpoints;
HC3 is not available at such an intermediate state. One may instead
toggle whole components for the retained set {h,Q}, or explicitly pay
the failure of FIFO order along the intervening Q-only states.

The exact head interpretation makes this distinction concrete. A
physical Q-runner contributes its next non-LOW site as a head (with
HIGH ghost sites outside the array for counting). The d queues count
these Q canonical heads by residue mod h. Processing the next actual
rank serves one head and advances it by Q. If h is also held, the
served head must be the leftmost head on that h-residue, giving the
canonical FIFO discipline. Merely having nonnegative queues does
not impose this extra discipline.

HC5 bounds every legal checkpoint separately. H_h can increase or
decrease under complete passes. No unsigned variation estimate, no
telescoping fee, and no improved complete-word ordinary bound follow
from HC5 alone. The remaining obligation is to charge the real
short-splice batch traffic while retaining FIFO and shared rank
services, rather than buying HC5 afresh for every pass.

## HC5. Four-queue cancellation for a legal isolated flip

There is an exact net formula that does not charge every middle
service independently. Suppose an actual gate exchanges values
high>low at physical sites p<s. Both the old state and the state
with only this gate toggled hold h,Q. Suppose the two service edges
in the Q-cycle have distance greater than one, so these four queues
are distinct:

    A=p-Q mod h, B=p mod h,
    C=s-Q mod h, D=s mod h.

The old rank word serves s, then the middle ranks, then p. The new
word serves p, the SAME middle ranks, then s. At the threshold just
before low let their counts be a,b,c,d respectively. Middle ranks
cannot occupy either physical residue p mod h or s mod h. Otherwise
their order along that h-runner would disagree in one endpoint
state. Consequently A,C can only receive arrivals during the
middle interval, while B,D can only lose departures.

Let alpha,gamma be the middle arrivals into A,C, and u,v the middle
departures from B,D. Multiplying the actual positive departure
counts and cancelling each monotone middle product gives

    exp(H_new-H_old)
      = a/(a+alpha) * (c+gamma)/c
        * (b+1)/(b-u+1) * (d-v+1)/(d+1).        (HC6)

All denominators are positive by legal FIFO service. For example,
the B product is (b+1)/(b-u+1), rather than u unrelated estimates of
log(1+1/b_current). This cancellation keeps the actual common queue.

In particular, writing delta=high-low, each of the two positive log
terms and each of the two negative log terms has magnitude at most
log(delta). Hence

    |H_new-H_old| <= 2 log(delta).               (HC7)

This is a true logarithmic variation bound for this legal class; it
is zero for a unit flip. It is not a move charge. The factors may
give either sign, and HC7 for successive isolated flips simply sums
their actual logarithmic bills. Arbitrary components cannot be
split into isolated gates while retaining the legal-state premise.

The fresh script scratch_joint_history_oct19_anchor_checkpoint_cap.py
checks HC1--4 on 720 ordinary legal checkpoints, totaling 161,100
rank events, using parent-ready actual complete passes with 1,975
successful matching gates. Both signs of whole-pass H drift occur.
Its --isolated mode additionally evaluates HC6 exactly as a rational
number and checks it against the complete rank-path log difference.
One gate with h=8,Q=13,g=25, delta=3 has counts
(a,b,c,d)=(5,0,1,2), (alpha,gamma,u,v)=(0,1,0,1), giving 4/3.

## HC6. Exact signed-rail linearization, including the finite boundary

The FIFO interpretation actually removes the nonlinear intermediate
state obstruction for this potential. For ANY h,Q with Q=Lh+c and
0<c<h, every h,Q-held ordinary checkpoint satisfies exactly

    H_h(x)=N log(L+1)
      -sum_(1<=k<=L) log((k+1)/k) D_(Q-kh)(x)
      +sum_(k>=L+1) log((k+1)/k) D_(kh-Q)(x).    (HC8)

Here D_l counts ordinary inverted physical pairs at lag l; it is
zero for l>=N. Thus both sums are finite. If a lag occurs in both
sums its coefficients are added. No boundary remainder is omitted.

To prove it, fix queue r. Its arrivals, in physical h-runner order,
occur at u_i=r+(i-1)h. Its departures occur at
v_j=s+(j-1)h, s=(r+Q) mod h. Write

    d0=floor(Q/h)+floor((r+c)/h).

Both event sequences have this fixed order because h is held. At
departure j, if k_j arrivals have occurred, its positive count is
d0+k_j-j+1. Increasing k_j from i-1 to i changes its log by

    log((d0+i-j+1)/(d0+i-j)).

Only d0+i-j>=1 are free choices: when d0+i-j<=0 the corresponding
arrival is necessarily before departure j in every legal path.
Consequently H is, up to an input-independent constant, the sum over
free arrival/departure pairs of

    log((t+1)/t) * 1[x_(u_i)<x_(v_j)],
    t=d0+i-j>=1.

The actual physical sites obey u_i+Q-v_j=t h. If v_j>u_i this term
is its weight times one minus the inversion indicator at Q-th;
if u_i>v_j it is its weight times the inversion indicator at th-Q.
Every pair at each asserted lag occurs once in this correspondence.
There are no fictitious physical events: u_i,v_j are both required
to lie in [0,N). Initial ghost heads contribute to d0 only.

It remains to determine the constant. On the identity permutation,
immediately before event i the Q canonical heads occupy exactly
[i,i+Q), including HIGH ghosts past N. The selected h-residue has
exactly L+1 such heads because c is nonzero. Thus H(identity) is
N log(L+1). All D_l vanish there, establishing HC8 with its exact
finite-array constant.

For the small anchor h<Q<2h, HC8 simplifies to

    H_h=N log 2-log 2 D_(Q-h)
         +sum_(k>=2) log((k+1)/k) D_(kh-Q).     (HC9)

Let V denote the signed-rail part. At a legal checkpoint HC4 now
gives the TWO-SIDED common stock

    -N log 2 <= V <= N log(4+4F/(Nh))-N log 2.  (HC10)

The rail expression defines V at EVERY array, including intermediate
micro states which fail h or Q order. Its equality to H is only
needed at the legal complete-pass boundaries. This bypasses the
need to toggle full two-dimensional fiber components merely to
track this particular potential.

## HC7. Full actual batch variation has a logarithmic span bill

For a fixed physical site there are two roles in the cell expression:
an arrival endpoint and a departure endpoint. In either role there
is at most one partner for each positive integer t, with absolute
coefficient log((t+1)/t). Hence ANY set of m partners in that role
has total absolute coefficient at most log(m+1), by telescoping the
m largest coefficients.

An arbitrary inverted MICRO exchange of numeric span delta changes
comparison indicators only for its own physical pair and for the
delta-1 middle numeric keys paired with each endpoint. Each endpoint
therefore meets at most delta changed partners. Applying the preceding
bound to its two roles gives the rigorous micro estimate

    |V_before-V_after| <=4 log(delta+1).          (HC11)

This requires no held-order premise for the intermediate arrays:
the signed rails are defined there regardless. Summing through the
ACTUAL micros of a complete pass is therefore valid even when no
individual gate can legally be toggled at the original checkpoint.

If delta=1, only the own physical-pair comparison indicator changes.
Its coefficient is zero unless the executed gap is congruent to Q
or -Q mod h. Thus when all executed rough near-gap requests avoid
these two residues, their unit micros have EXACT zero V change,
and (using log(delta+1)<=log(3)/log(2) log(delta) for delta>=2)

    total actual micro variation of V
       <= (4 log(3)/log(2)) sum_nonunit log(delta). (HC12)

Equations HC8--12 are an exact full-batch recourse statement, with
the same actual input and without independent middle-service stocks.
They still do not charge an unweighted successful move. In particular
the two-sided stock HC10 does not bound unsigned variation by itself,
and adding endpoint bounds without paying HC12 would be invalid.

The fresh --mixed check runs 70 actual ordinary nonmatching complete
passes, containing 2,542 micro exchanges. Of these, 2,438 intermediate
arrays fail h or Q order. It checks the exact rail/H equality only at
the two legal endpoints, HC11 at EVERY actual micro, and HC12 for
their complete variation. All passed, including 21 zero-variation
unit micros. These checks specifically exercise the intermediate
states which cannot be justified by the earlier component toggle.

## HC8. The small capacity also extends to every intermediate array

There is a further useful distinction between the anonymous queue
interpretation and its exact rail extension. Define H_ext by the
RIGHT SIDE of HC8 for an arbitrary ordinary array, without assuming
either held gap. Then

    0 <= H_ext(x)
       <= N log(L+1)
          +2N log(1+(2F/(Nh)+1)/(L+1)).          (HC13)

Indeed the total negative coefficient is
sum_(k=1..L) log((k+1)/k)=log(L+1), and every D_l<=N.
Thus the constant alone dominates all negative terms, proving the
nonnegative lower bound on every array.

For the positive rail, assign each inverted pair to its endpoint
with larger displacement D. Its physical distance is at most 2D,
by the same exact pair identity used in HC2. On each physical side
of this endpoint the possible positive-rail weights have

    L+1<=k<=floor((Q+2D)/h).

Their sum telescopes, and is at most
log(1+(2D/h+1)/(L+1)). There are only two sides. Summing over the
actual keys and applying concavity gives HC13. This estimate even
permits the assigned endpoint to receive all candidate rail pairs;
no independent occupation stock is bought for different ranks.

For small Q in (h,2h), stage-entry F<=C Nq and q/h=O(B), HC13 is
O(N log(B+1)). Its factor is less sharp than the legal-state HC4,
but it holds throughout the ACTUAL micro history. Footrule is
nonincreasing under every inverted exchange, so the same entry
bound controls every later micro without a new capacity purchase.

More generally, Q comparable to q and h comparable to q/B also gives
O(N log(B+1)): now L=O(B) and the second logarithm in HC13 is O(1).
Such a choice does not by itself authorize acquiring Q for free or
switching Q freely. The capacity inequality needs no acquisition;
the identity with real queue entropy still requires h,Q held.

This extension is a genuinely nonnegative small inventory even at
the intermediate nonheld arrays. It still provides no unsigned move
reward for a rough gap outside the two rail residues, and changing
the parameters between passes can cost a new switch term. Those
remaining fee obligations are not removed by HC13.

## HC9. Virtual projection removes h-held from the chip capacity

The original chip-path capacity, as distinct from the signed-rail
identity, extends to every Q-held state even if h is not held.
Perform a virtual complete h-sort solely for the proof. Complete
gap sorts preserve a previously held Q order; every key stays on
its original residue mod h, so its numeric-rank residue service word
and the entire chip path are UNCHANGED. Footrule does not increase.
The projected state is h,Q-held and therefore satisfies HC3. Thus
the original Q-held state already obeys

    H_chip,h(x)<=N log(L+3+4F(x)/(Nh)).           (HC14)

No actual h-pass is inserted into the sorting word by this argument,
and no moves of such a pass are declared free. The exact equality
between H_chip and signed rails remains limited to an h-held state;
HC14 alone does not extend that identity to unheld states.

For a SAME state with F<=CNq, Q comparable to q and h=q/2^t,
this implies H_chip,h<=Nt log2+O(N). Exact OF3 lumping therefore
has a total fine-to-coarse log-capacity Nt log2+O(N), even when the
coarse runner was never acquired. This does not assert that EACH
individual refinement costs at most Nlog2, or that a later ordinary
pass consumes this capacity with a favorable sign.
