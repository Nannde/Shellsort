# Ordinary selection on a regular spectral host: a paid small-core tail

2026-10-19. A new extension of CF, retaining ONE actual ordinary history
and a fixed properly colored bipartite host. It is not an implementation
by legal gap sorts and does not regularize a physical giant core for free.

## ES1. The theorem

Let G be a simple d-regular bipartite graph on q left and q right vertices.
Its adjacency matrix obeys

    ||A-(d/q)J||_(2->2) <= lambda,  0<=lambda<=d.

Color its edges properly with c colors (each color is a matching; empty
slots permitted). Execute the colors in one uniform random permutation,
comparing ordinary distinct keys and always putting min on the left.
For every FIXED ordinary entry,

    E W <= C q [1+(lambda/d) log(2d)].             (ES1)

C is absolute. In particular lambda/d <= c1/log(2d) gives O(q)
ordinary expected successes. This differs from a general proper-color
harmonic estimate: near-complete spectral mixing pays the long initial
part and only the actually reached small median-mistake core uses the
harmonic tail. No separate maximum is taken at different thresholds.

## ES2. Current ordinary median stock

Use CF's actual state: low ranks1,...,q; high ranksq+1,...,2q;
m=number high-left=number low-right. Let a(A) be the number of ALL
correct high-right keys less than a high-left A, and symmetrically let
a(B) count ALL correct low-left keys greater than low-right B. Define

    Phi = sum_mistakes log(1+a/m),  0<=Phi<=2q/e.

CF's whole-matching argument still applies on any subgraph. An actual
high/high success A>B gives at least log((m+a)/(m+b)) potential drop,
where b is the lower-value rank of B among ENTRY correct high-right
keys. Simultaneously swapping the entire matching cannot weaken this
bound. Median fixes raise Phi by at most two each. Proper coloring
permits iid uniform color exposures, with each edge marginal1/c, since
every repeated color is an exact no-op and first-discovery order is
uniform. No independence between edges inside one color is needed.

## ES3. Spectral error for a numerical staircase has no log q loss

For subsets S,T, expander mixing gives

    |e(S,T)-(d/q)|S||T|| <= lambda sqrt(|S||T|).     (ES2)

Order the n=q-m correct high-right vertices increasingly, with indices
b=0,...,n-1. Each high-left A is allowed precisely the prefix b<a(A)
for its same-half inverse pairs. A staircase on at most m left vertices
and q right vertices has total edge count at most its density prediction
plus C lambda sqrt(mq). To prove this without a logarithmic factor,
partition its nonempty prefixes by

    2^k <= a < 2^(k+1),   k=0,...,floor(log2 q).

For bucket S_k, enlarge its neighborhood to the first min(q,2^(k+1))
right vertices. The enlarged density is at most twice the bucket's true
density contribution. The errors sum to at most

    lambda sum_k sqrt(|S_k| min(q,2^(k+1)))
      <= C lambda sqrt(mq),

by Cauchy and the geometric sum of prefix lengths. Thus the actual
same-half inverse edge count E_same satisfies

    E_same <= 2(d/q) sum_allmistakes a + C lambda sqrt(mq). (ES3)

The symmetric low/right staircase has the identical bound. Constants
absorb the two halves. This applies to the actual current rank order;
no random key order or fixed interval rank partition is assumed.

## ES4. The log-decrement kernel has the same bounded spectral error

For high-left A and correct high-right B of index b<a(A), write

    log((m+a)/(m+b)) = integral_b^a du/(m+u).

For u>=0 let S_u={high-left A:a(A)>u}; let T_u be the prefix of
correct high-right vertices with index b<=u. Up to the zero-measure
integer endpoints, the sum of log decrements over the ACTUAL graph's
high/high inverse edges is exactly

    integral_0^n e(S_u,T_u) du/(m+u).              (ES4)

Its difference from the complete-density prediction has absolute value
at most

    lambda integral_0^q sqrt(m min(q,u+1)) du/(m+u)
       <= C lambda sqrt(mq).                     (ES5)

For the last bound, split at u=m and use sqrt(u+1)/(m+u)<=C/sqrt(u)
for u>=max(1,m), and integrate. The u<min(1,m) part is bounded by
lambda/sqrt(m)<=lambda sqrt(mq) for integer m>=1. This is the step that
avoids paying a separate spectral error for every numeric-rank bit.
The low/right kernel is symmetric.

For an individual a>=m, the complete host sum over b=0,...,a-1 is at
least c0 a, c0=.5 log(4/3), by CF4. Hence, if L=sum_(a>=m) a across
both halves, the conditional expected drop has the bound

    E[Phi_before-Phi_after | state]
      >= (c0 d L/q - C lambda sqrt(mq))/c
           - 2 E[F | state].                    (ES6)

All small-a terms in the integral are nonnegative and can be discarded
ONLY after evaluating their complete-density contribution; their signed
graph error has already been retained in ES5.

## ES5. A monotone mistake-count reserve pays the spectral error

The m high-left and m low-right vertices give

    E[F | state] = e(H_left,L_right)/c
      >= [(d/q)m^2-lambda m]/c.                  (ES7)

The sum of a over the small-a mistakes is at most2m^2. Combining ES3
with ES6 bounds the whole expected same-half success rate by a constant
times the SIGNED Phi drift, plus Cdm^2/(qc), a constant times F, plus

    C lambda sqrt(mq)/c.

Put epsilon=lambda/d. For epsilon>0 choose

    s = min(q, max(1, ceil(2 epsilon q))).

If lambda=0 set s=0. Whenever m>s, ES7 gives

    E F >= d m^2/(2qc),
    [lambda sqrt(mq)/c]/E F <= 2 epsilon (q/m)^(3/2).

In particular dm^2/(qc)<=2E F. Thus there are absolute alpha,beta,K0
such that, at EVERY actual state with m>s,

    E[W_phase | state]
      <= alpha E[Phi_before-Phi_after | state]
         + beta E F + f(m) E F,

    f(m)=K0 epsilon (q/m)^(3/2).                  (ES8)

The extra term must be paid, not discarded or pointwise absorbed. Define
on integer0<=m<=q the ONE nonnegative monotone reserve

    R_s(m)=sum_(k=1)^m f(max(k,s)).

For every actual phase at m>s with F median fixes, m_after=m-F and

    R_s(m)-R_s(m-F)>=F f(m).

This remains valid on a phase that overshoots below s, since the
derivative is held constant below s. Its initial size is bounded by

    R_s(q) <= C epsilon q^(3/2)/sqrt(s)
             <= C q sqrt(epsilon),

when2epsilon q>=1. If2epsilon q<1, s=1 and the bound is at mostCq
as well. Therefore alpha Phi+beta m+R_s(m) is an actual conditional
supermartingale payer before the stop m<=s, with initial cost O(q).
Stopped finite summation pays the ENTIRE threshold-crossing phase.
This improves the earlier exponent2/3 obtained by demanding the error
be pointwise absorbed into median fixes; the integrated reserve is
essential. No independent input is selected at the stop.

## ES6. The small-core tail is genuinely paid

At the stopping state, at most s high keys are on the left and s low
keys are on the right. Every future success touches at least one of
these current mistake PHYSICAL vertices: a correct low left value can
only decrease and never become high; a correct high right value can
only increase and never become low. Thus the set of mistake vertices
only shrinks, although their same-half key identities may change.

Apply the registered194 source/right competition harmonic argument to
the s current high-left physical vertices and symmetrically to the s
current low-right physical vertices, retaining the SAME future random
color law. Their current inverse degrees are at most d. Every future
success is charged to at least one of these vertices, so

    E[W_tail | actual stopping state] <= 2s H_d.  (ES9)

The state can be random: the future unexposed color order is uniform
conditionally, or equivalently one can use the future iid color stream.
Previously exposed colors have no inversions and are no-ops. Since
s<=2epsilon q+1, ES9 is at mostC epsilon q log(2d)+C log(2d).
The last additive term is absorbed into Cq because d<=q. If s=q,
epsilon is bounded below by an absolute constant (apart from bounded
q), and the harmonic theorem alone gives qH_d within ES1. If lambda=0,
the error vanishes and the complete-host CF argument runs through m=0
without a tail. This proves the strengthened ES1.

## ES7. Exact remaining implementation obligation

The theorem is useful only for a REAL fixed-role graph whose color
phases are actual matchings and whose regular spectral support has
already been acquired. It does not turn a triangular Ferrers host into
a regular graph, does not treat low-degree boundary vertices as free,
and does not dominate the extra ordinary exchanges of a smaller full
insertion gap by an ideal matching. It may help a coherent almost-
regular physical bank decomposition or a paid expanding residual core.
Such a construction and its cross-band move accounting remain needed
for the original legal standard-insertion word objective.

Fresh focused check scratch_route_transport_oct19b_spectral_selection_check.py
verifies the exact finite-step staircase/log-kernel integral ES4 on500
ordinary states with290,296 actual sparse cyclic-host edges, terminal0.
This checks the integral representation, not an unproved physical
embedding or a numerical substitute for the analytic spectral estimate.

## ES8. Regularity is unnecessary; real external updates are allowed

Inspecting ES2--6 shows that the theorem requires only a scalar p>0,

    ||A-pJ||<=lambda,  Delta(G)<=D,

and uses rho=pq in place of d in the density prediction. Consequently
for an arbitrary balanced simple host, with epsilon=lambda/rho,

    E W <= C q [1+min(1,epsilon) log(2D)].         (ES10)

For epsilon>=1 use the generic qH_D harmonic bound; for epsilon<1 use
the exact preceding proof with rho replacing d and D in the small-core
harmonic tail. In particular no nearly regular host is regularized by
adding edges, and no missing physical edge is manufactured. The norm
condition itself retains the degree defect and every missing pair.

The same O(q[1+epsilon log(2D)]) INTERNAL service bill remains valid
under real external left decreases/right increases, provided every
global color is a matching, so its internal edges commute with its
external edges. At each actual state define Phi and m using that
rectangle's CURRENT numerical median. CF8 proves that real external
updates cannot raise Phi/c0+C m; more precisely they cannot raise Phi
plus2m. The drift stock in ES5 may enlarge beta enough that alpha Phi
+beta m is externally nonincreasing; R_s(m) is also nonincreasing under
external updates, because m never rises when a left key decreases or
a right key increases (check the numeric-order side-letter word).

For the large-error phase use the internal-first whole-matching order,
then apply those actual external monotone updates. This gives the same
conditional ES8 drift on the ONE history. At the stopping state choose
its current median value tau and freeze that numerical threshold for
tail analysis. Current high-left and low-right PHYSICAL site sets each
have size<=s and remain subsets under every later internal or external
update: left values only decrease, right values only increase. Every
future internal inverse edge touches one of these sets. The registered
source/right harmonic proof remains valid with real external monotone
changes, which only remove current inverse partners. Thus ES9 still
pays the tail. No false balance of the two mistake counts is assumed
after the threshold is frozen and external keys enter/leave the block.

This robust extension requires ONE proper global color at a time. If a
proposed ideal color is implemented by TWO full physical gap passes,
external edges of the first pass may touch intended internal edges of
the second, so the commute argument cannot be reused without a new
proof. A simple monotone-coordinate sandwich is false: for entry pair
(left10,right0), externally increasing right to20 before its comparator
leaves actual left10, whereas the ideal comparator output has left0.

For separated physical windows of widthw and separationq>3w, the
complete rectangular host is instead directly colored by its2w-1
physical differences q+delta, -(w-1)<=delta<=w-1. All those gaps are
long and lie in one matching band if its actual cofinite entry has
been acquired. A single gap is one proper global matching color;
arbitrary bank-exterior gates of that SAME gap commute as required.
There is therefore no need to package two long gaps into one artificial
cyclic color. Such complete/sampled rectangles are legitimate service
objects, with all external successes still requiring their own coverage
or payment in the whole-word construction.

The same derivation works for an actual p-by-r rectangle, without dummy
padding: take the current threshold after rank p among its p+r actual
keys, so high-left and low-right mistake populations are equal. With
Q=max(p,r), ||A-mu J_(p,r)||<=lambda, Delta<=D, use rho=mu Q and
epsilon=lambda/rho. Each rank-staircase side has at mostQ partners,
the drift error is C lambda sqrt(mQ), and median-fix density is mu m^2.
The preceding stopped reserve therefore gives

    E W_internal <= C(p+r)[1+min(1,epsilon)log(2D)].

If one side is empty the bill is zero. Otherwise Q<=p+r<=2Q, so the
normalizations differ by at most two. This retains the TRUE population
imbalance: restricting a physical Toeplitz window to its actual fixed
source/sink sites preserves the spectral error norm but can enlarge
epsilon because the reference density population changes. Such a
restriction is not automatically a linear service bank.
