# Local action means lose harmonic recourse; shared-WORD innovations retain it

2026-10-16. Root alone. An all-size obstruction to replacing coupled
local action traffic by differences of separate mean actions, plus
an exact actual-filtration energy interface and a compatible linear
complete-core calibration. Reuses392 matching sensitivity,393/394
legal complete-core embedding and exact harmonic fees,434/446 endpoint
gauge. Finite conditional expectation orthogonality/Doob isometry
are classical; no priority claim. Not Lean-verified. No general linear
macro budget or original matching complexity bound is established.

## The vector of individual local means still loses a logarithm

Use393's ordinary FULL-macro embedding, m>=1,H>=m^2+1, active left
coordinates0,...,m-1 and right coordinates m,2m,...,m^2. Every active
pair has a DISTINCT real diagonal color; all other numeric keys are
truly inert below/above the active range. Thus the restriction of
the ONE uniform FULL WORD is exactly a uniform edge order on K_m,m.
All active numeric left keys exceed all active right keys.

At the central rank, the lower threshold has m sources/m sinks;
the upper threshold deletes the marked source z. Let
D_e(omega)=1_{e in M_lower(omega)}-1_{e in M_upper(omega)}, using the
SAME full word omega.392 proves their difference is one alternating
path, so D_e in{-1,0,1} and

    alpha=|M_lower\M_upper|, beta=|M_upper\M_lower|,
    2r=E(alpha+beta)=sum_e E D_e^2.

The lower matching is perfect; the upper saturates its m-1 sources.
By uniform complete-graph symmetry, every existing source chooses
each of the m sinks with probability1/m in BOTH protocols. Therefore

    mu_e:=E D_e =1/m on the marked source's row,
                     0 on EVERY other edge,
    ||mu||_1=1, ||mu||_2^2=1/m.                     (1)

393's actual harmonic law gives alpha=(1+h_m)/2 in expectation,
beta=(h_m-1)/2, hence

    E||D||_1=h_m, r=h_m/2.                         (2)

Thus the estimator(1/2)||E D||_1 undercounts actual centered recourse
by factor h_m, although it retains EVERY individual edge mean. On
the nonmarked rows all mean changes vanish while their total actual
expected gross traffic is h_m-1. This is stronger than observing
that only total matching cardinality changes little: localization
to all individual edges has still averaged away the coupled paths.

It rejects the specified replacement of E|difference| by |E difference|,
or any fixed-multiple upper using the latter l1 norm. It does NOT
exclude arbitrary nonlinear potentials of many local actions, higher
joint statistics, or their full-mask dependence. No information-
theoretic impossibility for every possible marginal-based algorithm
is asserted. Different matchings are never resampled independently.

## Exact finite shared-WORD innovation energy

The following works for any fixed-role proper-colored graph. Fix
ONE numeric input/rank edge and expose its actual uniform color
word through filtration F_t. Write Z_t=E[D|F_t], a vector over the
REAL available physical edges. Then Z_0=mu, Z_T=D and

    E||D||_2^2=||mu||_2^2+
                     E sum_t ||Z_(t+1)-Z_t||_2^2.    (3)

Proof: expand squared norms one round at a time; the mixed term
has conditional mean0 since E[Z_(t+1)-Z_t|F_t]=0. All sums are finite.
No independence between ranks, edges, color batches or thresholds is
assumed. Because D_e^2=|D_e|, this is an EXACT unit-move interface:

    r(B,z)=1/2||mu(B,z)||^2+1/2 E sum_t||Delta Z_t||^2. (4)

The energy missing from local mean differences is exactly the
quadratic variation of shared-word conditional predictions. It is
not rank-distance weighting or an energy of independently run words.

For an effective-event implementation, let state s=(currentLOW,marker)
and u(s)=expected FUTURE signed matching difference.392 allows first
GLOBAL active color to be uniform over C(s), with all background
gates of the selected matching executed. Let delta_c be this event's
actual signed new matching-difference vector, and s_c its true next
state. The previously accumulated difference is fixed; hence

    u(s)=average_c[delta_c+u(s_c)],
    gamma(s)=average_c||delta_c+u(s_c)-u(s)||^2,
    r(s)=1/2||u(s)||^2+1/2 E sum_actual_events gamma(s_t). (5)

Already processed edges have fixed final status; currently inactive
colors stay inert. Their exposure gives zero innovation, so effective
and full-round forms agree. These analytical skips do NOT remove
their real comparison scans. The signed vector can be computed by
a bounded exact state DP, but that remains exponential, not a general
cost upper. Limits return UNKNOWN without a claimed fee/energy.

## Complete-core local densities have exact all-k formulas

Let L_k be the state with marker in a balanced lower K_k,k, and
upper graph obtained by deleting that marker source. Let R_k have
k ordinary sources/k ordinary LOW sinks plus a right marker that
is a LOW sink only in the upper protocol. The actual complete-edge
word has unique colors; current unmatched pools remain complete.
The expected future inclusion probability of an available edge in
one protocol is1/max(number sources,number sinks).

Applying this to BOTH protocols, retaining their shared next edge,
gives

    ||u(L_k)||^2=1/k, ||u(R_k)||^2=1/(k+1),
    gamma(L_1)=0, gamma(L_k)=(k+1)/k^2 for k>=2,
    gamma(R_1)=1/2, gamma(R_k)=1/k for k>=2.         (6)

These are direct vector calculations for two event types: hit the
marker or execute a common background edge. In L_k their probabilities
are1/k,(k-1)/k, with next statesR_(k-1),L_(k-1). In R_k they are
1/(k+1),k/(k+1), with next statesL_k,R_(k-1). LetV be accumulated
innovation energy, terminalL_0/R_0 interpreted as0. The same true
state recurrences yield exactly

    V(L_k)=h_k-1/k,
    V(R_k)=h_k-1/(k+1), k>=1.                     (7)

At the central m-core, gamma is initially of order1/m, yet the
integrated shared-word energy is h_m-1/m. This locates the actual
harmonic traffic in revealed-order fluctuations, not in static net
edge probabilities. The displayed boundary cases are essential;
the formulas for R_0 or gamma(L_1) are not extrapolated from k>=2.

For completeness the conditional squared jumps BEFORE averaging are
explicit. For k>=2:

    L_k marker-hit: 1; common-background:1/[k(k-1)],
    R_k marker-hit:1-1/[k(k+1)];
        common-background:(k+2)/[k^2(k+1)].

At L_1 the sole hit has jump0; at R_1 BOTH event types have jump1/2.
The complete current inclusion formula1/max(p,q) gives each vector
coordinate; summing squares gives these four values, then the true
event probabilities above give(6). Thus (6)/(7) use actual shared
next edges and direct exact algebra, not an independence model.

## SAME whole-input rank path has a linear joint energy on this family

Use the SAME393 ordinary separated-core input and its complete numeric
rank path; dummy ranks never move. At each of its 2m active rank edges,
one side of the complete current initial graph has exactly m available
vertices and the other side at most m. All existing rows/columns
have inclusion probability1/m. Adding a low sink or deleting a high
source changes expected edge inclusion ONLY in its one column/row.
Thus each active rank edge has ||mu_a||^2=1/m, and

    sum_a||mu_a||^2=2,
    E sum_a sum_t||Delta Z_(a,t)||^2
                   =2 E W-2=4m-2h_m-2.             (8)

Here EW=2m-h_m is the already proved393 compatible SAME-input cost.
All ranks share ONE full word and its filtration; their innovations
are not independent. No different rank attainers are added. A single
central rank has logarithmic innovation, while the entire input's
joint trace energy is linear in its 2m active vertices. This is a
positive all-size calibration of the required compatibility, not a
general joint-energy bound for arbitrary full-band inputs.

## Main proof boundary

Equations(3)--(5) alone are cost identities. The general bound on the
SAME-input joint innovation energy is still missing and is equivalent
to the centered macro mean after paying the static term. We do not
call the identity a new linear theorem or use small DP values as one.
The new all-size negative evidence is(1)/(2): even all local mean
actions lose a harmonic factor if their signed changes are absolutized
after averaging. A valid localization must retain the common-word
coupling, conditional fluctuations or an equivalent joint invariant.

448's quadratic+single-global-action product family remains excluded.
Several localized actions with genuine shared-word energy, nonlinear
odd direction fields, or paid history states remain candidates. None
yet handles397/444 chord/biclique reuse, batch rebates and terminal
reserve in general. Initial acquisition, all-divisor/rank-residue
occupation, deterministic ALL-input word selection, comparisons/scans,
arbitrary N and final original matching bounds remain unfinished.
Secondary original-uniform-INPUT expected TOTAL NlogN is separate OPEN.

Final independent audit:1131 complete ordinary marked-word histories,
1930 explicit full-prefix vector conditional laws,40 exact variance
identities/40 independent event-DP crosschecks,4 complete-core all-word
closed laws,24 direct all-active-edge conditional gamma checks,
160 growing-parameter two-role recurrences,32 rectangular complete
mean checks;25 complete SAME-input rank-matrix word histories with42
full-prefix joint trace checks,24 larger compatible rank/event-DP
checks,60 literal FULL-macro unique-color embedding histories and2
UNKNOWN-without-energy limits. All final runs passed. An initial
unregistered run entered an overly large full-prefix enumeration at
m3; its live process/session was explicitly identified and terminated.
The final driver bounds complete-prefix enumeration to small cases,
labels larger exact event-DP evidence separately, and reran to terminal0.
No failed run is counted as passed, no old frozen driver/source was
modified or run, and finite checks do not replace the all-size proofs.
