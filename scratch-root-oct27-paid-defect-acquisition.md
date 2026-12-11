# Buy a retained gap with its actual defect, including the arbitrary suffix

2026-10-27, solo continuation of IC5's regeneration debt. Unregistered,
not Lean verified. This is a legal complete-word modification with an
explicit SAME-input price, not an optimal asymptotic construction yet.

## DA1. Exact full-insertion price from a genuinely 2q-sorted entry

Let 1<=q<N and let the actual ordinary entry x hold 2q. Define:

* M=sum_(i+q<N)(x_i-x_(i+q))_+, using GLOBAL numeric ranks;
* J=the analogous sum of positive adjacent differences using each
  q-chain's INTRINSIC ranks within its own fixed multiset;
* D=the number of initially inverted adjacent q-edges;
* R=the number of q-chains whose first two keys are inverted.

Set y=F_q(x) and s=N-q. Then the ACTUAL complete-insertion fees are

    2 W_q=J+D,   C_q=W_q+s-R,   scans_q=s.        DA1

In particular D<=J<=M and W_q<=M. Long insertion chains are allowed.

For the first identity, inspect one chain's two increasing parity lists.
Each adjacent inversion A>b contributes intrinsic span 1 plus the number
of intermediate ranks. An intermediate rank in A's parity must occur
earlier than A, and yields a nonadjacent inversion ending at b. An
intermediate rank in b's parity occurs later than b, and yields a
nonadjacent inversion starting at A. Conversely every nonadjacent chain
inversion is counted exactly twice, once at its first adjacent edge and
once at its last. Adjacent inversions are counted once. Hence J=2W-D.
Only a chain's second key can be a nonroot minimum record: every later
key has an earlier smaller key in its own parity. This proves the exact
comparison formula, including the finite chain roots.

## DA2. Global distance; different parent chains may mix later

Let K(x,y) be the minimum number of swaps of ADJACENT NUMERIC LABELS
needed to change x to y (the global Kendall metric used by section307).
Then

    K(x,y) <= W_q+2(M-J).                         DA2a

To prove this, analytically sort the q-chains one at a time. This is
only a path for applying the metric's triangle inequality, NOT a new
algorithm that can execute one chain at a time for free. Its within-chain
changed comparisons are exactly that chain's W_q contribution.

Fix an outside key c. Threshold the current chain at c. Its two parity
subsequences are sorted binary lists. Removing the initial all-LOW prefix
and terminal all-HIGH suffix leaves exactly (HIGH,LOW)^d, where d is
the number of initial adjacent descents that straddle c. Fully sorting
that chain changes exactly 2 ceil(d/2)<=2d of its threshold bits.
These are precisely the changed comparisons between c and the chain.

Summing d over outside keys gives M-J: an adjacent descent's global span
minus its intrinsic span counts exactly the outside keys strictly between
its endpoints. Earlier analytic repairs do not change either the current
chain or the multiset of all its outside keys. Thus every path step has
this same justified bound, and the triangle inequality proves DA2a.

Combining DA1 and DA2a gives the constructive acquisition price

    A_q(x):=2M-J+D,
    W_q(x)+K(x,F_qx) <= A_q(x) <= 2M.            DA2b

The nonadjacent-chain-inversion rebate J-D is retained. No independently
chosen chain inputs occur in this bound. For reference, the same binary
argument also gives the exact raw-key displacement identity

    sum_i |x_i-y_i| = M + sum_(chains,thresholds)(d mod 2) <= 2M.

DA2a is sharper than using that displacement and the classical
Kendall/footrule bound alone; it retains the internal W cancellation.

## DA3. Complete-word insertion, arbitrary common continuation

Let Q be ANY fixed common suffix, allowing arbitrary gaps, repetitions,
long insertion chains and mixing of all former q-parents. Section307's
adjacent-numeric-label first-collision theorem makes both W_Q and C_Q
1-Lipschitz in this GLOBAL metric. Therefore, comparing q,Q with Q
from the same actual 2q-sorted x,

    Delta W <= A_q(x),
    Delta C <= A_q(x)+(N-q)-R,
    Delta scans = N-q,
    Delta TOTAL <= 2 A_q(x)+2(N-q)-R.             DA3

The coarse bounds are 2M, 2M+N-q and 4M+2(N-q), respectively.
This pays the inserted pass AND its possible disturbance of the entire
suffix. It is not merely a bound on the new pass in isolation.
When Q ends in1, both are genuine complete sorting words with the same
final endpoint. No suffix costs, scans or records have been waived.

These are upper prices, not claims of pointwise improvement. The inserted
pass can increase actual moves. The useful property is that it really
acquires q-order, permanently removes M_q and all multiple-q defects,
and has a proved complete-word price.

## DA4. Many fixed repair slots, priced on ONE unchanged baseline history

Choose a baseline fixed word G ending in1. Choose repair slots (t_j,q_j)
from N and G alone, before seeing the input. Require that G's prefix at
each chosen slot universally holds 2q_j; an explicitly executed 2q_j
or a vacuous 2q_j>=N is sufficient, and valid retained positive sums
can also supply the certificate.

For ONE original input x let x_t be its actual UNMODIFIED G-prefix state.
Evaluate M_j,J_j,D_j,R_j and A_j at x_(t_j). Insert the requested complete
q_j-passes in the specified fixed order. Then

    Delta W <= sum_j A_j <= 2 sum_j M_j,
    Delta C <= sum_j A_j + sum_j(N-q_j)-sum_j R_j,
    Delta scans = sum_j(N-q_j),
    Delta TOTAL <= 2 sum_j A_j+2 sum_j(N-q_j)-sum_j R_j.  DA4

Proof: insert slots from right to left (and reverse their specified order
at the same boundary). At each comparison the prefix is still exactly
the baseline prefix. Later inserted repairs are simply part of the
arbitrary common Q in DA3. Sum the resulting actual word differences.
The construction's execution order is the prescribed fixed one; reverse
insertion is an analysis, not an input-dependent execution strategy.

Thus repairs are not priced on mutually incompatible later inputs.
This still leaves the serious requirement of a small joint sum_j M_j
on the one baseline history. Neither individual maxima nor favorable
samples supply that uniform bound. A repair chosen after observing M_j
would also be outside the fixed-schedule goal and is not authorized here.

## DA5. How this attaches to IC5 without free acquisition

In IC5's actual valuation-v block the missing order is q=g-r, with
v2(q)>v. If H/2<=q<H then 2q>=H has already genuinely been acquired
in a higher-valuation block or the old tail. DA1--3 can therefore buy
this q-order directly at its actual entry price, retaining every earlier
prefix fee and every later cost. This includes all bottom-window debts
with r<=H/2. It does not assume that inserting the repair improves the
original suffix pointwise; DA3 prices its possible disturbance.

If q<H/2, the direct 2q premise is not automatically available. One legal
fixed acquisition module is the descending doubling ladder

    2^k q, 2^(k-1) q, ..., q,
    where k is least with 2^(k+1)q>=H.

Its first doubled order is already held, and each later doubled order
was obtained by the previous actual pass. DA1--3 apply stage by stage,
but their M,J,D must be evaluated on that module's REAL evolving state.
One may not charge every rung at the baseline's original M_q, nor use
DA4's unchanged-prefix price for rungs whose prerequisites were absent
from that baseline. All ladder scans are paid. This separates an actual
multi-step acquisition from an abstract closure that adds gaps for free.

## Reproducibility and final boundary

New scratch_root_oct27_paid_defect_acquisition.py checks 21,040 exact
all-small prices through N7, including independent threshold coarea;
176 arbitrary-suffix comparisons through N96, with 67 long cleanup cases;
and 48 fixed baseline/repair words on 144 complete ordinary histories
through N128. Each word's prerequisites are certified independently of
its input. The observed total move changes range from -70 to +90, as
consistent with DA3 being a paid acquisition, not a dominance theorem.

All-size statements follow from the counting, threshold and first-collision
proofs above. Finite checks are separate. No frozen registered artifact
was changed; no Lean claim is made. The final optimal asymptotic goal is
still ACTIVE: constructing a fixed timetable with small joint defect
stock, useful acquired orders and all costs controlled remains open.
