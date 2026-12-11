# Deterministic offline generation of the strict-average family

2026-10-28. Strengthening of SN15 in
`scratch-root-oct28-strict-narrow-average-theorem.md`. A whole-word support
search is unnecessary: exact one-step mean-energy minimization supplies a
deterministic construction with the same average-execution guarantee.
The active worst-case objective is not completed by this result.

## ES1. A sequential deterministic rule using the original input law

Use EXACTLY the SN production constants, temperature recurrence, stopping
threshold and disjoint narrow intervals. Let P be the already fixed prefix.
At each high temperature h choose the smallest odd g in J(h) minimizing

    V(Pg)=E_(X uniform S_N) Q(F_g F_P X).                 (ES1)

The expectation averages the ORIGINAL uniform law pushed through P.
The minimizer is computed offline, before any realized sorting input.
Then append g to P, update the deterministic temperature, and finally
append1. No input-dependent branching occurs during execution of the
completed fixed word. SN2 ensures strict decrease for every possible
sequence of these choices.

The exact finite minimum is no larger than the band average. Apply SN11
to each original input AFTER its actual prefix, then average:

    V(Pg)<= (1-delta0)V(P)+B0 N h².                      (ES2)

The same cooling invariant therefore holds deterministically in the
prefix and in ORIGINAL-input expectation:

    V(P_j)<=A N h_j², A=2^100.                         (ES3)

Each chosen gap>=h_j, so E_INPUT W_g<=2sqrt(N V(P_j))/h_j<=2sqrt A N.
All comparisons and scans, and the final gap1, have exactly the SN6
payments. The resulting deterministic strictly descending word has
mean TOTAL Theta(N log N). Unlike SN15, ES1 never enumerates the Cartesian
product of all future gap choices. It remains an exponential offline
algorithm, not an efficient or practical synthesis theorem.

## ES2. Exact integer scoring using2^N original binary masks

For each original low mask A subset[0,N), let t=|A| and execute the ACTUAL
fixed prefix P on that mask. Denote the resulting low set by A_P. For a
candidate g let a_r=|A_P intersect(r+gZ)|. Its next binary moment is

    M_g(A_P)=sum_r[r a_r+g a_r(a_r-1)/2]-t(t-1)/2.       (ES4)

Under uniform original ranks, the low set of size t is uniform among the
binom(N,t) original subsets. Numeric coarea Q=2sum_(t=1)^(N-1)M_t gives

    N! V(Pg)
      =2 sum_(A subset[N]) |A|!(N-|A|)! M_g(A_P).        (ES5)

The t=0,N terms vanish. Every weight is an integer tied to the ORIGINAL
mask. After a selected pass the masks can be updated by exact runner
packing and their weights retained. Distinct originals may merge; merging
is permitted only by SUMMING their weights. Assigning uniform mass to the
distinct images would change ES5 and invalidate the proof.

This supplies exact scoring with2^N weighted originals rather than N!
numeric originals, and no enumeration of future words. If L passes are
selected and G candidate gaps evaluated in total, direct implementation
requires O(N 2^N(G+L)) elementary counting operations and O(N 2^N) bits
for the masks, in addition to integer-weight bit complexity. This coarse
bound is finite and exponential. More efficient synthesis is unproved.

## ES3. Input risk can also be fixed, with a distinct selection rule

The preceding ES1 minimizes the FIRST energy moment only. Do not infer
high moments for its word. Instead fix an integer s with1<=s<=7 and
choose the gap minimizing E_INPUT Q(F_g F_P X)^s at every stage.
This defines another input-independent strictly decreasing word.

For every current x, Q_next<=Q pointwise. Therefore SN11 gives

    E_gap Q_next^s <=(1-delta0)Q^s+B0 N h² Q^(s-1).

Average over original inputs, apply Holder, and take the minimizing gap.
For M_s=E_INPUT Q^s,

    M_s,next <=(1-delta0)M_s+B0 N h² M_s^((s-1)/s).      (ES6)

At s=1 interpret the last factor as1, including at M_s=0; if s>1 and
M_s=0 both sides are0. Since B0/A=2^-14,

    1-delta0+B0/A=1-7/16384
       <=(1-2/K)^(2s), s<=7.                           (ES7)

Indeed Bernoulli gives the right side>=1-4s/K>=1-28/65536.
The initial bound and induction prove M_s,j<=(A N h_j²)^s.
The pass inequality W<=2sqrt(NQ)/g and Minkowski over actual passes give

    ||TOTAL(w_(N,s),X)||_(L^(2s)(uniform INPUT))
         <=2^328 N bitlength(N), 1<=s<=7.               (ES8)

The final1 norm is paid from the actual exit moment; the finite base uses
plain insertion exactly as in SN6. In particular a DIFFERENT fixed
descending word selected with s=7 has an INPUT14th-moment bound and

    Pr_INPUT{TOTAL>a*2^328 N bitlength(N)}<=a^-14.

Exact scoring of Q^s cannot use only the separate binary first moments
ES5: powers have cross-threshold terms. Finite N! numeric enumeration
is a valid exact implementation, or a future jointly weighted method.
The supplied efficient-relative-to-factorial binary scorer implements
s=1 ONLY. No unimplemented s=7 scoring is passed off as executed code.

This is a genuine fixed-word INPUT risk guarantee, but not a worst-case
bound at the desired scale: exceptional original inputs remain possible.
A14th moment cannot simply be maximized over N! inputs without a large
loss. No improvement of the unrestricted main worst-case bound is claimed.

## ES4. Implementation, resource semantics and verification

`scratch_root_oct28_strict_energy_selector.py` implements exact ES5,
actual low-mask pushforward, smallest-gap tie breaking, production
intervals, and the true production base branch. Resource exhaustion
returns UNKNOWN without a partially certified output word. The large
threshold means the production high branch is beyond feasible exact
state enumeration; this limitation is reported rather than concealed.

`verify_root_oct28_strict_energy_selector.py` independently executes
ordinary numeric insertion for86544 original permutations across six
calibration interval families, checking253584 numeric candidate
transitions against the exact integer scores. It verifies chosen minima,
strictly decreasing final words, actual mean TOTAL, and honest resource
failures. Toy intervals calibrate ES1/5's exact identities only, not the
production drift constants or a new small-N optimality assertion.

SN's narrowing/cooling proof supplies the all-size contraction and
execution bound. This audit checks the new deterministic selector, not
an exhaustive verification of the large analytic theorem. The classical
average existence result is strengthened to a sequential offline
algorithm; efficient synthesis and the long-term worst-case optimum
remain unfinished.
