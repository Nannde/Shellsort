# Shared shortest-representation rounding budget

2026-10-26, unregistered constructive continuation of RL1--8.
Not Lean verified; no asymptotic Shellsort claim.

For a fixed finite rational action word, use the real defect d_i and
action alpha_i from RL1--2. Define a periodic nonnegative error
function E_0(s)=0. At action (x,alpha), let

    e=1+max(E_old(2x)/2,E_old(3x)/3).

Let a=d_old(s), b=alpha+d_old(s-x). Define

    E_new(s)= E_old(s)                    if a<b,
              e+E_old(s-x)               if b<a,
              min(E_old(s),e+E_old(s-x)) if a=b.       TE1

Then the SAME paid integer lift as RL4 satisfies, on every compatible
q-grid, with R=q+1,

    d_i(s)<=d_hat_i(s)<=d_i(s)+E_i(s)/R.              TE2

Proof: the parent calculation gives
alpha_hat<=alpha+e/R. Whichever branch realizes the REAL minimum
can be used as an upper bound for the integer minimum. For a tie
choose the smaller certified error. The lower inequality is the
unchanged monotonicity argument in RL5. This induction does not
require the perturbed and real process to choose the same branch.

All d_i(s) are slope-one pieces with finitely many rational downward
jumps. The two candidate branches have identical slope on each common
piece. Thus their comparison is constant there. Inductively E_i is
a finite rational staircase on the union of the old and translated
breakpoints. TE1 is exactly computable without sampling or q entries.
Its breakpoint set may be larger than that of d_i because equal d
pieces can have different error prices; those boundaries cannot be
discarded during later updates.

Consequently, putting C=sup d_t and Emax=sup E_t,

    c(S_t)<=q(q+1)C+q Emax-q+1.                      TE3

The earlier RL6 remains an independent valid certificate. Use the
minimum of their two right-hand sides. TE3 does not imply a small
Emax for all words. The useful growing-word obligation is now the
explicit condition Emax=O(q*C), together with the denominator and
pass-count conditions. It may be strictly less restrictive than
A=O(q), where A=sum1/alpha, because TE1 follows shortest real
representations rather than charging every action to every residue.

This is standard sensitivity propagation for a min/max circuit,
applied here with literal paid integer parents. No general novelty
claim is made. It is a positive compilation certificate, not a new
potential for the original numeric input orbit.

Fresh verification added TE2 to the existing rational-lift verifier:
all 260376 exact periodic-grid inequalities passed, with the same
independently recovered finite semigroups and literal-pass checks.
For the saved resource-admissible 26-action word, Emax=54305/4608,
whereas the uniform relative RL5 bound contributes A*C about82.2.
The smaller value is a finite improved certificate, not an asymptotic
bound on all future Emax. Its tangent has285pieces versus250real
height pieces, demonstrating why error-only boundaries must be kept.
