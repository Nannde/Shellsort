# Centered defects contract and pay robust actual inversion losses

2026-10-28. A strengthening of MD for comparing ONE baseline source
with ONE prefix-compatible source through the SAME complete word. The
original one-sided mass remains conserved, but its mean vertical offset
cannot change any comparison. This theorem removes that irrelevant
offset and retains actual chronological contraction. It does not assert
a uniform contraction rate or solve the remaining whole-word fee.

## CD1. Convex contraction of the paired raw defect

Let X,Y be two original finite raw arrays, with original-index tie
identities fixed at the beginning. Execute the same complete gap word
on both, carrying those identities. At each actual physical checkpoint
put e_i=X_i-Y_i. Pointwise X>=Y is allowed but is NOT required here.
The sum of e is preserved, so mu=(sum e)/n is fixed through the word.
For every fixed real c and every convex function phi,

    sum_i phi(e_after(i)-c)
        <=sum_i phi(e_before(i)-c).              (CD1)

Each complete pass sorts both raw lists on the same physical runners.
The assertion is the elementary convex matching inequality: pairing
two sorted real lists minimizes the sum of phi of their differences.
To verify it, if x1<=x2 and y1<=y2, the two sorted-pair differences
x1-y1 and x2-y2 lie between the crossed-pair extremes x1-y2 and
x2-y1 and have the same sum. Convexity therefore makes their total phi
no larger. Uncross every inverted pairing of the two finite lists.
Original-ID tie resolution does not change the sorted raw list.
Apply this on every real runner, with phi(. - c), to prove CD1.

Consequently the actual quantities

    C1_t=sum_i |e_t(i)-mu|,
    V_t=sum_i (e_t(i)-mu)^2                       (CD2)

are nonincreasing through ALL common passes. The same holds for every
fixed center c; mu is useful because it is both invariant and minimizes
the quadratic defect. No input is recentered numerically or reset.

The result also holds per common period P for affine-periodic arrays
with the same positive slope. Restrict both arrays to a long common
finite interval. Bounded heights confine each complete pass's inversion
partners and destinations to a bounded physical neighborhood. Except
for a boundary of fixed width, the finite outputs equal the zero-flux
periodic outputs. Finite phi-sums divided by the number of periods
therefore converge to the corresponding per-period sums. Apply finite
CD1 and take this limit for each actual pass. Periodic raw mean defects
are preserved exactly as in MD/QF; this is not an arbitrary alignment
of two separately shifted sorted outputs.

## CD2. A sharper robust-entry transfer on the true inversion graph

At an actual baseline pass entrance, choose a set A of its entry
runner inversions, each oriented from physical left i to right j and
having raw margin X_i-X_j>=tau>0. Let a=|A| and let U bound the TOTAL
selected incident degree of every physical site, not only its outgoing
degree. These are actual named-pair insertion shifts of the baseline.

If a selected edge fails to be a strict raw inversion of Y, then

    e_i-e_j >= X_i-X_j >= tau.

Thus the number of lost selected edges is at most

    B_edge/tau,    B_edge=sum_(ij in A)|e_i-e_j|. (CD3)

Every surviving strict edge is an actual Y insertion shift, regardless
of how Y resolves other raw ties. Therefore

    W_Y >= a-B_edge/tau
        >= a-U*C1/tau.                          (CD4)

The last inequality follows by centering each edge difference at mu
and summing its two endpoint absolute defects. There is no extra
factor two: U already bounds total incident degree. A constant vertical
defect contributes exactly zero, even if its one-sided mass is large.
Using another fixed c in C1 also gives a valid bound.

Cauchy--Schwarz and (e_i-e_j)^2<=2[(e_i-mu)^2+(e_j-mu)^2] give

    B_edge<=sqrt(2*a*U*V),
    W_Y>=a-sqrt(2*a*U*V)/tau.                    (CD5)

Another valid bound uses bad vertices: any lost edge has an endpoint
with |e_i-mu|>=tau/2. There are at most4V/tau^2 such vertices, giving

    W_Y>=a-4U*V/tau^2.                          (CD6)

For a common complete history, apply these bounds to each selected
pass and sum the SAME actual evolving baseline and comparison arrays.
Keep its actual C1_t or V_t, which contract by CD1, or upper-bound them
by their initial values. The best of these bounds and the original MD
one-sided outgoing-degree bound may be used at each pass. All actual
unselected/intervening operations remain in both histories.

## CD3. What the strengthened coupling does and does not establish

WP's full-prefix lower envelope has Y<=X and invariant total mass E.
Its mean E/P survives even if its nonconstant error almost disappears.
CD avoids billing that mean at every later shrinking scale. It is a
genuine improvement to the actual transfer estimate, not a claim that
successful-move counts are monotone under pointwise ordering: patched
sources can have more later moves than their baselines.

Convex contraction alone does NOT prove that C1_t or V_t decreases by
the amount needed when physical gaps shrink. In particular replacing
them by initial bounds can still lose control after a long scale range.
A whole-word lower transfer needs an actual quantitative decay/load
argument, or exact compatible source dynamics. An all-input upper
needs its own actual fee payer. Neither follows from CD1 by itself.

The new independent finite checker executes the two ordinary key arrays
with original ties, verifies exact mean-centered first, second and
fourth moments and the raw edge-variation/degree/quadratic transfer
inequalities at every real pass. It includes ordered and unordered
original raw pairs. The separate existing periodic patched-WF history
also verifies centered contraction on its unchanged inputs.

## CD4. A rank-separated disagreement pays from the ACTUAL quadratic drop

The convex matching mechanism is classical and already appears in the
project's `scratch-route-gradient-convex-order.md`. The following is a
quantitative use of its actual drop, distinct from merely bounding the
defect level or re-proving the registered section307 whole-word numeric
label Lipschitz theorem.

Suppose both current numerical arrays have distinct values with spacing
at least s>0. On a current runner call a pair of physical sites discordant
if their X and Y value orders are opposite. Write D_g for all such pairs
on all current runners, and V=sum_i(X_i-Y_i)^2. Then

    (V_before-V_after)/2
      >=s sum_(ij in D_g)|X_i-X_j|,
    (V_before-V_after)/2
      >=s sum_(ij in D_g)|Y_i-Y_j|.               (CD7)

For a proof relabel one runner's physical pairs in increasing X order;
this is only an analytical enumeration. Bubble-sort its associated Y
list. Each discordant original Y pair crosses exactly once, and every
adjacent uncrossing increases sum XY by
(adjacent X spacing)*(crossed Y spacing), at least s times that Y pair's
spacing. Initial and final sums of squares of X and Y are unchanged,
so twice this correlation increase equals V_before-V_after. This proves
the second bound. Exchange X and Y for the first. Original spacing
persists because the actual operations only permute each original set.

Any selected actual baseline runner inversion of X that is absent in Y
is a discordant pair. If all selected margins are at least tau_t, its
lost count L_t therefore satisfies

    tau_t L_t <=(V_before(t)-V_after(t))/(2s).     (CD8)

For the SAME full word, including all intervening operations,

    sum_t tau_t L_t <=V_initial/(2s).            (CD9)

There is no per-pass residence factor and no assumed decay rate: each
loss is paid from the actual drop when it occurs. This is a weighted
loss bound, not an unweighted small total unless the margins and initial
bank supply one. The initial bank can still be too large for the target.

## CD5. One original quantile relabelling supplies the separated comparison

There is a precise bridge from a raw prefix patch to CD7. Assume the
FINITE ORIGINAL baseline X has distinct raw values separated by s>0.
Let the original raw Y use its fixed original-index tie order. Construct
Z ONCE: the key of Y of original lexicographic rank k is assigned the
k-th smallest ORIGINAL X value. Z has the same multiset as X and
spacing s. It has exactly the same complete comparison trace as Y
under every fixed word, including successful moves and failed comparisons.
No current state or output is relabelled again.

For any constant c and p>=1, monotone matching of the original sorted
lists gives

    ||Z-(Y+c)||_p <= ||X-(Y+c)||_p,
    ||X-Z||_p <=2||X-Y-c||_p.                   (CD10)

Raw Y ties are harmless: any permutation within a tied group has the
same matching cost, while the fixed original identities determine the
actual trace. X need not consist of consecutive integers. In particular,
with c equal to the original mean X-Y,

    V_initial(X,Z)<=4 sum_i(X_i-Y_i-c)^2.       (CD11)

Apply CD7--9 to the real histories of X and Z, whose values stay
s-separated, and transfer Z's identical fees back to the ordinary
once-ranked original Y. The resulting robust-baseline loss bound is

    sum_t tau_t L_t
       <=(2/s) sum_i(X_i-Y_i-c)^2.              (CD12)

The spacing hypothesis must be verified on the ORIGINAL finite raw
baseline; it must not be inferred merely from a periodic final profile
or a boundary-free model. If necessary X itself may instead be original
ordinary ranks, but then its raw-margin supply and initial coupling bank
must be proved in those rank units. Formula CD12 does not do that for
free. Scans are identical for the fixed finite word. Z and Y have
identical actual comparisons; this does not assert that X's and Y's
comparison totals differ by their move-count difference.

## CD6. The concrete WF baseline meets the ORIGINAL spacing hypothesis

Take WF's concrete beta_j=H/4 on chosen lower full digits, with dyadic
saved period P=M B^(m-2) and P dividing H/4. This holds in its stated
production range; at a partial top it must be checked explicitly as
b_top B>=4M. All parameters here are integers. For the old unit c and
u=c^(-1)i mod P, the current coefficient satisfies

    gamma_j=2g_j-H/4 ==2c B^j (mod P).

Let mask(u) retain exactly the selected low binary bits of those digit
places and set the other bits to zero. The ORIGINAL baseline obeys

    X(i) ==c [u-2mask(u)] (mod P).               (CD13)

Bit masking preserves congruences modulo every power of two. If u-v
has exact 2-adic valuation k<log2 P, then mask(u)-mask(v) is divisible
by2^k, so [u-2mask(u)]-[v-2mask(v)] has the SAME exact valuation k.
The map in CD13 is injective, hence bijective, on the P residues.
Since X(i+P)=X(i)+P, X is a true integer bijection of the whole line.
Every finite original restriction consequently has distinct integers
with spacing at least1. It need not contain a consecutive interval;
CD5 requires only separation, not an artificial boundary-free ranking.

For the genuine WP lower patch Y, both original heights lie in [-D,0],
so 0<=e_i=X_i-Y_i<=D. On any finite original restriction,

    sum_i(e_i-mean(e))^2 <=D sum_i e_i.

CD12 therefore supplies the true whole-word weighted robust-loss bank

    sum_t tau_t L_t <=2D E_finite.              (CD14)

For this WF APPLICATION the common comparison word starts at the
CURRENT checkpoint: the real prefix-compatible Y, and hence its once-
relabelled Z, first executes the entire preceding prefix inertly. The
analytical baseline X is then compared through the common FUTURE word;
it is not asserted to have survived that earlier prefix unchanged.
Executing the non-held prefix on X would generally destroy the explicit
WF starting field. All real Y/Z prefix comparisons and scans remain
paid separately. CD14 controls every shared future pass with no reset.

If the finite length is a multiple of the common saved period, then
E_finite=(N/P)E_period exactly. Otherwise sum its actual original defects
or retain the incomplete-period remainder explicitly. This connects
WP's original raw patch to one separated ordinary comparison trace
without assuming that the final raw quantiles are consecutive.
The bank can still be too large as physical scales shrink; CD14 does
not claim a final matching lower or a small arbitrary-input upper.
