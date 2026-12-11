# The theta-one-quarter sparse cooling word fails on one whole-history input

2026-10-28. Root integration of the exact plateau coefficient recurrence,
HC history compression, and finite ordinary rank-block stitching. This
supersedes the previous status that only SC7's per-stage estimate was
disproved while this candidate's proposed full fee might still hold.
The specific theta=1/4 SC word now has a larger whole-word lower bound.
This is not an unrestricted Shellsort lower or a solution of the main goal.

Dependencies checked by root:
`scratch-agent-oct28-algebra-global-plateau-coefficient-reactivation.md`
(PB1--9), `scratch-root-oct27-sparse-anchor-history-compression.md`
(HC1--4), and the FD finite dependency-radius/rank-standardization proof.

## SW1. A single input can prescribe activation through a whole plateau

Fix a constant radix exponent t, B=2^t, and a decreasing list of dyadic
anchors H_s=2^h_s with ratios at least two. At stage s the current row
is H_s followed by H_s+2^(jt), in decreasing j. Partial highest digits
use their actual radix b_(j,s)=2^min(t,h_s-jt).

For every digit still present, prescribe its coefficient backward by

    gamma_(j,s)=2(H_s+d_j)-beta_(j,s),  d_j=2^(jt),

where beta is the next stage's coefficient if the digit survives, and
2d_j otherwise. At the terminal row use beta=2d_j. The resulting
coefficients are fixed before the original input and obey

    H_s+2d_j<=gamma_(j,s)<=2H_s,
    2d_j<=beta_(j,s)<=H_s,
    gamma_(j,s) is a multiple of2d_j.

The original field at P=H_0 is the genuine zero-mean integer bijection

    X_i=i+C-sum_j gamma_(j,0)u_j(i mod P),
    C=(1/2)sum_j gamma_(j,0)(b_(j,0)-1).

PB's carry calculation proves that every row digit has exactly the
entry inversion distances a=1,...,b_(j,s)-1-u_j. Its true complete pass
reflects that digit and changes gamma to beta, with fee
H_s(b_(j,s)-1)/2 per current period. The next real anchor sort removes
only the high digits and keeps the surviving coefficients unchanged,
including when that anchor cuts part of a base-B digit.

This yields the actual entire-plateau periodic fee

    W_rows/P=(1/2)sum_s sum_j(b_(j,s)-1).          (SW1)

There is no fresh state chosen at any stage. This wider additive class
shows precisely why MC's power-clock once-activation property and DR's
single-block output release cannot serve as a universal global stock.

## SW2. Choose the plateau inside the actual N-dependent schedule

Use SC's specified production word with theta=1/4 and original
h0=ceil(log_2(max(2,N))). At each exponent h it sets

    t(h)=floor((log_2 h)/4), B(h)=2^t(h),
    m(h)=ceil(h/t(h)),
    r(h)=floor(log_2(sqrt(m(h))/(8B(h)))),
    h_next=h-r(h).

For sufficiently large h0, in the range[h0/4,h0/2] every step has size
Theta(log h0). The radix exponent can change at most once in that range.
One constant-t subinterval therefore has length at least h0/8. Discard
a fixed number of stages near its endpoints and any radix transition.
The remaining plateau still has Omega(h0/log h0) actual stages, all with

    h=Theta(h0),
    m(h)=Theta(h0/log h0),
    B(h)=Theta(h0^(1/4)).

Choose its first stage far enough inside this interval that HC identifies
the FULL preceding image with the most recently acquired same-t block.
This is a proved positive-generator containment, not an assumption that
earlier constraints can be forgotten.

Let P be that first stage's physical anchor. The source from SW1 holds
all older aligned gaps K P+d_j, K>=2: adding d_j increases at most one
digit positively, whose coefficient is at most2P. The raw value increase
is therefore at least (K-2)P+d_j>0. Older offsets at least P and all old
dyadic anchors are P multiples and are also held.

It thus belongs to the last preceding block's class and, by HC, to the
exact full-prefix image. The ENTIRE preceding scheduled prefix is inert
on this same original input; its comparisons and scans are still real.

## SW3. Every sufficiently large finite N, not just a power-of-two limit

Let N0=P floor(N/P). Restrict the original SW1 raw source to N0 sites,
rank-standardize it once, and append an increasing block of N-N0 larger
numeric ranks. The result is one length-N ordinary input x_N. Rank-block
separation means no actual inversion crosses the append boundary under
any complete pass; the first N0 sites follow exactly their restricted
history, and the tail stays ordered.

Write D=C for the raw displacement envelope and T for the actual plateau
pass count. Then

    P<=2^(h0/2), D<=P*poly(h0), T<=poly(h0),
    N>=2^(h0-1), N0>=N-P.

Thus N0>=32D(T+1)+16P for every sufficiently large N. PB/FD's actual
dependency radius at most4D per complete pass leaves a fixed positive
fraction of complete periods, with all counted inversion partners, in
the finite interior throughout the whole plateau. Consequently

    W_plateau(x_N)>=(N0/4)sum_s sum_j(b_(j,s)-1).   (SW2)

The partial highest radix removes at most one full-width digit per row.
Each row therefore has sum_j(b_(j,s)-1)>=c B(h)m(h), for a universal
positive c at these growing exponents. Summing the actual plateau stages
in SW2, and using N0>=N/2, proves

    W_SC(N,x_N)
       =Omega(N h0^(9/4)/(log h0)^2)
       =Omega(N (log N)^(9/4)/(loglog N)^2).       (SW3)

Every pass outside the plateau has nonnegative moves, and the scheduled
final gap1 still sorts this same ordinary input. The lower also applies
to actual comparisons and TOTAL by C>=W; no network comparison price is
substituted. Arbitrary finite N are covered by the ordered remainder,
not by changing the schedule or filling it with uncharged dummy inputs.

## SW4. Corrected conclusion and surviving research scope

For this exact theta=1/4 family, SW3 is asymptotically larger than both
its intended N(log N/loglog N)^2 fee and the O(Nlog^2N) Pratt baseline.
Therefore neither target can be proved as an all-input upper for this
word. SC7's failure was not merely a loose per-stage proof: a wider
coefficient class supplies compatible repeated cost on one full history.

This does not exclude a different theta, a different scale rule, added
paid helper gaps, or a non-anchor construction. It also does not make
every large local cost persist: DR and MC remain exact positive families
with smaller subsequent bills. What fails is extending their nonrenewal
property to all additive coefficient fields or all ordinary inputs.

The global fine-event theorem GF remains valid for SC. Its residual
coarse term must be large on x_N, rather than secretly affordable at the
former target scale. Likewise OD/HR's signed overlap and refinement
identities remain valid, but cannot yield a false small total for SC by
discarding its regenerated activity. The main optimal-complexity goal
and the already proved secondary mean result retain their original scope.

## SW5. The same obstruction survives every within-row permutation

Root has now checked AO1--4 in
`scratch-agent-oct28-lower-plateau-arbitrary-order.md` and independently
rerun its fresh literal verifier. The descending restriction in SW1 is
unnecessary for this concrete SC family. Choose one extra future row
inside the constant-t plateau and prescribe its surviving coefficients
as 2H_future. Run the same backward recurrence through the counted rows.

The actual cooling ratios satisfy 2<=R<B/2: t=floor(log_2(h)/4)
implies h<16B^4 and m<=h, whereas R<=sqrt(m)/(8B). For adjacent current
digits, the smaller digit survives the next anchor h_next=H/R and its
post-pass coefficient beta_j is at least h_next+2d_j. Therefore

    B beta_j >= B h_next >= 2H >= gamma_(j+1).

Every intermediate choice of already-executed offsets retains this
nonnegative carry cone. AO's exact first-carry calculation consequently
gives the same inversion partners and digit reflection for every next
unexecuted offset. All within-row orders have the same source, endpoints
and fees, including arbitrary independent permutations at different
rows. Prefix containment and finite dependency radii are unchanged.

Discarding one counted terminal row leaves SW3's asymptotic lower
unchanged. Thus SW3 holds for EVERY variant formed by permuting the
offsets inside each row; even the hard input can be common to those
variants. This does not cover changing the actual residue units or
inserting extra helper gaps.

Root's rerun returned exit0: 79 arbitrary-mask passes, 16 anchor
reductions (nine partial rows), 60 full periodic histories, two finite
ordinary histories with 19 complete passes, 949,328 bulk checks,
1,227,165 successful shifts, 2,238,638 comparisons and 1,011,662 scans.
The unbounded result is proved by the carry cone and SW2--3, not by
extrapolating these finite cases.

## SW6. The exclusion extends to every fixed theta in [1/4,1/2)

The PB1--PB9 carry proof did not use theta=1/4 except in the final
plateau estimates. For the general sparse-cooling definition

    t=floor(theta log_2 h),
    B=2^t,
    m=ceil(h/t),
    R=2^floor(log_2(sqrt(m)/(8B))),

the production decrement has

    log_2 R=(1/2-theta)log_2 h-(1/2)log_2 log_2 h+O(1).

For every fixed theta>=1/4 and theta<1/2, the carry-cone condition used
in AO1 holds eventually:

    R/B=O(h^(1/2-2theta)/sqrt(log h))<1/2.

The same constant-radix plateau argument supplies

    Omega(log N/loglog N)

actual stages, each with (m=Theta(log N/loglog N)) digits and
(B=Theta((log N)^theta)). PB9 therefore gives one ordinary input with

    W(N)=Omega\left(
      N (log N)^(2+theta)/(loglog N)^2
    \right),                                    SW6

for every fixed theta in[1/4,1/2). The finite dependency-radius and
rank-stitching conditions are unchanged. This excludes the whole fixed
theta interval from any (O(N(log N/loglog N)^2)) all-input upper.

For theta<1/4, (R/B) need not be below one and AO1's carry cone is not
available from this argument. Theta=1/2 has no positive cooling decrement
eventually. These parameter ranges remain outside SW6.

Independent finite audit
`verify_root_oct28_sparse_cooling_theta_range.py/.json` checks theta
parameters 1/4,1/3,3/8,2/5 at 28 integer sizes and runs the exact carry
and arbitrary-row-order checks for B=4 and B=8: 88 mask passes, 47,616
mask moves, 4 anchor reductions, 20 shuffled-row histories and125,440
row moves. The unbounded SW6 statement follows from the displayed
inequality and the PB carry proof; finite checks do not establish it by
extrapolation.

## SW7. Descending rows remove the theta=1/4 restriction

The AO1 restriction (Rle B/2) is needed only when offsets inside a row
may be permuted arbitrarily. The actual SC production row is descending
in digit order. When current digit (j) is processed, it is unexecuted,
while every higher digit has already been reflected to its post-row
coefficient beta. The mixed-radix carry coefficient is therefore

    B gamma_j - beta_(j+1).

PB2 gives gamma_j>=H+2d_j, while beta_(j+1)<=2h<=H whenever the actual
anchor ratio R=H/h>=2. Hence

    B gamma_j-beta_(j+1) >= 2H-H > 0.           SW7.1

for every (Bge2), with no relation (Rle B). The top partial digit
has the same positive endpoint bound. Thus all carry candidates are
positive, all no-carry candidates are the PB5 inversion list, and the
descending row maps the field to the beta field; carry inversions may add
extra moves but cannot remove this lower list. PB7 applies to the anchor
unchanged.

Therefore the PB1--PB9 one-original plateau proof extends to every fixed
(0<theta<1/2) for the actual descending SC rows. The decrement remains
positive, and the plateau still has Omega(logN/loglogN) stages,
m=Theta(logN/loglogN) digits and B=Theta((logN)^theta). Consequently

    W_SC(N,x_N)=Omega(N (logN)^(2+theta)/(loglogN)^2).  SW7.2

for every fixed (0<theta<1/2), including theta<1/4. The arbitrary
within-row permutation exclusion remains limited to theta>=1/4; SW7
excludes the actual descending production word below one quarter.

The exact descending-row extension is independently checked in
`verify_root_oct28_sparse_cooling_descending_theta_all.py/.json`, including
ratios R>B where the old AO cone fails, field-to-field identities and
literal row fees.

## SW8. A radix-parameter lower for every positive-decrement plateau

The descending-row argument can be stated without theta. Consider a
production plateau with fixed integer radix exponent t>=1, B=2^t, anchor
exponent h=Theta(h0), digit count m=Theta(h0/t), and positive decrement

    r=floor(log_2(sqrt(m)/(8B))), R=2^r.

PB9 gives one actual finite lower per stage of order

    c N (B-1)m.                               SW8.1

The plateau has Omega(h0/r) stages before its radix changes, so

    W >= c' N (B-1) h0^2/(t r).               SW8.2

This holds for every t with r>=1; it does not assume t is a fixed
fraction of log h0. Since r<=0.5 log_2 h0 and 2^t/t>=2 for every integer
t>=1,

    W >= c'' N h0^2/log h0.                  SW8.3

Thus every sparse-anchor cooling word with a positive-radix plateau and
the actual descending row order is already above the proposed
N h0^2/(log h0)^2 target. SW7 is the sharper fixed-theta form; SW8 also
covers t growing slowly or staying bounded on a long plateau.

This remains family-specific. A schedule with no positive decrement, a
different row architecture, or a non-anchor design is not covered. The
proof uses the same prefix-containment and finite-radius hypotheses as PB9.
