# Forced-odd square-root descent: a precise component-inverse boundary

2026-10-10. Independent scratch; shared manuscript unchanged.

## The repair rule being tested

To remove the all-even tail of the previous candidate, consider an odd
current gap q and a predetermined sign epsilon. Define

\[
 F_\epsilon(q)=\operatorname{oddceil}
 \left(\lfloor q/2\rfloor+
       \epsilon\lfloor\sqrt q\rfloor\right),
 \qquad q\text{ odd},                                \tag{1}
\]

where oddceil is the least odd integer at least its argument. This note
analyzes exactly that rounding convention. A different forcing convention
needs its own inverse analysis.

Every generated gap is odd, so the earlier all-even parity trap cannot
be reused unchanged. One possible replacement would keep all small gaps
in one proper odd modulus component, such as multiples of 3. The inverse
lemma needed for that replacement is false.

## Exact inverse condition

Write `q=2n+1` and `t=floor(sqrt q)`. For an odd target m, (1) equals m
if and only if

\[
 n+\epsilon t\in\{m-1,m\},\qquad
 q\in\{2m-1-2\epsilon t,\ 2m+1-2\epsilon t\},
 \quad t^2\le q<(t+1)^2.                             \tag{2}
\]

These are a finite exact characterization of all odd parents, with no
asymptotic approximation to the square root. If m and q are both
divisible by an odd modulus p, they necessarily satisfy

\[
 2\epsilon t\equiv+1\text{ or }-1\pmod p.            \tag{3}
\]

Thus the floor-root phase must occupy one of at most two residue classes.
Early gcd one does not by itself settle this local component question.

For comparison, without the proper-modulus restriction every sufficiently
large odd m does have an odd parent q>m for either sign. As n increases,
`floor(sqrt(2n+1))` increases by at most one; hence
`n+epsilon floor(sqrt(2n+1))` has steps in `{1,2}` for epsilon plus and
in `{0,1}` for epsilon minus. After oddceil, the steps are only 0 or 2.
The output starts no higher than 1 and tends to infinity, so it visits
every positive odd integer. For m>=17, every q<=m gives
`floor(q/2)+floor(sqrt q)<m-1`, so its oddceil is below m. Every inverse
parent is therefore larger than m. This lemma keeps the odd domain but
does not preserve a smaller residue component.

## Infinitely many multiples of 3 have no multiple-of-3 parent

**Proposition.** Fix either sign epsilon. For each even root `t=6a`,
`a>=1`, put

\[
 m=t^2/2+\epsilon t+3.                               \tag{4}
\]

Then m is an odd multiple of 3, but its only odd inverse parents under
(1) are

\[
 \boxed{q=t^2+5\quad\text{and}\quad q=t^2+7.}         \tag{5}
\]

Neither is divisible by 3. Hence for either fixed sign there are infinitely
many odd multiples of 3 that cannot be extended backward within the
multiple-of-3 component.

To prove completeness, put `n0=t squared/2`. Since t>=6, all
`n=n0+1,...,n0+4` have root floor t. The two central values
`n0+2,n0+3` give unrounded targets `m-1,m`, and thus parents (5).
At `n0+1` the unrounded value is m-2 and its oddceil is m-2. At
`n0+4` it is m+1 and its oddceil is m+2. The function of n is globally
nondecreasing for both signs, by the step bounds above. No earlier or
later n can therefore give m. Finally `t squared+5` and `t squared+7`
are congruent to 2 and 1 modulo 3 respectively, while (4) is divisible
by 3. This proves the proposition.

## What is proved and what remains open

The earlier even inverse lemma works for every even target and every
fixed sign. Proposition (4)--(5) shows that an analogous universal
component-preserving lemma for forced-odd gaps and modulus 3 is false.
Thus the existing infinite backward no-op witness proof cannot simply
be relabeled from parity to modulus 3.

This does not prove the forced-odd schedule is cheap, nor does it exclude
an infinite specially chosen inverse chain whose root phases always
satisfy (3). It also does not exclude other moduli, a local gcd window
that changes across scales, or a state-dependent sign chosen to maintain
some component. A no-go would need a separate exact infinite chain or
an actual Green/history witness; a positive result would need an actual
entry and transition budget. No finite cost benchmark is promoted here.

## Verification

`verify_agent_forced_odd_sqrt_inverse_boundary_61.py` checks the exact
inverse characterization and completeness of (5) over bounded ranges,
including both signs. It also checks image coverage of odd targets and
the necessary modulus congruence on all actual inverse pairs. The
proposition is proved above and does not depend on those finite checks.

The run passed 20,000 exact odd inverse pairs, odd image coverage through
target 5000, and 200 instances of the explicit no-multiple-of-3-parent
family for both signs. It checked the necessary congruence for moduli
3,5,7,9,11 and literal complete inverse preimages for the first twelve
roots of each sign. No sorting-cost sample or benchmark was run.
