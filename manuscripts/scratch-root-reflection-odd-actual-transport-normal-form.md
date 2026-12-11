# Reflection-odd normal form for actual binary transport potentials

2026-10-16. Root alone. Extends445's certificate obstruction to a
genuine nonlinear transport class. Uses306/434 exact actual endpoint
fees and binary Abel action,393/394 legal FULL-macro witnesses and
445 affine-cube budget argument. Reflection symmetrization and basic
linear algebra are classical; no priority claim. Not Lean-verified.
No new actual asymptotic cost lower or matching Shellsort bound.

## Exact reflection at completed passes, with all backgrounds retained

Fix N, arbitrary positive-gap word Q, any order/repeats/pass count,
even gaps>=N. Let rho(i)=N-1-i, and define LOW-set involution

    tau(B)=V\rho(B), V={0,...,N-1}.

For ordinary input x, mirror it by x*_i=N-1-x_(N-1-i).
Each completed g-sort commutes with this operation: reflection maps
g-chains to reversed g-chains, and value complementation reverses
the key order again. In particular, the ordinary sorted output of
the mapped chain is the mapped sorted output. Each g-chain's initial
inversion pairs correspond bijectively under the two reversals.
Therefore total successful shifts per pass agree, and the larger
endpoint's fee in x becomes the smaller endpoint's fee in x*.

The literal insertion microsteps need NOT occur in mirrored order;
the argument concerns the REAL pass-entry inversions, the real
successful-shift counts and the actual pass-output marker positions.
All completed checkpoint trajectories correspond. No intermediate
source or word is replaced. Exact comparison costs need not agree
under this map; we make no such claim here.

On binary LOW sets, T_g tau=tau T_g and the actual g-pass binary
successful-shift counts also agree. Thus434's ENTIRE actual binary
action satisfies, wordwise,

    A_Q(tau B)=A_Q(B), A_Q(empty)=A_Q(V)=0.          (1)

Let f^+(B,z) and f^-(B,z) be the exact whole-word LARGER/SMALLER
endpoint fees, respectively. The reflected adjacent-threshold edge
is J=tau(B+z), z*=rho(z), with J+z*=tau B. Then

    f^+(J,z*)=f^-(B,z),
    f^-(B,z)-f^+(B,z)=Delta_z A_Q(B).               (2)

The second identity is434; the first is the passwise actual pair
correspondence above. The identities are linear in the word law,
so they also hold for ANY input-independent distribution of finite
words, with expected f and expected A (assuming finite expectations).
Reflection leaves each gap word itself unchanged; there is no need
to reverse the word or change the word law. In the main application
this is the fixed FULL-macro uniform COLOR law, not random INPUT.

## Exact normal form, without a price or endpoint penalty

Suppose ANY initial-mask potential Psi gives a valid constant-price
certificate for all actual rank edges of this fixed word/law:

    f^+(B,z)<=c+Delta_z Psi(B).                     (3)

Its paid endpoint budget is L=Nc+Psi(V)-Psi(empty). Define

    Psi*(B)=-Psi(tau B)-A(B).

Equation(2) shows this has the SAME valid inequality(3) and SAME
endpoint difference. More strongly, its deficit at(B,z) is exactly
the old deficit at the reflected edge(J,z*). Averaging gives

    H(B)=[Psi(B)-Psi(tau B)]/2, H(tau B)=-H(B),
    Psi_can(B)=H(B)-A(B)/2,                          (4)
    r(B,z):=[f^+(B,z)+f^-(B,z)]/2
                 <=c+Delta_z H(B).

The canonical deficit equals the average of the two ORIGINAL actual
edge deficits. No next-color foresight or independent background
resampling is introduced. Endpoint difference and total L stay EXACT.
Conversely ANY reflection-odd H bounding r yields(3) by Psi=H-A/2.
Thus this is a price-preserving normal form, not just a necessary
condition. Both endpoints of A vanish; along ONE rank path,

    sum_a r(B_a,z_a)=sum_a f^+(B_a,z_a)=W_Q(x).       (5)

For random words this identity holds in expectation. The nonnegative
centered fee r is half the marker's total endpoint travel count,
not an independent maximum over ranks or a rank-span-weighted cost.
For macro matchings392 identifies it as half the actual alternating
difference-path length, averaged over the SAME full word law.

For a retained-ideal entrance the involution also preserves the rank
domain: B is an ideal of the held gap poset iff tau B is an ideal,
since each positional relation i<i+h is reversed by rho. We still
need to pay the real prefix that acquired the held orders. The full
mask lower below is asserted on the FULL macro entrance, whose
larger-gap conditions are vacuous at N=2H; it is not transplanted to
arbitrary stronger retained classes.

## A broad EVEN nonlinear transport correction still cannot remove the log

Let Psi(B)=Q_2(B)+E(B), where Q_2 is ANY fixed signed quadratic
INITIAL LOW-mask function and E(tau B)=E(B) is ANY real-valued even
function. E may be highly nonlinear, depend on the ENTIRE actual
binary history, have arbitrary magnitude and signed coefficients,
and vary with N and the fixed word law. It remains ONE fixed
function of B for the per-rank certificate(3).

Symmetrization CANCELS E completely:

    H(B)=[Q_2(B)-Q_2(tau B)]/2.                     (6)

The right side is still quadratic, including all effects of bit
complementation. Endpoint E(V)=E(empty), so total budget is retained.
Thus(3) would give a quadratic affine-drift certificate for the
NONNEGATIVE centered fee r.445's abstract argument applies to r.

393/394's position-k translated active core has f^+=(1+h_m)/2 and
f^-=(h_m-1)/2. Its reflected position has the two exchanged, so
BOTH centered fees are h_m/2. On H-m^2 distinct positions per side,
for every m>=1,H>=m^2+1, the necessary total certificate budget is

    L>=(H-m^2)h_m/2=Omega(HlogH)                    (7)

with m of order sqrtH; choosing floor sqrt(H/lnH) gives the same
stronger( H/4)(lnH-lnlnH)-O(H) lower as445. The lower concerns a
CERTIFICATE CLASS, not an actual one-input cost. EACH witness input
still has whole mean2m-h_m. General actual FULL-macro O(H) mean
remains OPEN. Even nonlinear corrections cannot evade(7) by large
coefficients or negative terms: they are removed exactly, without
an estimate of their magnitude.

In particular E=a*A_Q is covered for EVERY real scalar a, including
a=a_N growing without bound. So simply augmenting a fixed quadratic
mask energy by the EXACT actual Abel action is insufficient. The
best reflected representative always has action coefficient-1/2;
its residual effort must live in the genuinely nonlinear ODD part.

## Explicit actual-transport energy class covered by the theorem

At a real binary checkpoint B_j=T_(g_j)...T_(g_1)B, let
u_j=1_(B_j)-|B|/N be the centered indicator vector. Under tau,

    u_j(tau B)=-R u_j(B),

where R is physical reflection. For ANY fixed matrix K_j with
R^T K_j R=K_j, its quadratic energy u_j^T K_j u_j is EVEN, despite
the generally nonlinear transport B->B_j. Finite signed sums of
these energies and arbitrary functions of their joint scalar values,
the action A_Q, etc. are still even and fall under(7).

A concrete exact example is the squared norm of residue-mean
projection, for ANY modulus d and even unequal finite residue sizes:

    E_(j,d)(B)=sum_(r:C_r nonempty)
                [sum_(i in C_r)u_j(i)]^2/|C_r|,
    C_r={i: i mod d=r}.                              (8)

Reflection permutes the C_r with the same class lengths. Thus these
energies are even. On divisors of N, differences of commuting residue
projections giving orthogonal divisor-atom projectors also commute
with reflection, so their fixed squared norms are covered as well.
This does NOT exclude directional/asymmetric Green kernels, odd
cross terms between differently transforming observables, nonlinear
reflection-odd transport, rank-dependent switching or additional
actual-history states. Those need separate actual budgets.

There is also a quantitative requirement on a proposed odd repair.
Write an otherwise valid centered certificate as H=Q_2+R, and transfer
R's endpoint difference to a linear term of Q_2, so R(V)=R(empty).
Let K_z=max_B Delta_z R(B). Replacing Delta R by K_z gives a valid
fixed-quadratic bound for r with fully paid budget L+sum_z K_z.
Consequently

    sum_z K_z >= (H-m^2)h_m/2-L.                     (8a)

A target L=O(H) therefore requires Omega(HlogH) total directed
coordinate-envelope capacity in the nonlinear remainder. Its actual
sum on EVERY complete rank path is still ZERO. This is a requirement
for a large genuinely coupled cancellation, not a lower on actual
cost, nor a proposal to charge those separate maxima as real work.
The condition is unchanged by calling a nonlinear pullback quadratic
in a different state representation; its INITIAL-mask odd remainder
must be budgeted honestly.

## Exact finite positive calibration, without an all-size extrapolation

For H3, a rational reflection-odd quadratic H with equal empty/full
endpoints satisfies ALL192 actual centered-fee inequalities

    r(B,z)<=2/3+Delta_z H(B).

The certificate JSON records its full rational table and the discovery
coefficients. The independent verifier checks its Boolean Mobius
transform has degree at most2, its odd symmetry, and every edge against
literal ordinary standard-insertion fees under all6 FULL words.
Then Psi=H-A/2 gives the actual larger-endpoint certificate of total
budget6*(2/3)=4. Exhausting all720 ordinary inputs gives true maximum4,
so the certificate is optimal even among unrestricted potentials at
this size. This improves445's best pure-quadratic budget55/12.

Thus the actual nonlinear action correction DOES remove finite slack;
the all-parameter theorem(7) concerns its inability to sustain a
linear growing-H budget in this quadratic-plus-even class. Neither
the small-H success nor the small-H LP objective is extrapolated.
No numerical solver status or synthetic dual ensemble is needed for
this positive bound: literal edge validation plus the actual attaining
input certifies the finite equality. It does not establish a growing
family of cheap schedules.

## Main research consequence and boundary

The exact whole-word Abel action is a gauge, not automatically a
successful-move upper budget. An unrestricted potential can be
searched in the odd normal form(4), which preserves actual endpoints
and retains all shared-background cancellations. But solving for an
arbitrary table H by longest paths is still the original hard oracle;
this normalization does not supply the desired uniform price.

We must now control a genuinely nonlinear directional odd quantity,
or use another global proof route, while paying whole-tail activation,
chord/biclique reuse and the397 batch-rebate/terminal-reserve balance.
The main ALL-schedules matching, initial prefix, all divisor atoms,
deterministic ALL-input word selection, arbitrary N and comparisons
remain unfinished. Secondary uniform ORIGINAL INPUT expected TOTAL
NlogN remains separate OPEN. New results not Lean-verified.

Final independent audit:6104 complete ordinary whole-word reflection
histories/16568 per-pass endpoint checks;1020 complete binary involution
histories/71624 unequal-residue checkpoint energy checks;2176 literal
actual mask-fee word histories,864 exact expected reflection/gauge and
deficit-normal-form edges,328 large signed nonlinear even-correction
cancellations and864 normalized odd-remainder capacity checks;
192 H3 rational primal edges/720 actual whole-input centered telescopes;
1451620 actual translated/reflected both-endpoint active-word histories;
10220 retained-poset ideal involution checks and resource/invalid-action
boundaries. All final checks passed. An initial unregistered invalid
test used N2, where its selected masks were tau-fixed, so its allegedly
non-even action was actually even; the fixture was corrected to a real
N3 non-even action and the complete run passed. No failed run is counted
as passed, no frozen earlier driver/source was modified or rerun, and
the all-size proofs use passwise inversion correspondence,434's gauge,
exact symmetrization and445's analytic obstruction, not finite sampling.
