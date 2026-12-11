# Chronological one-sided rounding removes the denominator-lcm constraint

2026-10-26 solo research. New unregistered constructive theorem, not
Lean verified. This removes a genuine resource condition from CC5/RL7;
it does NOT prove the remaining growing-word existence/pass bound.

Take any finite rational CC1--3 code (x_i,alpha_i), alpha_i>0, with
explicit earlier positive-subset parent certificates P_(i,k), k=2,3,
and a finite terminal arc cover of height0<C<1. Put

    A_i=sum_(j<=i)1/alpha_j, A=A_t.

The old compatible-grid lift required the denominator lcm D to divide
q. The following construction works for EVERY integer q>=2.

## Parent-respecting horizontal rounding

Proceed in chronological order. Using already computed nonnegative
errors e_j, define

    b_i=max_(k=2,3) (sum_(j in P_(i,k))e_j)/k,
    Y_i=ceil(q*(x_i+b_i))/q,
    e_i=Y_i-x_i, y_i=Y_i mod1, beta_i=alpha_i+e_i.    DR1

Y_i is an UNWRAPPED coordinate; it is allowed to exceed1. The actual
grid request is y_i. In particular y_i=0 is allowed and is inert.
By construction b_i<=e_i<b_i+1/q. Inductively,

    0<=e_i<=alpha_i*A_i/q.                           DR2

Indeed the old parent inequality gives sum_P alpha_j<=k alpha_i.
Using e_j<=alpha_j*A_(i-1)/q in b_i and adding1/q proves DR2.

For an old parent witness let rho={k*x_i-sum_P x_j}. Its rounded
positive residual can be taken as

    rho'=rho+k*e_i-sum_P e_j>=0.

Modulo1 this residual takes sum_P y_j to k*y_i. Its fractional
part costs at most rho', and hence

    sum_P beta_j+{rho'}
      <=sum_P alpha_j+rho+k e_i<=k beta_i.           DR3

Thus the rounded code has valid chronological two- and three-parent
certificates. Its min-plus metric remains subadditive by CC2's proof.
No continuity across staircase jumps is assumed, and no independently
rounded parent equality is used. This is precisely where naive point
rounding could fail.

## One common translation repairs the complete cover

For each subset U in the supplied old cover put e_U=sum_(i in U)e_i,
and let E=max_cover e_U. Since alpha_U<=C, DR2 gives E<=C*A/q.
For ANY circle target s, choose an old covering subset for s-E mod1.
Its old clockwise residual rho obeys alpha_U+rho<=C. The corresponding
rounded subset reaches s using nonnegative residual rho+E-e_U, modulo1.
Consequently its cost is at most

    beta_U+rho+E-e_U=alpha_U+rho+E<=C+E.

The rounded code therefore covers the whole circle with height

    C_round<=C+E<=C(1+A/q),
    A_round=sum_i1/beta_i<=A.                        DR4

There is no perpoint or perarc independently selected translation:
the ONE shift E is used for all targets. The covering argument is
valid even if C+E>=1; then it is merely a weak upper bound.

## Paid ordinary integer compiler for arbitrary q

Start from genuinely held q,q+1 orders. Process the integer residues
r_i=q*y_i. If r_i=0 skip it. Otherwise compute the actual current
least fundamental candidate by AR1/SC2, and execute it only if not
already held. Every executed pass has true2g,3g parents and is a
literal complete insertion pass on the same ordinary input.

The upper RL5/CC4 induction applies to the rounded code (which is
now on the exact q-grid), including overpaid or inert requests. With
R=q+1 the resulting true conductor satisfies

    c(S_final)<=qR*C*(1+A/q)*(1+A/R)-q+1.           DR5

The sharper C+E and A_round may replace the two respective coarse
factors. Actual count<=t, W<=Nt/2, C_key<=3Nt/2 and scans<=Nt on
EVERY lengthN ordinary input holding q,q+1. Vacuous gaps may be
deleted by length. Initial acquisition ofq,q+1 remains an outer fee.

This is an ordinary arithmetic constructor, independent of input
keys. Finite synthesis can be slow; no polynomial synthesis bound
is claimed. A supplied rational code may have huge denominators:
only its prices and finite parent/cover certificates enter DR5.

## Consequence for the global positive target

Suppose for every target k one constructs a computable CC code with
C=Theta(2^-k), A=O(C^-3/2), and
t=O(k²/(log(k+2))^delta), 0<delta<=2. Choose any q of order C^-3/2
large enough that q>=A (constants uniform), without requiring D|q.
Then DR5 gives conductorO(q^(4/3)) with all prefix passes paid.
The EXISTING slowly-varying all-N bootstrap supplies the corresponding
complete O(N log²N/(loglogN)^delta) total bound.

The former additional condition D=O(C^-3/2) is now unnecessary.
The existence of sufficiently short codes with the stated price
resource A remains OPEN. This theorem does not supply those codes
and does not establish a new global Shellsort complexity order.

One may choose q to be a power of two: take the smallest dyadic q
above max(2,B)*C^-3/2, where A<=B*C^-3/2 uniformly. This gives a
bounded-ratio subsequence suitable for the existing all-N bootstrap,
independently of every original position denominator. No uniform
integer-n construction is lost by that choice.

Implementation: scratch_root_oct26_chronological_grid_rounding.py.
Its rounded certificate is checked by positive rational parent sums
and a fresh circular interval union, accepting zero grid positions.
verify_root_oct26_chronological_grid_rounding.py checked24word/q
cases, all with originalD NOT dividingq;20have gcd(q,D)=1.
It checked20961 intermediate metric inequalities,36zero requests,
independent finalDijkstra, and109literal full passes with27195moves
and179937comparisons. Final whole-tail orders were also checked.
Saved scratch-root-oct26-chronological-grid-rounding-audit.json.
The proof is DR1--5, not this finite sample. Not Lean verified.

## DR6: Direct DAG error propagation removes reciprocal prices as well

For a checked original code define

    z_i=1+max_(k=2,3) sum_(j in P_(i,k))z_j/k,
    Z=max_cover_U sum_(i in U)z_i.                    DR6a

Use the SAME DR1 horizontal rounding and the SAME actual integer
least-fundamental requests, without altering the original alpha_i.
Induction on DR1 proves e_i<=z_i/q. The actual normalized Apéry
metric at each already requested point satisfies

    d_hat(y_i)<=alpha_i+e_i+z_i/(q+1).               DR6b

For the induction use the rounded positive parent residualrho' from
DR3. Old requested points retain their bounds under later passes.
Subadditivity and d_hat(v)<=v for0<=v<1 on the grid give parent cost
at most k(alpha_i+e_i)+sum_P z_j/(q+1). The least actual fundamental
price is at most the maximum parent cost divided byk, plus1/(q+1).
This is exactly DR6b. If the request is already held, its current
point cost is no greater than that candidate price. If y_i=0, its
actual cost is0. Both kinds of skip therefore preserve the induction.

Let E=max_cover sum e_i<=Z/q. For each GRID target s, select the old
cover for s-E. The repair residualrho+E-e_U is nonnegative, and its
fractional part lies on the q-grid because s and all y_i do. The
same common-shift proof as DR4, now using DR6b, gives

    sup_grid d_hat <= C+Z/q+Z/(q+1),
    c(S_final)<=q(q+1)C+(2q+1)Z-q+1.                DR6c

This is a direct certificate with NO denominator lcm, NO inverse-price
sum, and NO price regularization. It is valid for the original t-pass
compiler on everyq>=2 and every ordinaryN held-entry input. All
actual move/comparison/scan bounds in DR5 remain unchanged.

When every supplied k-parent subset has at mostk elements, let H_i
be its longest chronological ancestor depth (emptydepth0). Induction
gives z_i<=H_i<=t, hence Z<=t². More generally compute Z by DR6a;
no generic polynomial bound is assumed for arbitrary dense parent DAGs.

Therefore a computable sequence of circular codes with C~2^-k,
t=O(k²/(log(k+2))^delta),0<delta<=2, and Z=O(C^-1/2) suffices for
the SAME all-N total-cost bootstrap: choose dyadicq~C^-3/2 and use
DR6c to obtain conductorO(q^(4/3)). For bounded-cardinality parent
codes the Z condition is AUTOMATIC for polylogarithmic t. The sole
remaining condition in that subclass is constructing the short
chronological cover. No such growing family is proved in this note.

The expanded new verifier (DR1--6) completed30word/modulus cases,
37401metric inequalities,8340retained requested-point DAG bounds,
65zero requests, independent finalDijkstra and160literal full passes
(37552moves,272159comparisons). Every tested modulus fails the old
D|q condition. The40action source has k-parent cardinality at mostk,
C23/3456 and Z2683327/165888. Atq8192 its true compiled conductor
is482707 and DR6 bound116704754111/165888. These are finite instances;
the all-size statement is the chronological proof above.

## A clean sufficient construction target on integer precision levels

For each integer k>=1, suppose a computable rational chronological
code has a certified cover of height at most2^-k and k-parent subsets
of size at mostk_parent (2or3 respectively). Write its length as t_k.
Choose q_k=2^ceil(3k/2) in advance. A smaller actual cover may simply
be advertised at height2^-k; no lower bound on that height is needed.
DR6c gives the explicit paid prefix estimate

    c<=q_k(q_k+1)2^-k+(2q_k+1)t_k²-q_k+1.

If t_k=O(k²), the second term is negligible compared to q_k^(4/3),
and the first term is O(q_k^(4/3)). Consecutive q_k have ratio at
most4, and all requests are fixed independently of ordinary input.
Thus t_k=o(k²) would already imply a complete all-N
o(Nlog²N) TOTAL upper by the existing little-o bootstrap, and
t_k=O(k²/(log(k+2))^delta) gives the stated quantitative bound.

This formulation has no denominator budget, no minimum-price bound,
no inverse-price resource, and no assumed density of attained C values.
It is a SUFFICIENT target in the bounded-parent subclass, not an
equivalence with all possible Shellsort schedules. Constructing that
short code family remains unproved. In particular the40step example
does not prove any bound on t_k as k grows.
