# An exact single-wave complete sort and its resonant output collapse

2026-10-28. A precise endpoint calculation supporting the ongoing SD
postrow analysis. It uses the ordinary entry-inversion destination
formula, not a substituted comparator network. This treats ONE pure
period-M wave. No superposition or full-row additive invariance is
asserted for the actual multidigit SD source.

## OW1. The complete inversion list in a runner coordinate

Let M>=2, gcd(c,M)=1, g>0 with g=c modulo M, and a>=0. Define

    X(i)=i+a u(i),    u(i)=c^(-1)i mod M.

Use stable original-index tie breaking where raw values coincide.
For physical runner distance ell=qM+r, 0<=r<M,

    X(i+ell*g)-X(i)=ell*g+a[(u+r mod M)-u].       OW1

If r=0 or u+r<M, the pair is ordered. A right inversion occurs exactly
when r>=M-u and

    (qM+r)g<a(M-r),
    q+1<kappa(M-r),    kappa=(a+g)/(Mg).

Put

    F(s)=sum_(t=1)^s [ceil(kappa t)-1].           OW2

The complete numbers of right and left inversion partners of a named
key at original phase u are

    right(u)=F(u),
    left(u)=F(M-1-u).                            OW3

Indeed each t=M-r runs from 1 to u on the right, and from 1 to M-1-u
on the left. The number of positive integers q+1<kappa t is
ceil(kappa t)-1, including the exact strict-inequality convention.
Tied raw keys in physical order remain ordered under original-index
refinement, so no extra inversion partners are introduced.

Thus the ACTUAL complete g-pass sends that key by

    g n(u),   n(u)=F(u)-F(M-1-u),
    u'=(u+n(u)) mod M,
    V_after(u')=a u-g n(u).                     OW4

It performs exactly sum_u F(u) successful shifts per original M-period.
These formulas retain every near and far entry-runner pair.

## OW2. Exact annihilation at an even integer amplitude ratio

Let M be a power of two and let a=K g with even integer K>=0. Then
kappa=(K+1)/M and K+1 is a unit modulo M. Each physical g-runner's
keys form a single full arithmetic progression of step g: its residue
map modulo M multiplies the runner phase by K+1. Its increasing
rearrangement is therefore the original arithmetic progression plus
its preserved mean shift. Consequently

    F(u)-F(M-1-u)=K[u-(M-1)/2],
    V_after(u')=K g(M-1)/2,                      OW5

independent of phase. The complete pass removes the entire wave,
despite an arbitrarily large actual movement fee. K is even, so the
displayed destinations and center are integers even when M is even.

The same identity follows directly from the floor-sum in OW2, since
none of (K+1)t/M, 1<=t<M, is an integer. Its nonzero fractional parts
pair under t -> M-t.

## OW3. A near-resonant physical gap can leave a very small output

Let a=K H with K even, and g=H+r, r>0. Assume gcd(g,M)=1 and

    K r(M-1)<g.                                 OW6

For every 1<=t<M,

    kappa t=(K+1)t/M-K r t/(Mg).

The downward perturbation is less than 1/M, while every unperturbed
fractional part is a nonzero multiple of 1/M. Thus every ceiling in
OW2 is unchanged from the exactly resonant a=K g calculation.
The same named runner displacement is used, but the original amplitude
is K H. Substitution in OW4 gives the exact output height multiset

    V_after = { K g(M-1)/2-K r u : 0<=u<M }.

Its exact output span is therefore

    max V_after-min V_after=K r(M-1).             OW7

For r=1 the initial span K H(M-1) collapses by a factor H. This shows
why a proposed SD multirow regeneration proof cannot assume that the
postpass wave always retains a fixed fraction of gM, or merely assume
an amplitude reduction by R. The actual gap's detuning matters.

## OW4. Scope and real finite boundaries

The pure-wave source has affine period M. Every actual complete pass
preserves this period and its mean height, regardless of whether its
output retains the original wave shape. A sufficiently long finite
restriction, rank-refined once, has the same raw bulk endpoint by the
usual bounded-envelope complete-pass locality argument. Comparisons,
root scans and any following actual sorting suffix remain paid.

The multidigit SD source has additional nonlinear higher-digit fields
at its current entries. OW1 need not describe those entries, and OW7
is not silently exported to them. It supplies an exact single-wave
component calculation and a concrete resonance that any full-history
lower or upper argument must account for.

The independent fresh all-partner audit checks 1,930 periodic parameter
cases with exact rational amplitudes, 23,140 named-key left/right
partner and destination identities, and 219,877 actual successful
shifts. It includes 120 exact annihilations and 100 near-resonant output
multisets. All checks completed with exit code zero. Root independently
derived a more general exact runner-quantile and detuning formulation in
`scratch-root-oct28-exact-periodic-runner-quantile.md`; the pure-wave
scope restrictions here remain explicit.
