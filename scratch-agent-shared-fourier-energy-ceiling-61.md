# Shared positive Fourier energy: exact move ledger and a scalar-information ceiling

2026-10-11. Independent note; shared manuscript unchanged.
This investigates a genuinely common-input positive-power combination
of all Fourier modes. It proves an exact energy ledger, but also proves
that this scalar energy interface cannot provide the desired dense-word
universal lower. No super-N-log-N lower is claimed.

## 1. The shared energy is a monotone square-displacement potential

Use positions i=0,...,N-1, ranks 0,...,N-1, and roots
z_q=exp(2pi i q/N). Define

    P_q(x)=sum_i (x_i-i) z_q^i,
    E(x)=sum_(q=0)^(N-1) |P_q(x)|^2,
    Q(x)=sum_i (x_i-i)^2.

Parseval is exact on every actual input:

    E(x)=N Q(x).                                      (EN1)

For a successful inversion swap at positions i<j=i+h and ranks a>b,
let d=a-b. Direct expansion gives

    Q(before)-Q(after)=2h d,
    E(before)-E(after)=2N h d.                         (EN2)

Thus this positive-power shared energy does not regenerate: every
successful swap decreases it. For stage j put

    D_j=sum_{successful swaps in j}(a-b),
    w_j=#successful swaps in j.

The chronological prefix rank-span cap R_j proved in the PF note gives

    w_j<=D_j<=R_j w_j,
    Q_(j-1)-Q_j=2h_jD_j.                              (EN3)

No comparison overhead or separate mode witness is used.

There is an equivalent inversion identity for every permutation:

    Q(x)/2=sum_{ordinary inversion pairs (i,k)}(k-i)
          =sum_{ordinary inversion rank pairs (a,b)}(a-b). (EN4)

For the first equality, expanding the square gives
Q/2=sum_i i^2-sum_i i x_i. Along adjacent inversion swaps (h=1),
Q/2 drops by d, while the sum of rank differences over inversions drops
by d because only the swapped adjacent pair changes relative order.
Both vanish at id. This proves the rank-pair version; apply it to the
inverse permutation for the physical-span version. The squared
home-displacement sum is invariant under taking the inverse.

Consequently, if a completed prefix has support semigroup S, every
ordinary inversion has lag outside S, giving a uniform image ceiling

    Q(prefix output)<=U_S
       :=2sum_{1<=h<N, h notin S} h(N-h).              (EN5)

Intersect it with the absolute maximum

    Q(x)<=Q_max=N(N^2-1)/3,

which is attained by reversal. Any sharper proved uniform Q image
ceiling can also be used. A source with initial Q_0 therefore imposes
for each actual prefix s the necessary depletion inequality

    sum_(j<=s) h_jR_j w_j >=(Q_0-U_(S_s))_+/2.         (EN6)

This is order-dependent and valid, but need not force a large move sum.

## 2. Even the full chronological scalar relaxation has a linear ceiling

Consider the complete descending word Qword=(N-1,...,1). Let rev be
the reverse permutation x_i=N-1-i. Its actual execution swaps the
outermost remaining reversed endpoints at gaps

    N-1,N-3,...,1 (N even), or ...,2 (N odd),

once each; all other passes are inert. After each event the exterior
positions are correct and the interior is still reversed, so this is
a direct induction. Its total successful moves are floor(N/2), while
its initial square displacement is Q_max.

**Theorem EN-C (scalar-energy indistinguishability).** Fix any source
permutation sigma, and suppose a lower argument for this word retains
only the following information:

* the source's scalar Q_0;
* nonnegative per-stage variables Q_j,D_j,w_j with EN3;
* any uniform upper bound Q_j<=U_j valid for all reachable prefix outputs;
* the proved prefix rank caps R_j, and any nonnegative static per-pass
  upper capacity bounds D_j<=K_j and w_j<=C_j valid for all inputs;
* the terminal Q=0 condition.

Those constraints always admit a feasible real-cost vector with

    sum_j w_j <=floor(N/2).                            (EN7)

Proof. Let theta=Q_0/Q_max in [0,1]. Take the actual reversal trajectory
and multiply every one of its Q_j,D_j,w_j variables by theta. EN3's
equalities and exact dynamics are homogeneous and therefore remain
valid; w<=D is also preserved. The initial scalar becomes Q_0 and the
terminal scalar is still zero. Every upper bound remains valid under
scaling down: the real reverse state satisfies Q_j<=U_j, and its costs
satisfy all valid capacities. Thus the scaled variables satisfy every
listed constraint and have total cost theta floor(N/2). QED.

The theorem concerns this real-valued energy relaxation. It does not
claim the scaled cost vector is an actual Shellsort history for sigma,
or apply to constraints encoding discrete rank identities or whole
Fourier mode profiles. The cheap feasible vector is precisely why
those omitted data matter.

In particular the half-rotation input has true full-descending cost
floor(N^2/4), but its Q_0 scalar lies below Q_max. The energy relaxation
alone cannot distinguish its expensive routing from a scaled cheap
reverse energy trajectory, even after adding all chronological prefix
Q ceilings. This is a quantitative obstruction to the unweighted
shared-positive-power proposal, not just a count of strong modes.

## 3. Unequal frequency weights can regenerate on actual complete passes

One might retain

    E_omega(x)=sum_q omega_q |P_q(x)|^2,

with nonnegative unequal weights, to distinguish source profiles. This
is a legitimate same-input energy, but positivity does not make it a
monotone swap potential.

A complete-pass counterexample already occurs at N=4. In zero-based
ranks take

    x=(2,3,0,1), z=-1.

Its mode displacement is

    P(x)=(2-0)-(3-1)+(0-2)-(1-3)=0.

The full gap-3 pass performs its one successful inversion exchange,
rank 2 with rank 1, yielding y=(1,3,0,2). Now P(y)=-2. Thus the
positive single-mode energy rises from 0 to 4 during an actual complete
insertion pass of cost one. Appending the remaining full descending
passes still produces a valid sorting word. This is not an arbitrary
transposition or intermediate-state artifact.

With a weight concentrated at that mode, the energy increases. A
uniform background weight can make the total monotone again, but then
its bulk coincides with EN1 and the scalar-information ceiling remains
relevant. No assertion is made here characterizing all weight vectors
that yield a universally monotone potential.

The exact change for a mode can be written as follows. If the swap
changes P by eta=d(z^j-z^i), then

    |P+eta|^2-|P|^2=2 Re(conj(P)eta)+|eta|^2.          (EN8)

The term involving the actual current P can be positive or negative.
A valid frequency-reserve or regeneration theorem must track that
cross term on one trajectory. Discarding it or assuming no regeneration
would invalidate the complete-pass example above.

## 4. What this establishes, and what is still needed

EN1--EN6 provide an exact shared-energy ledger and prefix depletion
constraints. EN-C proves that they cannot, without more state data,
resolve even the known full-descending quadratic example. EN8 shows
why unequal frequency energies require a transport/regeneration ledger
rather than a direct monotone depletion sum.

A prospective universal argument must therefore retain information
that is not erased by the cheap reverse scaling: a joint mode profile,
actual rank-lineage restrictions, or regenerative reserves in selected
chronological windows. The moving-LCA ledger can represent such
lineages, but a same-input lower for the required actual entry reserves
is still missing. Nothing in this note proves that every full-gap
ordering forces a PF bad pass or a large regenerated energy budget.

## 5. Verification

Run `python verify_agent_shared_fourier_energy_61.py`.
The small verifier checks Parseval, both EN4 identities, every exact
successful-swap energy drop, prefix semigroup ceilings and rank caps,
scaled reversal feasibility, and the complete-pass energy regeneration
counterexample. It does not use a finite optimization or growth-rate fit
as evidence for a universal lower.
