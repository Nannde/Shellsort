# A constructive alternative: chronological weighted circular codes

Latest update: DR6 removes both the position denominator and reciprocal
price conditions from integer lifting, replacing them by the positive
parent-DAG coefficient Z; bounded k-parent cardinality gives Z<=t².
The short covering family remains unproved. Joint whole-code LP search
is documented in scratch-root-oct26-global-code-topology-optimization.md;
its finite primal improvements do not prove that family.

**2026-10-26 update:** CC5's denominator requirement is no longer needed
as a sufficient route to the all-N bootstrap. The new
[DR1--5 compiler](scratch-root-oct26-denominator-free-chronological-rounding.md)
rounds chronological parent certificates to any integer q at paid error.
The uniform short-code and reciprocal-price bounds remain unproved.

2026-10-26, solo continuation. Unregistered sufficient construction
interface. No new global Shellsort upper bound is claimed.

The real staircase can be eliminated from the specification of a
candidate family. Give a chronological list of rational pairs
(x_i,alpha_i), with 0<x_i<1 and alpha_i>0. Define, for a subset
A of indices,

    x_A=sum_(i in A)x_i mod1,  alpha_A=sum_(i in A)alpha_i,
    d_t(s)=min_(A subset[1,t]) (alpha_A+{s-x_A}).       CC1

Here {u} is the fractional part in [0,1). The empty subset is allowed.
Unrolling min-plus convolution proves CC1 exactly; its recurrence is
d_i(s)=min(d_(i-1)(s),alpha_i+d_(i-1)(s-x_i)).

Require the two CHRONOLOGICAL parent inequalities

    d_(i-1)(2x_i)<=2alpha_i,
    d_(i-1)(3x_i)<=3alpha_i.                         CC2

Each inequality can be certified by ONE explicit subset of earlier
indices in CC1. It is sufficient to check that subset's rational
weight plus fractional residual is within the stated bound. No
signed coefficients or unavailable future generator is allowed.
One may discard an action when alpha_i>=d_(i-1)(x_i), as it is then
already implied by the subadditive old metric. Alternatively retain
it in the formal certificate and allow the integer compiler to skip
it when genuinely held.

Subadditivity is preserved: for the sum of two newly translated
branches, replace2alpha_i+d_old(u-2x_i) by d_old(u), using the first
CC2 inequality and old subadditivity. The mixed branch uses one new
translation, and the old-old branch uses the old inequality. Thus
the skip argument above is valid throughout; it is not an extra
assumption about an arbitrary code.

For 0<C<1, the final condition d_t(s)<=C for all s modulo1 is
EQUIVALENT to the circular-arc covering condition

    union_(A:alpha_A<=C) [x_A, x_A+C-alpha_A] mod1
        covers the whole circle.                    CC3

The arcs are clockwise. A degenerate zero-length arc covers just its
endpoint. Any finite subcollection covering the circle is a sufficient
certificate; it need not list all 2^t subsets. This is an ordinary
finite weighted subset-sum cover, not an input-dependent gap schedule.

## Complete paid compilation

Put D=lcm(denominators of the x_i) and Astar=sum_i1/alpha_i.
For every integer q divisible by D, start from the real held orders
q,q+1 and apply RL4 at each requested residue q*x_i, skipping only
an already held gap. This is at most t ordinary complete passes.
The upper-half RL5 induction still holds for CC2 inequalities:

    d_hat_i(s)<= (1+Astar_i/(q+1))*d_i(s)

on the compatible grid. Indeed the true parent maximum is at most
the displayed alpha_i, and the rounding loss is at most1/(q+1).
When alpha_i is strictly larger than the parent maximum, the integer
process may improve MORE than the supplied real code; a lower bound
d_hat>=d is not claimed in this generalization. The same upper
induction pays skipped requests and arbitrary old histories.

CC3 therefore yields the actual retained conductor

    c<=q(q+1+Astar)C-q+1,                            CC4

with at most mt/2 moves,3mt/2 comparisons and mt scans on every
ordinary length-m input holding the entry orders. All initial order
acquisition must still be paid by the outer construction.

If one constructs these chronological codes with C~2^-k,
D,Astar=O(C^(-3/2)), and

    t=O(k^2/(log(k+2))^delta), 0<delta<=2,             CC5

then RL8 and the existing slowly-varying bootstrap give a complete
all-N total-cost upper O(N log²N/(loglogN)^delta).
This would be a genuine global improvement. CC5 is OPEN.

## Paper-derived direction, with the missing step explicit

Positive double-base representations use few terms of the form2^a3^b;
the O(log n/loglog n) representation phenomenon is documented in
Dimitrov--Imbert--Mishra's work:
https://www.lirmm.fr/~imbert/pdfs/dbns_ecc_mathcomp_2008.pdf
and the original double-base arithmetic paper:
https://www.acsel-lab.com/arithmetic/arith13/papers/ARITH13_Dimitrov_theory.pdf

This suggests building CC3 by sparse positive codes, while sharing
the actual CC2 parent dictionary across many codewords. The known
sparse REPRESENTATION bound alone does not pay that dictionary and
does not certify CC2 chronology. Buying the full double-base grid
reproduces the quadratic logarithm. Signed representations also do
not give CC2 positive retained orders. The concrete new research task
is a shared chronological dictionary with CC5 resource bounds, rather
than another potential function or an unproved generic greedy rate.

An accessible primary treatment is Krenn--Suppakitpaisarn--Wagner,
Theorem1(U), Corollary2 and Section2:
https://arxiv.org/html/1808.06330v2 . Its positive greedy construction
has O(log n/loglog n) terms, with a finite preprocessing cutoff.
This does not resolve the paid shared dictionary in CC2.

The saved 30-action code has60 explicit earlier-parent subsets and
404terminal covering subsets. Independent checker
scratch_root_oct26_circular_code_certificate.py verifies these using
only exact subset weights, fractional parts and circular-interval
union. Certificate: scratch-root-oct26-circular-code-30-certificate.json.
