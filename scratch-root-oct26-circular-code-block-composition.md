# Paid block composition through one real circular anchor

2026-10-26 solo continuation; unregistered, not Lean verified.
This provides a constructive composition rule, not a new asymptotic bound.

Let an already executed rational code U have subadditive defect d_U,
and let an integer m>=2 satisfy d_U(1/m)<=epsilon. The anchor must
be genuinely obtained by U; no zero-cost cyclic subgroup is assumed.
Let V be a finite chronological code (x_i,alpha_i), with explicit
earlier-parent subsets A_(i,k), k=2,3, and a terminal cover of height C.

For each parent witness put

    rho_(i,k)={k*x_i-sum_(j in A_(i,k))x_j},
    ell_(i,k)=sum_(j in A_(i,k))x_j+rho_(i,k)-k*x_i in Z,
    nu_(i,k)=(-ell_(i,k)) mod m in {0,...,m-1}.

Define forward rational coefficients

    zeta_i=max_(k=2,3) [nu_(i,k)+sum_(j in A_(i,k))zeta_j]/k.
                                                               BC1

Append the scaled requests y_i=x_i/m with allowed costs

    gamma_i=alpha_i/m+epsilon*zeta_i.                    BC2

These requests satisfy both true chronological parent inequalities.
Indeed use the scaled earlier subset, nu copies of the ACTUALLY held
anchor, and the positive residual rho/m. Their position sum is
k*y_i modulo1, their residual cost is at most rho/m, and their total
cost is at most

    [sum alpha_j+rho]/m
       +epsilon[nu+sum zeta_j] <= k*gamma_i.

All uses of repeated generators are justified by subadditivity, which
the complete chronological parent rules preserve. Only requests whose
allowed cost improves the current metric need be retained. Alternatively
execute the least-cost parent-certified acquisition at that residue;
it produces a metric no larger than the allowed-cost one. Thus this is
a genuine ordinary paid-prefix compiler after the RL4 integer lift.

## Terminal covering and the exact carry charge

For any target s modulo1, choose a covering subset A for {m*s} in V.
Its positive residual rho gives sum x_A+rho={m*s}+ell for an integer
ell. Add nu=(floor(m*s)-ell) mod m copies of the anchor. The resulting
scaled position is exactly s modulo1. Its cost is at most

    C/m+epsilon[nu+sum_(j in A)zeta_j].

Consequently, writing the maximum over the SUPPLIED finite cover,

    C_(U followed by scaled V) <= C/m+epsilon L,
    L=(m-1)+max_cover_A sum_(j in A)zeta_j.             BC3

The formal appended count is at most |V|, and the old U count remains
paid. Position denominators divide lcm(D_U,m*D_V). The appended
reciprocal-cost resource is at most m*sum_i1/alpha_i, since gamma_i
is no smaller than alpha_i/m. No independent best input is substituted
between U and V: both are one fixed chronological construction.

## A universal non-exponential bound for the carry coefficients

Put A_i=sum_(j<=i)1/alpha_j. Then

    zeta_i <= ((m-1)/2)*alpha_i*A_i.                  BC4

To prove this, bound each earlier zeta_j by
((m-1)/2)*alpha_j*A_(i-1). Each parent certificate satisfies
sum_(j in A_(i,k))alpha_j<=k*alpha_i. Hence BC1 is at most
((m-1)/2)*alpha_i*A_(i-1)+(m-1)/2, proving the induction.
Since every terminal covering subset has total alpha at most C,

    L <= (m-1)(1+C*A_|V|/2).                         BC5

The exact BC1 value can be smaller and is independently checkable.
Thus the price of periodic carries can be paid without an exponential
in |V| error estimate. The previous scalar rational model did not
authorize scaling a code without this anchor and carry payment.

## What this changes in the constructive search

Rather than optimize a completely new word at each target scale, one
can search for reusable blocks V and an efficient shared way to obtain
their anchors. To obtain, for example, C_new<=2C/m, it suffices to pay

    epsilon <= C/(m*L).

For m=2, the anchor has a simple exact acquisition: request x=1/2
t times, with successive costs1/(2*3),...,1/(2*3^t). Its double is0
and its triple is1/2 modulo1, so each request's parents are valid and
d_U(1/2)=1/(2*3^t). This proves a concrete reusable construction, but
re-paying t=Theta(log(1/epsilon)) independently at every binary level
returns a quadratic logarithmic count. No loglog saving is inferred.
The positive remaining target is to SHARE anchor acquisition across
growing blocks, or find arities with substantially cheaper anchors.

## Guaranteed finite anchor construction and fresh calibration

For any fixed m, process the nonzero grid points j/m,1<=j<m, in
increasing order, using the current tight parent cost each time.
Let M be the maximum current defect on this grid before a sweep.
Both parent points remain on the grid and all defects only decrease,
so an updated point has new defect at most M/2. A skipped point was
already no larger than its parent price, also at most M/2. Therefore
each full sweep halves the maximum grid defect. This obtains the
needed anchor using at most (m-1)ceil(log_2(1/epsilon)) actions.
This baseline is fully paid and uniform, but too expensive for the
desired growing-arity saving. It is not the missing shared-anchor bound.

scratch_root_oct26_code_composition.py implements BC1--5 with exact
fractions and this actual anchor acquisition. Twenty completed cases
(source words of3,6,12,30actions and m2,3,4,5,8) checked every true
scaled-parent price against BC2, every carry coefficient against BC4,
and the exact terminal supremum against BC3. Each complete composed
word was then converted to an independent CC parent/interval-cover
certificate and checked. All passed. No word counts are extrapolated.

## Depth-based slack gives a stable block with no accumulated carry price

There is another explicit construction useful when BC1 coefficients
are inconvenient. Let h_i=1+max_(j in A_(i,2) union A_(i,3))h_j,
with an empty maximum0, H=max_i h_i, alpha_min=min_i alpha_i.
Fix any rational eta>0 and set lambda_i=(1+eta)^h_i. If the
genuinely obtained anchor satisfies

    epsilon <= 2*eta*alpha_min/[m(m-1)],               BC6

then the scaled requests y_i=x_i/m with allowed costs

    gamma_i=lambda_i*alpha_i/m

have true parents, and the final bound is

    C_new <= (1+eta)^H*C/m+(m-1)*epsilon.             BC7

Proof: every earlier parent-witness index has depth at most h_i-1.
Its scaled cost, together with the positive residual rho/m, is at
most (1+eta)^(h_i-1)*k*alpha_i/m. The parent carry costs at most
(m-1)epsilon<=2eta*alpha_min/m, which is no greater than the
remaining slack
k*eta*(1+eta)^(h_i-1)*alpha_i/m for k=2 or3.
Thus each chronological parent is paid. For terminal coverage use
the old subset and at most m-1 anchor copies; its inflated subset
price is at most (1+eta)^H*C/m. This proves BC7.

Taking eta=1/H gives inflation at most3, uniformly for H>=1. For
m>=6 and epsilon also at most C/[2m(m-1)], the new height is at
most 7C/(2m). There are at most |V| appended requests, as before.
The actual tight compiler can do better and can skip redundant ones.

This exposes a different reusable resource: the DEPTH of a supplied
positive parent DAG and its minimum action cost, rather than the
number of codewords in the terminal cover. Obtaining the anchor at
precision BC6 is still a required paid step. In particular this
lemma does not prove a logarithmic or loglog-improved total count by
itself; replacing the anchor cost by zero would invalidate it.

The exact implementation compose_slack was run on3source blocks:
3actions/m6,12actions/m6,30actions/m8. All parent inequalities,
BC7 bounds, and independent complete CC certificates passed. The
actual paid anchor counts were23,33,73 respectively, before appending
3,12,30actions. These large prefix charges are retained explicitly:
the stable block is not yet an efficient global construction. The
30action source has parent DAG depth12 and alpha_min1/768. Saved
results: scratch-root-oct26-depth-slack-composition-lab.json.
