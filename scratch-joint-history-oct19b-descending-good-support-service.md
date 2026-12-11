# A descending good support can still have full actual phase service

2026-10-19. An actual priority boundary, using the already established
binary fold theorem in main section 273. This does not assert a new
unrestricted lower bound. It shows why the ordinary random-gap mean
cannot be converted to a deterministic statement merely by certifying
the final support and quadratic cap.

## DS1. Exact positive-edge recurrence in one annulus

Take even q, N=4q, and a descending sequence of odd gaps in [q,2q).
For the established binary action, an edge e is inactive when
e<=(g-1)/2; otherwise its quotient is one and it is reflected to g-e.
After a current gap g_i write

    u_i=(g_i-1)/2-e_i,        v_i=u_i+1/2.

For the next odd gap put Delta_i=(g_i-g_(i+1))/2. The exact same edge
then obeys

    v_(i+1)=|v_i-Delta_i|,
    next action=1  iff  v_i<Delta_i.                 DS1

All quantities v_i are positive half integers. There is no equality
case. This is gross actual action because every pass under discussion
is matching, not merely a count of net endpoint parity changes.

## DS2. The ordinary attainer has a constant quadratic radius

For any integer 1<=j<=q use the two-sorted rank word

    B^j (AB)^(2q-j) A^j.

Its actual even and odd physical runners contain their assigned keys
in increasing order. Every key displacement has magnitude at most j,
so Q_initial<=Nq^2. Since q is even, this input is also q-held.
Every gap 2g is held. Its initial odd inversion distances are at most
2j-1, so every 3g with g>=q is initially held as well. All stated
passes are therefore truly matching in their actual history.

Section 273's exact worst functional, applied to this very source,
gives

    W >=(2q-j) A(j)>=q A(j).                         DS2

Thus finding one edge with many DS1 actions gives a common ordinary
input with many actual moves, already at quadratic radius O(q).
Even gaps inserted anywhere are inert on this input.

## DS3. Random descending spacings have linear action

Draw K continuous uniform points in [q,2q] and order them decreasingly.
Their K+1 spacings have the law

    q Y_i / S,       S=sum_(i=0)^K Y_i,

where the Y_i are independent rate-one exponential variables. This
follows directly by normalizing their joint density on each ray:
the normalized vector has constant density on the spacings simplex.

Choose an additional independent rate-one exponential Z and use
v_initial=q Z/(2S). Ignoring the common positive scale, DS1 is

    U_new=|U-Y|,        action=1 iff U<Y.

If U and Y are independent rate-one exponentials, |U-Y| is again
rate-one exponential, independent of the fair sign indicator U<Y.
Indeed (min(U,Y),|U-Y|,sign) has density proportional to
exp(-2 min(U,Y)-|U-Y|), with equal density for the two signs.
By induction, the K-1 interior actions are independent fair bits.
Their sum is at least (K-1)/3 except with probability exp(-cK).

The initial edge j is chosen by rounding g_max/2-v_initial to an
integer. With probability 1-exp(-cK)-O(K^2/q), this gives 1<=j<=q
and a positive legal initial half-integer distance below g_max/2.

To pass to integer odd gaps, round each sampled point to its odd grid
cell. Each gap changes by at most one, each Delta by at most one, and
the absolute-value recurrence is 1-Lipschitz. After K steps its state
error is at most K+2. On S<=2(K+1), a sign could change only when an
unscaled |U-Y| is at most C K^2/q. Its density is bounded by one.
A union bound over K steps gives O(K^3/q). Ties between rounded gaps
are included in this error event or can simply be deleted.

Consequently, for K growing and K^3=o(q), with probability tending to
one over the odd integer gap set, there EXISTS an integer j<=q such
that A(j)>=cK. The j may depend on the preselected gap word, as is
appropriate for its worst-input cost. DS2 then gives W>=c N K.

## DS4. Compatibility with a uniform final support certificate

Now sample D uniform integer gaps from [q,2q), with

    D=C log(q)/loglog(q).

Their odd subfamily has K>=D/3 except with probability exp(-cD).
Sort all gaps physically decreasingly. The even gaps are inert on
DS2's input, and DS3 gives actual W>=cND with probability tending to
one.

At the same time, for any fixed c0>0 and a sufficiently large constant
C, the full support can satisfy

    |mean_g exp(2 pi i k g/q)|<=1-epsilon
    for every nonzero k,       epsilon=(log q)^(-c0).

For completeness, split characters at denominator epsilon^-1. There
are polynomially logarithmically many low-denominator characters;
their deviations to absolute bias at least 1-epsilon have probability
at most exp(-cD). For every remaining character, absolute bias that
large forces at least half the samples into an arc of length
O(sqrt(epsilon)). Cover the arc centers by O(epsilon^-1/2) choices;
the probability is at most

    O(epsilon^-1/2) 2^D (C' sqrt(epsilon))^(D/2).

Its union bound over q characters tends to zero when C is large.
Also, the probability of any nontrivial signed integer relation
sum_i c_i g_i=0 with c_i in {-2,-1,0,1,2} is at most 5^D/q, by
conditioning on one nonzero coefficient. This tends to zero since
D=o(log q). These support properties can therefore coexist with the
same descending word's W>=cND and Q_initial<=Nq^2.

The weak Fourier certificate still supplies the all-input final
front variance and Q cap discussed in RS4. It does not supply a
smaller cumulative move bill for every ordering of that support.
The remaining deterministic route must use a different actual
priority/interleaving, or a budget carried between scales. This
single-phase statement does not exclude either possibility.
