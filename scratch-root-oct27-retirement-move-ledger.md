# A once-only retirement budget for moving the cleanup through a prefix

2026-10-27 solo continuation of SM/SR/CD. Unregistered, not Lean verified.
The local edge inequality below is computer-assisted via unbounded
QF_LIA, with the encoding and normalization stated explicitly. It is a
MOVE theorem; the analogous sharp comparison accounting is not proved.

## RM1. The actual retirement bank cannot be replenished

For an ordinary x in Fix(4,6), call threshold tau active if its binary
LOW mask is not2-sorted. Equivalently tau lies between the numeric keys
of at least one actual inverted physical2-pair. Let H(x) be this set.
Complete gap sorting preserves a binary mask's2-order. Therefore along
any actual common prefix x_t,

    H(x_(t+1)) subset H(x_t).

For a real next gap g define k_g(x)=|H(x)\H(F_gx)|. These are ordinary
thresholds of the ONE actual original input, and

    sum_t k_(g_t)(x_t)<=|H(x_0)|<=N-1.             RM1

This is a threshold retirement bank, not a reset budget at every pass.
No weighted rank-span sum or actual successful swap count is identified
with k. Existing fixed-lag binary monotonicity is compatible with RM1;
the new task is relating this particular bank to actual ordinary fees.

## RM2. Local actual move commutator

Put y=F_2x, x'=F_gx, z'=F_2x', y'=F_gy, and define

    kappa_g(x)=W_g(x)+W_2(x')-W_2(x)-W_g(y).

For odd g>=3 the all-parameter edge calculation below yields

    kappa_g(x)<=k_g(x),
    |kappa_g(x)|<=2k_g(x).                         RM2

For g2 the two orders coincide, so kappa0. For even g>=4 both states
already hold g, again kappa0. Gap1 is deliberately EXCLUDED: the local
edge inequality used here fails for it. A general sorting suffix can
keep its final1 in the common tail; RM does not need to move2 through1.

SM's six-mode theorem applied to the fresh pair(x,F_2x) also gives

    d_rank(z',y')<=k_g(x).                         RM3

Indeed the output difference after projection corresponds exactly to
thresholds entering S; each had a source hole and now has none. The
two ordinary projected outputs are2-sorted, so SM5's standard rankword
area identity converts their count differences to actual rank distance.

## RM3. A telescoping ordinary rank-edge certificate for RM2

At one original rank edge, let A,T be its two neighboring four-runner
LOW states, T=A+unit_r, and B=pi(A),U=pi(T) their2-sorted projections.
Let X=F_gA,Y=F_gT. Using the existing exact marked-rank fee w_g, define

    K=w_g(A,T)+w_2(X,Y)-w_2(A,T)-w_g(B,U).

Let d(A) indicate that A has a hole and X has none, and similarly d(T).
Let epsilon,eta indicate its original even/odd hole; let e be its even
LOW count minus odd LOW count. Define the integer node correction

    phi(A)=0                                      if d(A)=0;
    phi(A)=1                                      if both holes;
    phi(A)=1 if e<=0, otherwise-1                  if only even hole;
    phi(A)=-1 if e<=0, otherwise1                  if only odd hole.

The symbolic check proves, for every odd g>=3 and every allowed rank edge,

    -1<=K<=1,
    d(A)=d(T)=0 implies K=0,
    2K<=d(A)+d(T)+phi(T)-phi(A).                    RM4

Summing the last inequality along ONE actual original maximal rank path
telescopes phi. Empty/full exterior states have no holes and correction0.
Each interior retired threshold is counted twice, proving the first RM2
inequality. The first two RM4 statements count at most two incident edges
per retired threshold and prove the absolute bound. No independent
threshold maxima or per-edge replacement inputs are used in this sum.

## RM4. All-size encoding retains the integer quotient in the COST

Source masks normalize by common translation to parity counts(e,0).
For the state fold, e=e0+2g*l reduces to -1<=e0<2g-1; the two g-sort
outputs translate by2gl. HOWEVER, the marked cost itself is NOT periodic
under that reduction. For example g3,e0=-1,even-hole,runner0 has K0,
while increasing e by2g can give K=-1. The integer l is kept unbounded
in the final fee encoding. The initial normalized-only result is not
used as an all-size cost proof.

For a normalized runner vector a and marker p=r+4a_r, its next potential
LOW partner in each g-chain residue is p+jg, j1..4, with runner
s=(r+jg) mod4. The exact signed progression count is

    q_s=ceil((s+4a_s-p-jg)/(4g)).

Restoring e0+2gl changes q_s by0 on the same parity, by-l if the marker
is even and the partner odd, and by+l in the opposite case. The actual
fee is the sum of the positive parts of these four corrected counts.
All q_s lie in a fixed finite range on the normalized domain; the script
proves that range and expands each ceil into linear branches. The fold
outputs and2-fees are unchanged by their common even translation.

Write g=4h+1or4h+3 and e0=2z+p. Four hole choices and four candidate
marker runners give64symbolic cases. Some cannot be legal rank edges
and are explicitly recorded EMPTY_EDGE_TYPE. For every nonempty case
the script checks SAT assumptions, validates the fold/range/marker
preconditions, and asks whether RM4 can fail with UNBOUNDED integer l,h.
Every valid-case counterexample formula returns UNSAT in QF_LIA. There
is no variable product l*g in the submitted formula: its exact effect
on signed progression counts is the linear +/-l derived above.

Implementation: scratch_root_oct27_retiring_edge_symbolic.py. This is
a solver-assisted proof with an explicit encoding trust boundary, not
Lean verification or a standalone independently checked proof object.

## RM5. Moving the real2-pass across an arbitrarily long prefix

Let P contain only gaps>=2 and R be ANY common remaining word. Compare

    early=(2,P,R), delayed=(P,2,R).

Move the2-pass rightward one position at a time. At step t the common
entry is the actual x_t=P_prefix(x), since the inserted2-pass has not
yet occurred in that prefix. The local move change is kappa_(g_t)(x_t).
The two local outputs differ by RM3; the WHOLE remaining suffix has
actual move difference at most that rank distance by existing307.
Summing these true word-to-word differences gives

    W_delayed(x)-W_early(x)
       <=sum_t[kappa_(g_t)(x_t)+d_rank(z'_t,y'_t)]
       <=2 sum_t k_(g_t)(x_t)<=2(N-1),             RM5a

and the same argument with absolute values gives

    |W_delayed(x)-W_early(x)|<=3 sum_t k_t.         RM5b

If no active threshold retires in P, every kappa and endpoint correction
is zero: the relocation has exactly equal move costs for every common R.
The repair2-pass is ACTUALLY executed in both words. No prefix or repair
cost has been dropped. The bank is independent of |P|, and every price
comes from its one actual input history.

This is not the sharp DJ all-suffix deletion theorem (its desired
coefficient is smaller), nor a new optimal Shellsort order. Initial
rank-distance methods already give coarse linear relocation allowances;
RM's additional content is the once-only actual retirement attribution,
which may be shared with other interleaved modules instead of reset.
Across different parent scales the retirement sets need not be disjoint:
an all-scale budget is still required. Actual comparisons and scans of
new full constructions must be separately accounted for.

## Fresh independent checks

scratch_root_oct27_retirement_ledger.py independently evaluates20724
four-runner edges, including negative and large unnormalized e, against
the existing numerical fold/fee routines. Those routines clip finite
runner indices at0, so a common physical translation is applied before
calling them; raw negative-index calls are invalid and not used.
It then checks100ordinary histories,920local steps, and831actual retired
thresholds: both local bounds, exact endpoint rank distance, and actual
early/delayed full-word move difference. No comparison-retirement bound
is asserted from these results. All commands finished; goal stays active.
