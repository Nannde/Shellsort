# Random numeric blocks turn linear endpoint-entry payment into an actual fee

2026-10-18. This is an exact conditional reduction of the current fee
problem. The required interval-process estimate below is not proved.
No common-history upper is claimed merely from the reduction.

Consider ONE genuine fixed-role numeric bank: every physical source
value only decreases and every sink value only increases. All moves
are actual successful exchanges of ranks a>b. Let n be the number of
ordinary keys. Let H be any fixed positive integer numeric block width.
For an offset o in {0,...,H-1}, partition all integer ranks into blocks

    I_t(o) = [o+tH,o+(t+1)H) intersect {0,...,n-1}.

Keep the whole actual bank, including every exchange and all outside
keys. For each block define internal_I as its exchanges with BOTH ranks
in I, and boundary_I as exchanges with EXACTLY ONE rank in I. There are
no fresh sources or independently chosen worst executions here.

Each physical source's indicator that its current value lies in I is
an interval in time (possibly empty); the same holds for each sink.
Therefore the total number V_I of physical sites ever occupied by an
I-key satisfies

    V_I <= |I| + boundary_I.                         (IP1)

Indeed the sites initially occupied by I contribute |I|. Each new site
can first become occupied only at a boundary event; an internal exchange
already has I-keys at both sites. A single boundary event creates exactly
one I-occupied site and destroys another. No multiplicity in the numeric
width, no charge per rank cut, and no hypothetical future repair appears.
The inequality itself does not even require monotonicity; monotonicity
makes each site's time window single-entry/single-exit, the extra Gray
structure available to a prospective proof.

## The missing dynamic interval theorem

A useful target for the actual Gray bank of spatial size d is

    internal_I <= C [ |I| log(d+2) + boundary_I ],    (IP2)

with ONE absolute constant C, uniformly over the actual external numeric
history. Equivalently one could prove C[V_I+|I|log(d+2)] and use IP1.
The external events must retain their real time order; IP2 must not be
asserted for arbitrary independent resets. A factor log(d) multiplying
boundary_I is too expensive for the intended absorption.

IP2 is stronger than the pure-unit/Ferrers bound and remains open. In
particular the endpoints inside I can have any distinct numeric ranks,
and events outside I continue to affect the chronological gates. The
size term is |I|, not H for every nonempty or empty time slice.

## Exact random-offset accounting

For an actual exchange e of numeric span delta_e=a-b, the probability
over uniform o that its ranks lie in DIFFERENT blocks is exactly

    p_e = min(1,delta_e/H).                         (IP3)

Truncating the two terminal blocks to the finite rank interval does not
change this fact. If C_o counts separated exchanges and W is total fee,
then summing internal counts gives W-C_o, while summing boundary counts
gives 2 C_o, not C_o. Summing IP2 over this same partition would give

    W-C_o <= C n log(d+2) + 2C C_o,
    W <= C n log(d+2)+(2C+1) C_o.                  (IP4)

Now choose any 0<epsilon<1/(2C+1), and let W_large count the actual
exchanges with delta>=epsilon H. By IP3,

    E C_o <= epsilon W + W_large.

Taking expectation in IP4 and absorbing the epsilon W yields

    W <= [C n log(d+2)+(2C+1)W_large]
                                  /[1-(2C+1)epsilon]. (IP5)

For example epsilon=1/[2(2C+1)] gives

    W <= 2C n log(d+2)+2(2C+1)W_large.             (IP6)

This proves that a LINEAR boundary bill in the missing local theorem is
sufficient; no union bound, independently optimized rank cut, packet
injection, or endpoint relocation payment is being hidden.

## Interface with the genuine two-bank geometry

At physical scale sR in the paid two-bank word, the true entry quadratic
capacity and actual g>=sR give a total O(n/epsilon) for all phase exchanges
of rank span >=epsilon*sR. Set H=ceil(sR), which is integral here.
Then (IP5), if proved separately for each true bank with a uniform C,
would yield the honest phase fee

    W_phase <= C' n [1+log(d+2)].                  (IP7)

The energy bound pays W_large for BOTH real banks together. Summing the
new logarithmic term over binary levels gives the familiar log-squared
scale, so IP7 alone would not yet improve the binary wholeword order.
It would be a strong actual price theorem, but growing radix must still
avoid one fresh log(d) term for each valuation.

For a prospective general-radix window, the same absorption works if a
version of IP2 covers the WHOLE actual window with coefficient c(B) on
|I|log(d+2), plus an arbitrary finite additive arity bill A(B)|I|,
and with a finite boundary coefficient K(B). One may choose

epsilon=1/[2(K(B)+1)] and put the paid large-span bound into the arbitrary
arity bill. Thus the boundary coefficient itself may be ANY computable
function of B. The productive requirement remains c(B)=o(log B), not a
uniform constant on the external-event bill. The complete nonmatching
window does not have fixed physical roles, so the single-entry property
must then be supplied by an enlarged state, or proved jointly across
its actual valuation banks. This is a real missing hypothesis.

## Stronger interface: the boundary coefficient may grow with log q

The requirement above that the boundary coefficient be constant was
unnecessarily restrictive. The width H is a free numeric partition scale;
it need not equal the physical scale sR. There is a simpler exact bound
that uses the SAME whole-phase quadratic clock directly.

Put D=sum_e delta_e for all actual exchanges of the phase. For ordinary
insertion exchanges at actual gaps g_e>=G, quadratic drop is exactly
2g_e delta_e, so

    D <= Q_entry/(2G).                              (IP8)

For a genuine growing-radix phase, G=sR and the true cofinite entry gives
Q_entry<=C_B n(sR)^2, with C_B a finite computable arity function. Hence

    D <= (C_B/2) n sR.                              (IP9)

For every H, IP3 gives E C_o<=D/H, without a span split. Suppose the
missing local estimate has the broader shape

    internal_I <= a(B)|I| + c(B)|I|log(q+2)
                                    +K(B,q) boundary_I. (IP10)

Sum over ONE actual numeric partition and average as before:

    W <= a(B)n+c(B)n log(q+2)+(2K(B,q)+1)D/H.        (IP11)

Choosing H>=C_B[2K(B,q)+1]sR makes the last term <=n/2.
Thus ANY finite computable boundary coefficient is harmless PROVIDED
IP10's size coefficient is unchanged at that chosen width. The width
can depend on q and the actual formal phase; it remains one finite,
preselected partition, not a source-dependent optimization.

In particular K(B,q)=K_0(B)log(q+2) is affordable. A potential dynamic
interval theorem of the form

    internal_I <= C (|I|+boundary_I) log(|I|+2)       (IP12)

would also be sufficient for a growing-radix phase, if it held for the
WHOLE actual window and uniform C. Choose
H=A(B) sR log(q+2), where A(B) is sufficiently large. Since R=q+1,
s<=q, log H<=C'[log(q+2)+log(A(B)+2)], and (IP11) then yields

    W_phase <= n [A'(B)+C'' log(q+2)].              (IP13)

All actual q-level phases together would have price
O(n[log_B(q) A'(B)+log^2(q)/log B]), productive under the arbitrary-arity
bootstrap. The unknown interval theorem has NOT been supplied; this
calculation only removes an artificial restriction on its boundary fee.

If instead IP12 is proved separately for each of log B valuation banks,
its |I| term is paid log B times and the gain disappears. The entire
window must share its size credit, or the accumulated size coefficient
must be o(log B). Single-entry physical membership is available inside
fixed-role banks and not yet across the entire nonmatching radix window.

## Noncircularity guard

Root's correction: if IP10 is asserted uniformly for EVERY rank interval,
it already includes I=[0,n), whose boundary count is zero. That one case
directly states the desired whole-phase bound. Enlarging H and then
summing IP10 is therefore not a reduction of the main difficulty unless
the local theorem is available on a genuinely restricted family of small
intervals, with a separately justified permissible maximum width. IP8--13
are exact bookkeeping and identify what coefficients could be afforded;
they do NOT make a uniform all-I theorem weaker than the global target.
A useful concrete next step is small-I internal-unit histories with
single-entry/single-exit physical vertices and actual boundary births,
then a bound sensitive to their local active-vertex complexity.
