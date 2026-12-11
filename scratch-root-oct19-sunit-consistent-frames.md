# A scale-consistent signed kernel on all smooth physical frames

2026-10-19, root ongoing derivation. This extends the additive-length
Lyapunov tool; its cross-frame switching bill is not yet bounded. No
new asymptotic Shellsort upper, registration or Lean verification.

Fix a finite prime set P. Let U_P^+ be the group of positive rational
numbers whose numerator and denominator have prime factors only in P.
For a positive integer h define l_*(h) as the least number of elements
of U_P^+ summing to h. It is finite because 1 is a unit. Positive
summands are required; the integer h itself need not be a P-unit.

For all positive P-units d such that both sides are integer arguments,

    l_*(d h)=l_*(h),
    l_*(h+k)<=l_*(h)+l_*(k).

The first equality follows by multiplying and dividing every rational
summand by d, both of which preserve U_P^+. Hence the signed kernel

    w_*(h)=(1-epsilon)^l_*(h)-eta

is EXACTLY invariant under multiplication by every positive integral
P-smooth d. For every actually executed P-smooth gap g, the local proof
AL2--AL4 in scratch-root-oct19-additive-length-lyapunov.md is unchanged.

The required short-length integer sets have density zero. This is an
external classical theorem, not a new elementary polylog counting bound:
Jarden and Narkiewicz, On Sums of Units, Corollary7, states that positive
integers representable by at most a fixed number of signed rational
P-units have density zero. The positive-only sets above are subsets.
Primary source read directly:
https://www.cs.tau.ac.il/~jarden/Articles/paper86.pdf (Corollary7, p4 of PDF).
Do not transfer the polylog effective cap M from AL5 to these rational
summand sets; arbitrarily small units permit very large denominators.
The cited density conclusion alone is sufficient for the globally fresh
negative summand-pair argument, giving V_*(x)<=C_(P,eps,eta)N uniformly
in the input and N. This constant need not have the earlier effective
exp(O(q log²q)) bound. The new potential is a mathematical object;
an efficient exact algorithm for l_* is not asserted here.

Now let d be any integral P-smooth frame. For each actual residue chain
r modulo d, use its ORIGINAL numerical key comparisons, with physical
coordinates scaled by d, and sum the signed potential across the chains.
Its exact expression is

    V_d(x)=sum_(i<j, d|(j-i), x_i>x_j) w_*((j-i)/d)
          =sum_(i<j, d|(j-i), x_i>x_j) w_*(j-i).

Thus all smooth frames are genuine restrictions of ONE common
coefficient field on physical pairs, without choosing fresh local
numerical ranks or repricing a physical pair because the divisor frame
changes. Each frame also has the common linear upper C_(P,eps,eta)N.

For e|d the exact refinement difference is

    V_e-V_d
      =sum_(e|h,d not|h) w_*(h) D_h(x).

This is a signed atom, NOT known nonnegative or time-monotone. The
nonnegative transport theorem §540 therefore cannot simply be applied.
A frame switch can still expose other physical pairs, and independent
linear caps at each frame reintroduce the unwanted number of stages.
The potentially useful new point is exact scale consistency, not free
switching. Continuing work must control the true signed refinement
occupation, or combine it with an actually paid local-rank excess bank.
No such global control is asserted in this note.
