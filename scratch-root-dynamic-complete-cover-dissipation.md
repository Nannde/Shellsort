# Optimal predictable full covers have free reoptimization but an unavoidable initial log

2026-10-14. Root alone. All-size dynamic-cover drift and exact
dissipation identity; not Lean-verified. Uses409's actual external-
update block budget. The optimal cover LP is a bounded computational
oracle, not a polynomial optimizer or final complexity theorem.

## Full coverage is required before revealing the next color

For a current state x of a fixed properly colored fixed-role graph G,
let R(x) be the optimal static nonnegative fractional local-cover-Phi
price defined in409, covering EVERY current available inverse edge.
All admissible blocks U,V satisfy that their CURRENT internal inversions
are available in G. The graph does not change; the block certificate
is chosen based on the exposed state, before the next color is known.
Singleton-edge blocks give feasibility. Zero-coverage blocks may be
removed; all remaining costs are positive. A finite LP optimum is
attained, and a deterministic tie rule gives a predictable optimizer.

This value needs no remaining-color mask: a processed edge is currently
ordered and stays inert, so every currently inverted edge is unprocessed.
The admissibility and inverse-cover constraints concern the current
array and G, while the actual conditional law is still uniform over
the GLOBAL unprocessed colors. No next-color-dependent block selection
is silently treated as predictable.

## Reoptimization itself needs no positive price

Choose an optimal pre-pass cover (alpha_b,U_b,V_b) at x. Its blocks
stay admissible after any actual color, because missing ordered pairs
remain ordered. The next inverse-edge set is a subset of the current
one, so the SAME weights still cover it. Every old block's Phi decreases
or stays fixed under the actual internal and external updates.

For the actual post-color state x_d define

    S_d=sum_b alpha_b Phi_b(x_d)−R(x_d)>=0.

This is the saving from reoptimizing, not an activation bill. Thus
R is deterministically nonincreasing through every real color pass.
It is also a valid conditional fee potential by409. Merely changing
which optimal full cover is chosen does not create a repricing debt.
This differs from404/408's component normalization, whose old groups
were discarded without remaining a valid cheaper post-certificate.

## Three nonnegative, SAME-history dissipation terms

For one color d, let f_d be its true total fee, and f_(b,d) its true
internal fee within block b. The cover OVERCOUNT is

    O_d=sum_b alpha_b f_(b,d)−f_d>=0.

Let B_(b,d)>=0 be409's internal matching rebate and X_(b,d)>=0 its
external Phi drop, measured after that same internal matching. Define

    Z_d=O_d+sum_b alpha_b[B_(b,d)+X_(b,d)]+S_d>=0.

Each term is evaluated from the SAME state and actual color, with
the pre-color cover held fixed for its measurement. Global remaining
colors are uniform;409's individual block Bellman cancellations give
the exact conditional identity

    E[f_next+R(x_next)+Z_next | exposed history]=R(x).

Therefore paid W+R(current)+accumulated ACTUAL Z is a martingale.
At the end no available inverse remains and R=0, so

    E_WORD W=R(x_0)−E_WORD sum_actual Z.

This is stronger than an upper-bound telescope: it separates actual
loss from fractional overcoverage, internal/external traffic effects,
and reoptimization. It is NOT a bound on the accumulated dissipation.
Proving E sum Z>=R(x_0)−C N would yield a linear budget, but that
statement is still unproved and is equivalent to the desired linear
mean for this representation. The formula alone does not solve it.

## Why merely switching full covers cannot start with O(H) budget

For409's ordinary half rotation, R(x_0)=(H+1)h_H−H exactly. Every
predictable scheme which begins by covering ALL current inverse edges
with nonnegative admissible local-Phi blocks has at least that initial
price, whether or not it later changes blocks or fractional weights.

Thus a generic linear proof cannot simply cite the valid full-cover
supermartingale and bound its initial value by O(H). It must either
prove a large compulsory dissipation, use a genuinely different joint
potential, or begin with only partial coverage and explicitly pay the
future activation/selection mechanism. Later optimization by itself
does not retroactively reduce the initial certificate price.

On that half rotation198 gives E_H=sum_(r=0)^(H−1)f_r<2H, so the
exact cumulative dissipation is R(x_0)−E_H=Theta(HlogH). A linear
mean coexists with a large initial potential and large subsequent
loss. This is a calibration from TWO proved formulas, not a general
lower bound on dissipation for arbitrary input geometry.

The result does not exclude dynamic PARTIAL covers, next-color-aware
certificates with a correctly charged bias, signed block weights with
a new validity argument, or non-block joint energy/transport functions.
Such alternatives are not justified by409's nonnegative full-cover
argument automatically.

## Exact-certified bounded LP oracle and verification

The new oracle enumerates all nonempty source/sink block pairs,
retains only current admissible blocks, and solves the finite covering
LP. SciPy proposes primal and dual numbers; they are reconstructed as
Fractions and EVERY primal coverage inequality, EVERY dual block
inequality, nonnegativity and exact primal/dual objective equality
are checked. Only a successful exact certificate yields a value.
Block/time limits or a failed certificate return UNKNOWN without value.
It is still exponential in vertex subsets, not a general efficient
algorithm or evidence of an all-size complexity rate.

The verifier independently processes numerical colors and checks all
three dissipation terms, conditional global averages and complete-word
telescopes. Half-rotation optima are independently crosschecked by409's
explicit dual and star cover. All-size identities follow from the
block theorem and the old cover remaining feasible, not LP data.

Main worst-case matching and secondary uniform-INPUT expected TOTAL
NlogN remain OPEN/ACTIVE. The next substantive target is an analytic
lower bound on real joint dissipation or an honestly paid partial
activation rule, followed by407's whole-band history and the remaining
deterministic word/comparison obligations.

Completed independent audit:746 complete small macro inputs,760
exact-certified LP states with23296 independently regenerated dual
block inequalities;41453 actual update transitions,13058 exposed
global-prefix dissipations and4370 complete word telescopes. Actual
positive terms include216 internal rebates,4352 external drops and504
reoptimization savings; these optimal bounded covers showed no positive
overcoverage term, which is not an all-size assertion. A forced block
limit returns UNKNOWN without value. Half-rotation exact LP prices are
crosschecked through H5; full dissipation laws through H4 give means
0,0,1/3,19/24. All final checks passed; cumulative general lower remains
unproved.
