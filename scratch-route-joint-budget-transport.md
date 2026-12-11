# Independent route: a single signed lifetime bank for a complete actual word

2026-10-16. Unregistered scratch. Registered through538 files are untouched.
This is a positive all-history theorem, not an audit or candidate exclusion.
It does not solve the unrestricted optimum. It uses the already proved
497–499 ordinary divisor-tail transport, and adds a time-dependent signed
support theorem and a spatial-gradient purchase theorem. No claim of
literature priority or Lean verification is made.

## 1. The precise actual object

Pad an ordinary N-rank permutation by ordered sentinels to a power of two
M. Put v_i=x_i-i, and for d|M put

    U_d=(d/M) sum_(r<d) (sum_(i=r mod d) v_i)^2,
    A_j=U_(2^(j+1))-U_(2^j),  0<=j<J=log_2 M.

Then A_j>=0 and sum_j A_j=Q=sum_i v_i^2 (global charge is zero).
The finite arrays can have unequal unpadded residue lengths. Sentinels
have displacement zero and preserve every successful shift of every
original legal gap, by499. No sentinel is an actual input or scan.

The precise facts imported from497–499 are:

* every complete actual gap pass has all tails sum_(j>=a) A_j nonincreasing;
* at gap g, if r=min(J,v2(g)), every A_j with j<r is exactly preserved;
* Q_before-Q_after=2g times the actual GLOBAL rank-span bill >=2g W_g.

These are complete-pass facts. No individual key or individual atom is
claimed monotone. In particular this note does NOT revive monotonicity
of the strong coarsening remainder in534, nor of E_e-E_f in mixed passes.
These A_j are projection atoms, not532's local-rank energies E_d.

## 2. A preservation-aware common transport exists

For each actual pass there is a nonnegative mass coupling with these
edges: j<r goes only to the same j; j>=r can go to an i with r<=i<=j,
or to a cemetery. It has the actual before/after atom vectors as source
and target marginals, and cemetery mass exactly Q_before-Q_after.

Proof: first match the unchanged lower atoms to themselves. The residual
high tails still satisfy tail dominance. Fill target levels in descending
order, always from a source no lower than the target. Tail dominance says
the available mass is sufficient at every stage. Unused source mass dies.
This is498's finite transport proof with lower preservation imposed first.
Gluing the couplings through successive actual checkpoints decomposes
the entire history into divisible mass units, each with ONE nonincreasing
level path and ONE possible death. This coupling is analysis, not a
routing of physical keys or an extra sorting operation.

## 3. Exact signed lifetime support for the abstract class

Fix ANY actual word g_0,...,g_(T-1). Give checkpoint t, level j an arbitrary
exact signed coefficient lambda_(t,j), and pass t a nonnegative actual
move coefficient alpha_t. Define

    V_T(j)=lambda_(T,j),

    V_t(j)=lambda_(t,j)+V_(t+1)(j)                     if j<r_t,
    V_t(j)=lambda_(t,j)+max{ alpha_t/(2g_t),
                            max_(r_t<=i<=j) V_(t+1)(i) }   if j>=r_t.

For the SAME ordinary actual history,

    sum_t alpha_t W_t + sum_(t=0..T,j) lambda_(t,j) A_j(x_t)
       <= sum_j A_j(x_0) V_0(j).                         (JB1)

The proof is an all-edge dynamic-programming dual. Charge alpha/(2g)
to each unit dying at pass t. Its total charge is alpha*(Qdrop)/(2g),
which dominates alpha W_t. A survivor chooses one allowed next level;
the recurrence dominates its remaining signed payoff, including every
negative checkpoint. Sum over the ONE glued actual coupling. There is
no independent maximization of checkpoints, frames, or original keys.

For fixed initial atoms, the right side is EXACT for the larger abstract
transport class in section2 with death proxy alpha*Qdrop/(2g). Follow a
maximizing Bellman edge for each initial level and split masses if desired.
The resulting abstract history satisfies all tails and lower-preservation
constraints and attains the right side. This is NOT a claim that this
abstract history is an ordinary Shellsort history, or that global rank
span equals moves. On ordinary inputs JB1 is an upper only.

The finite computation costs O(T J^2) exact operations as implemented
(prefix maxima reduce this to O(TJ)). It uses only T*J values; it does
not enumerate permutations, rank-revelation states, or energy heights.
Fractions may have growing bit length. Arbitrary signed rational prices
are allowed. Actual movement coefficients must be nonnegative.

## 4. The analytic no-repurchase theorem

Give each pass arbitrary NONNEGATIVE level prices p_t(j). Write

    D_t=sum_j p_t(j)[A_j(x_t)-A_j(x_(t+1))].

D_t need not be positive. This exact SIGNED quantity satisfies the usual
Abel identity with all time repricing and both endpoint refunds retained.
Define one spatial-gradient envelope, independent of time count:

    b_0=sup_t p_t(0),
    b_j=sup_t [p_t(j)-p_t(j-1)]_+  (j>=1),
    B_j=sum_(a=0..j) b_a.

Then on every actual word, arbitrary order/repeats/pass count,

    sum_t D_t <= sum_j B_j A_j(x_0).                    (JB2)

Proof on a mass unit: moving from level j to i<=j has signed charge
p_t(j)-p_t(i), at most sum_(a=i+1..j) b_a. Dying at j has charge p_t(j),
at most sum_(a=0..j) b_a. Each boundary a can be crossed at most once
on the unit's entire nonincreasing path, including cemetery boundary0.
Thus its COMPLETE sum of signed charges is <=B_(initial level).
Sum initial masses. A temporal rise and fall is not a fresh purchase.

Equivalently, JB2 proves directly

    P_0(x_0)-P_(T-1)(x_T)
      +sum_(t=1..T-1) [P_t-P_(t-1)](x_t)
        <=sum_j B_j A_j(x_0),  P_t=sum_j p_t(j)A_j.

All negative switch refunds remain in the left side. There is no
sum_t ||noise_t||^2 and no factor equal to the number of switches.
An arbitrary number of temporal oscillations is paid by one initial
gradient bank. This is the substantive cumulative result, beyond a
single-switch completion of a square.

The coefficient is sharp for the unrestricted abstract transport class
if time order permits each boundary's maximizing price to be collected
in decreasing boundary order. For a specified word/time order, JB1's
Bellman support is the tighter exact abstract value; JB2 is its analytic
time-uniform relaxation. Ordinary sharpness is NOT asserted.

For example, p_t(j)=1_(j>=a_t) with arbitrary cut sequence a_t has
b_j=1 exactly at the cuts ever used. Hence the bill is paid by
sum_j #{used cuts <=j} A_j(x_0), independent of T. A unit cannot be
rebought when the selected cut oscillates: it crosses each used cut once.

More generally if p_t(j)<=C*2^(alpha*j), alpha>0, then b_j<=C*2^(alpha*j),
so

    sum_t D_t <= C/(1-2^(-alpha)) * sum_j 2^(alpha*j) A_j(x_0). (JB3)

No time regularity or bound on the number of switches is required.
This extends498's static weighted transport to arbitrary time prices
inside a spatial envelope, while keeping the genuine signed bill.

## 5. How actual shifts, comparisons, and paid entry attach

At pass t require p_t to be nondecreasing on active levels r_t,...,J-1
and p_t(r_t)>=1/(2g_t). Below r_t prices are immaterial because those
atoms are exactly preserved. Every surviving high-mass transition has
nonnegative charge, and every death has price at least 1/(2g_t).
Consequently D_t>=W_t. JB2 gives a complete same-input moves upper

    W_word <= sum_j B_j A_j(x_0).                       (JB4)

Actual scans Bscan=sum_t(N-g_t) are computed on the ORIGINAL legal
word. C<=W+Bscan, W+C<=2W+2Bscan. Do not use M for these scan costs.
The word can start on the original arbitrary input, with its actual
initial atoms; there is no unpaid held-order acquisition premise. If
the theorem is invoked only after a prefix, the prefix's shifts,
comparisons and scans must be added, and its ACTUAL output supplies A.

This is not automatically a small all-input bound: one still must bound
the initial spatially weighted atom fund for all ordinary original inputs,
and construct fixed schedules/prices whose fund and scans have the desired
order. A complete word containing gap1 has no new asymptotic bound here.
The theorem does not identify E_e/g with a projection-atom price without
an additional proved representation. In particular applying JB2 directly
to the local-rank E_e of532/537 would exceed the proof boundary.

## 6. Why this is useful and what remains

The positive gain is a rigorous analytic way to retain signed refunds
across arbitrarily many actual passes: a spatial boundary is purchased
once, and the Bellman version respects the true order of its uses. It is
not necessary to buy ND^2 independently at every frame switch. The route
is fully compatible with arbitrary N and all fixed word orders, not only
binary entry classes or a reset at each phase.

The final ALL-word optimum remains open. The missing bridge to the
537 local-frame route is an explicit representation or domination of its
signed switches by these projection-atom charges with a SMALL spatial
gradient envelope. A growing schedule and all-input small initial fund
are also missing. This note makes those two analytic obligations precise;
it does not replace them by a graph oracle or by finite tests.

Implementation: scratch-route-joint-budget-transport.py, independent,
read-only on frozen data. Verification and audit use the same prefix.

## 7. Ordinary calibration and verification

On the ONE ordinary input (7,6,5,4,3,2,1,0), run the actual complete
word (7,3,6,2,5,1). Its successive atom vectors are

    (8,32,128), (9/2,1/2,65), (0,8,8), (0,8,8), (0,0,0),
    (0,0,0), (0,0,0).

The actual shifts are (1,3,0,2,0,0); C=26 and original scans=24.
Use p_t(j)=1_(j>=t mod3), retaining its complete signed Abel bill.
The actual signed bill is327/2. The preservation-aware Bellman upper
is296, the time-uniform gradient bank456, and replacing each positive
checkpoint coefficient by its initial tail cap gives784. These are
different upper certificates on one common history;296 is NOT asserted
to be the ordinary maximum. The fact that A_1 grows from1/2 to8 at
the second actual pass explicitly checks that atom monotonicity was
not silently assumed.

The new verifier terminalexit0 checks7948 ordinary histories and26872
actual passes, including unequal original lengths;7848 signed-drop
histories;140 independently brute-forced abstract supports and140
maximizing abstract paths;100 actual movement-paying price histories;
and the calibration above. At T=2/20/200/2000 alternating cuts2/1,
exact abstract support and the initial gradient bank stay2, while the
sum of independently positive checkpoint coefficients is2/11/101/1001.
This last sharpness example is explicitly abstract, not ordinary.
All-size proofs are the mass coupling and boundary-crossing arguments,
not extrapolation from those finite counts.
