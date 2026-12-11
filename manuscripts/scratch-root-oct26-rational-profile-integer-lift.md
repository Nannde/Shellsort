# Rational staircase words have a paid integer lift

**2026-10-26 continuation:** the compatible-grid statements below remain
valid. Their denominator-lcm restriction is superseded for construction
purposes by [chronological one-sided rounding](scratch-root-oct26-denominator-free-chronological-rounding.md),
which works for every q and pays a further factor1+A/q in the conductor.
Naive independent point rounding remains unjustified; the new compiler
uses the earlier positive parent certificates to choose correlated
nonnegative horizontal shifts and one common terminal-cover translation.

2026-10-26, solo continuation. New unregistered constructive lemma, not
Lean verified. This is an interface to a possible all-size construction;
no new worst-case asymptotic Shellsort bound is claimed.

Use a nondecreasing right-continuous rational staircase F on the real
line, with F(s+1)=F(s)+1, F(0)=0 and 0<=F(s)<=s on [0,1).
Initially F_0(s)=floor(s). A real action chooses rational 0<x<1 and

    H=min(F(2x)/2,F(3x)/3)>F(x),
    alpha=x-H>0,
    F_new(s)=max(F(s),F(s-x)+H).                       RL1

The actions are an analytical word, not physical Shellsort passes.
Put d(s)=s-F(s), a nonnegative periodic function. Then RL1 is exactly

    d_new(s)=min(d(s), alpha+d(s-x)),
    alpha=max(d(2x)/2,d(3x)/3).                       RL2

Let a finite real word have t actions x_i,H_i,alpha_i. Set

    D=lcm(denominators of x_1,...,x_t),
    A=sum_i 1/alpha_i,
    C=sup_(0<=s<1) d_t(s).                            RL3

All these numbers are finite, positive and exactly computable from the
rational word. For a staircase, C is obtained at the right limits of
the plateaus, so no floating point maximization is necessary.

## Lift with a relative, not exponentially amplified, rounding loss

Take ANY integer q>=2 divisible by D, and R=q+1. Start at the actual
retained S_0=<q,R>. At action i, let r_i=q*x_i, an exact integer.
Compute the current finite integer staircase V via SC1 and set

    h_i=min(floor(V(2r_i)/2),floor(V(3r_i)/3)),
    g_i=r_i+q(r_i-h_i).                               RL4

If g_i is already held, skip it; otherwise execute its complete
insertion pass. Its 2g_i and 3g_i orders are genuinely held by SC2.
This is a fixed, computable, input-independent word of at most t passes.
Every pass has at most m/2 successful shifts and at most 3m/2 key
comparisons on an arbitrary ordinary length-m input holding q and R.
Its scan count is at most mt. These fees include every acquisition.

Define on the rational q-grid the true current defect

    d_hat(s)=s-V(qs)/R.

It is nonnegative and periodic, even at negative arguments. Initially
d_hat=d_0. At each action the exact integer min-plus update gives

    d_hat_new(s)=min(d_hat(s), alpha_hat+d_hat(s-x_i)),
    alpha_hat=x_i-h_i/R,
    max(d_hat(2x_i)/2,d_hat(3x_i)/3)
       <=alpha_hat<max(d_hat(2x_i)/2,d_hat(3x_i)/3)+1/R.

The formula also holds for a skipped action, because adjoining an
already held gap changes neither semigroup nor Apéry vector.

By induction on i, on the WHOLE q-grid,

    d_i(s)<=d_hat_i(s)<=K_i d_i(s),
    K_i=1+(1/R) sum_(j<=i) 1/alpha_j.                 RL5

For the upper induction, alpha_hat<=K_(i-1)*alpha_i+1/R
<=K_i*alpha_i. Both old and translated terms are then bounded by
K_i times their real counterparts; take their minimum. The lower
induction follows from the lower rounding inequality and monotonicity
of min/max. No additive-error recurrence of the form (3/2)^t is needed.
This nonnegative-defect argument is essential at the periodic seam:
a multiplicative bound on F itself would be invalid at negative s.

Since w_r=qR*d_hat(r/q), the true resulting conductor obeys

    c(S_t)<=q(q+1)(1+A/(q+1))*C-q+1.                 RL6

This is a paid all-length order certificate for the lifted word. It
does not assume a uniform random image or reset ordinary key ranks.

## What a useful real-word construction must deliver

To plug into the existing slowly-varying all-N bootstrap, it would
suffice to construct a logarithmically dense computable sequence q_j,
real words with D_j dividing q_j, and fixed 1<a<sqrt(2), 0<delta<=2,
such that

    A_j=O(q_j), C_j=O(q_j^(a-2)),
    t_j=O(log^2(q_j)/(loglog(q_j))^delta).             RL7

RL6 then supplies the required conductor with all prefix passes,
moves, comparisons and scans paid. This would improve the complete
all-N total bound, using the EXISTING bootstrap, not a new unproved
stitching assumption.

The denominator constraint D_j|q_j is substantive. One cannot round
the x_i independently and invoke RL5: staircase arguments can cross
jumps, invalidating the comparison. Nor does fast shrinkage of C_j
alone suffice if D_j or A_j forces q_j too large. The exact rational
profile experiment currently supplies finite words only. Establishing
the simultaneous three resource bounds in RL7 remains open.

## A concrete admissible resource budget

One useful fixed target is a=4/3. At each real prefix let C be its
current defect supremum, D its position denominator lcm, and A its
cumulative reciprocal action cost. Impose, for a fixed constant B,

    D<=B C^(-3/2),  A<=B C^(-3/2).                    RL8

This condition is checked EXACTLY by D^2 C^3<=B^2 and A^2 C^3<=B^2.
Choose q to be the least positive multiple of D which is at least
2B C^(-3/2). Then

    2B C^(-3/2)<=q<=3B C^(-3/2), A/q<=1/2.

RL6 gives conductor O(q^2 C)=O(q^(4/3)), with constants depending
only on B. Thus resource admissibility, unlike unconstrained descent,
already controls the integer lift at the necessary conductor exponent.

If such words can be constructed for every target level C<=2^(-k)
with C also bounded below by a constant times 2^(-k), and with
t=O(k^2/(log(k+2))^delta), they meet RL7 on a bounded-ratio sequence
q=Theta(2^(3k/2)). The all-N bootstrap then applies for 0<delta<=2.
This is a sufficient theorem, not a proof of the required words.

The new search_budgeted routine tests RL8 with B=16 on each actual
rational prefix. In addition to exact event positions it tests their
ceilings on grids D,2D,3D, recomputing both true parents at each point.
Those extra positions can avoid denominator-lcm inflation; they are
exploratory choices, not an exhaustive optimality reduction. Any stall
or step cap is UNKNOWN. No size extrapolation is used as a proof.

Fresh verification completed 260376 exact RL5 grid inequalities,
including both periodic seams, 15 integer lifts, and 30 literal
complete insertion passes (11973 shifts, 54844 comparisons). Dense
Dijkstra checks independently recovered finite Apéry values where
q<=360. A verifier initially treated conductor zero as permitting
self-comparisons; corrected to test positive tail gaps, then passed.
These checks support the formulas; the all-size proof is RL1--6.
