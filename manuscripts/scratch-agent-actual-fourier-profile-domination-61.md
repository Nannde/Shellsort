# Actual Fourier-profile domination: cheap reversal versus expensive half-rotation

2026-10-11. Independent analytic reachability result; main manuscript
unchanged. This goes beyond the scalar shared-energy ceiling by retaining
all initial N-th-root mode amplitudes simultaneously. It is an obstruction
to a particular source-profile lower interface, not a universal move
upper or a proof that all dynamic Fourier methods fail.

## 1. One cheap actual trajectory and one expensive actual trajectory

For N=2k, use the same complete descending word (N-1,...,1). Its reverse
input r_i=N-1-i is sorted in exactly k successful swaps. The active gaps
are N-1,N-3,...,1, each swapping the two remaining outer reversed
positions. After each event the exterior is sorted and the interior
still reversed, proving the count by induction.

Its balanced half-rotation c_k(i)=(i+k) mod N is sorted in exactly k^2
moves. This existing actual orbit is manuscript Proposition 114.1:
gap h has min(h,N-h) swaps, each of rank span one. The exact full-word
upper matches it. No new lower family is claimed here; the new fact is
the simultaneous comparison of the entire Fourier source profiles.

## 2. Complete source-profile domination in every N-th-root character

For a permutation x define its displacement Fourier coefficient

    F_x(z)=sum_(i=0)^(N-1)(x_i-i)z^i.

For every nonidentity N-th root z, geometric summation gives

    sum z^i=0,  sum i z^i=-N/(1-z).

Therefore the reverse profile is exactly

    F_r(z)=2N/(1-z).                                  (MP1)

For any cyclic shift c_t(i)=(i+t) mod N, 1<=t<N, displacement is t
for i<N-t and t-N for i>=N-t. Consequently

    F_(c_t)(z)=N(1-z^(N-t))/(1-z),
    |F_(c_t)(z)|<=2N/|1-z|=|F_r(z)|.                  (MP2)

The identity character has zero coefficient for every permutation, so
this domination covers all N characters, including q=0.

For balanced shift t=k at N=2k, write z_q=exp(2pi i q/N):

    q odd:  F_(c_k)(z_q)=F_r(z_q);
    q even: F_(c_k)(z_q)=0.                            (MP3)

Thus all odd characters agree in **complex phase as well as magnitude**.
The reverse's additional even-character energy does not make it more
expensive to sort. In fact it is quadratically cheaper on this word.

In physical coordinates the profile difference is

    (r-c_k)_i=k-1-2i,             0<=i<k;
                k-1-2(i-k),     k<=i<2k.

It is periodic with period k, so it has only even characters. This
identifies exactly the routing information absent from the odd-mode
projection, rather than just comparing total energies.

## 3. Positive source-profile certificates cannot separate this pair

**Theorem MP-C (source-profile monotonicity ceiling).** Fix the full
word above. Let B(P_0,...,P_(N-1)) be any valid per-input successful-move
lower certificate, where P_q=|F_x(z_q)|, and suppose B is coordinatewise
nondecreasing in that vector. Then

    B(profile(c_k))<=B(profile(r))<=k.                 (MP4)

Proof. The first inequality is MP2 and monotonicity. The second is the
validity of the certificate on the actual k-move reversal trajectory.
QED. The same argument applies to arbitrary nonnegative weights and
positive powers of the initial character magnitudes.

This is not a claim that such a certificate never proves a large worst
lower using some different source. It proves that this interface cannot
certify the already-known quadratic half-rotation orbit, despite knowing
all source magnitudes. A dynamic method can escape by retaining actual
intermediate profiles, signed/phase relations, or rank-lineage data.

## 4. All prefix-R Fourier constraints admit the cheap actual cost vector

For a word, the PF4 same-input relaxation retains source magnitudes and
uses chronological prefix R_j, gaps h_j, and uniform completed-output
bounds. For each mode q and every eligible stage j, it imposes

    P_q <=sum_(l<j) R_l delta_(l,q) w_l
              +2sqrt(Nh_jR_j w_j)+4Nh_j/delta_(j,q),
    delta_(j,q)=|1-z_q^h_j|>0.                         (MP5)

Take w_j from the actual reversal trajectory on the full descending
word. Since PF4 is valid, this cost vector satisfies MP5 with P_q from
reverse, simultaneously for every q,j. MP2 implies it therefore
satisfies every one of these constraints with P_q from half-rotation.
It also satisfies nonnegativity, all static pass capacities, and all
prefix rank-span caps, as an actual trajectory does. Its cost is k.

Thus the complete finite all-root/many-stage constraint system has a
feasible k-cost point for the half-rotation source. No optimization of
nonnegative dual weights in PF7, and no use of more stages or root
characters in this system, can certify its k^2 actual cost. The omission
is actual routing compatibility between that source and the proposed
cost vector; reverse is a different actual input.

This is a concrete reachability-based boundary, not a finite numerical
fit. It explains why merely keeping all initial mode magnitudes did not
repair the earlier scalar relaxation. The nonlinear square-root terms
and chronological R values do not change the domination argument.

## 5. What additional state could escape the counterexample

MP3 excludes reconstructing the distinction from odd-character initial
values alone. It does not exclude using the even characters' absence,
negative or signed combinations, or conditions imposed on the actual
intermediate state rather than a uniform output bound. Such a condition
must prevent the cheap reverse cost vector from impersonating the
half-rotation history. For example, token lineages attached to actual
rank pairs are different: the half-rotation swaps have rank span one,
while reverse consumes large rank spans in its k outer swaps.

A successful dynamic Fourier or LCA-reserve theorem would need to link
that initial phase pattern to those later rank spans or actual reserves.
This note supplies neither a universal such link nor a proof that every
full-gap ordering forces the same congestion. It provides a new exact
actual-profile obstruction to the simpler positive source schemes.

## 6. Small audit

Run `python verify_agent_actual_fourier_profile_domination_61.py`.
It verifies the exact character formulas, the odd/even complex agreement,
both actual complete-pass trajectories, rank spans, and simultaneous
satisfaction of every PF4 root/stage constraint by the cheap reverse
cost vector. The formulas and inductions establish the infinite family;
the small audit checks implementation and indexing only.
