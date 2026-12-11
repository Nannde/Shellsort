# A complete sparse-anchor history with digit-specific activation clocks

2026-10-27. Positive extension of the global lane's DR6--7, credited to
`scratch-agent-oct27b-global-r2-digit-reflection.md`. The active-digit
reflection and the reverse-block anchor calculation there are reused.
The increment is one exact history in which different digits become
active at different future scales. This is a restricted ordinary input
family, not an arbitrary-input stock theorem or a main complexity bound.

## MC1. Input family and one fixed complete word

Let B>=2, m>=1, P=B^m and d_j=B^j for 0<=j<m. Choose integer clocks

    j+1<=kappa_j<=m,
    kappa_j<=kappa_(j+1)<=kappa_j+1.                (MC1)

There are exactly 2^(m-1) choices: kappa_(m-1)=m, and on reading
backward each preceding clock either stays equal or decreases by one.
Put gamma_j=2B^kappa_j and

    C=(B-1)/2 sum_j gamma_j,
    V(r)=C-sum_j gamma_j u_j,
    X(qP+r)=qP+r+V(r),  r=sum_j d_j u_j.           (MC2)

This is an integer bijection of the whole line, of mean displacement
zero. In fact d_j-gamma_j=d_j(1-2B^(kappa_j-j)), whose unit factor is
1 modulo B. The low-to-high mixed-radix map is therefore triangular
with a unit at every digit. No independent numeric rank distributions
are selected for the separate digits.

Execute one FIXED word, independent of the clock choice: for s=m down
to1, execute anchor H=B^s, then H+B^j for j=s-1 down to0; finally
execute anchor1. All are ordinary complete insertion passes. This word
sorts every input because it ends in gap1. Its number of requests is

    L=m(m+1)/2+m+1.                               (MC3)

The word need not be numerically decreasing. Every request and scan is
paid. The input family also genuinely holds P and all 2P+d_j, and any
older aligned K P+d_j for K>=2. Those initial orders are consequences
of MC2's integer field, not an unpaid acquisition for arbitrary inputs.
An actual prefix containing such gaps is inert on this same family and
still has its real comparison/scan price.

## MC2. The carry cone makes future-clock passes genuinely inert

At a stage of period H=B^s, write the actual field as

    V(r)=C-sum_(j<s) gamma_j u_j,
    gamma_j in {2d_j, 2B^kappa_j},

with already activated digits at 2d_j. Unactivated clocks are at most s.
The retained chronological coefficient list obeys

    B gamma_j>=gamma_(j+1).                        (MC4)

Initially this follows from MC1. Lowering an active coefficient to 2d_j
preserves it: all higher digits have already reached 2d, and its lower
neighbor only gains slack.

For a runner gap g=H+d_j and a positive runner distance a, let z_l be
the ordinary carries after adding a to digit j. Direct substitution gives

    X(i+a g)-X(i)
      =a(H+d_j-gamma_j)
       +sum_(l=j..s-2)(B gamma_l-gamma_(l+1))z_l
       +B gamma_(s-1)z_(s-1).                    (MC5)

All z_l are nonnegative. If the digit is waiting for a future clock,
kappa_j<s, then gamma_j<=2H/B<=H. The first term in MC5 is strictly
positive and all other terms are nonnegative by MC4. Thus the WHOLE
complete g-pass is inert, not merely its adjacent runner edges. The
same conclusion holds for a previously retired digit gamma_j=2d_j,
since d_j<=H/B.

This is the source of the actual residual stock: waiting low digits
retain their old coefficients without charging a fresh active tensor
at each earlier stage.

## MC3. A digit activates exactly once

At H=B^s, every unretired digit of clock s is encountered before any
waiting digit, by MC1. All higher digits have already become 2d. For
such a current digit gamma_j=2H, MC5 specializes to the global DR3--6
calculation. Its entire inversion list is

    a=1,...,B-1-u_j.

Its exact move count is H(B-1)/2 per current H-period. Its named-key
destination reflects u_j to B-1-u_j and changes gamma_j from 2H to
2d_j, leaving all lower coefficients unchanged. The carry cone remains
valid. Every digit j has one clock kappa_j>=j+1, so it is still present
as an offset when its clock is reached, and activates once and only once.

After stage s, the highest remaining digit j=s-1 has gamma_j=2d_j:
its clock had to equal s or to have been processed earlier. Set h=H/B.
For each residue modulo h, its B keys within an H-period now occur in
reverse numeric order, with consecutive numeric spacing h. The complete
h-pass sorts those keys, costs H(B-1)/2 per old H-period, and removes
that highest digit from the displacement field. Its actual new period
is h and the remaining field is exactly the centered sum of the lower
coefficients. This is DR7's anchor payment with lower-clock fields
carried unchanged, rather than assumed absent.

Induction therefore follows the SAME original input through all stages.
There are m digit activations and m period reductions, each costing
(B-1)/2 per original key. The exact complete periodic move price is

    W_per_P=P*m*(B-1).                             (MC6)

The final period is1 and its mean displacement is zero, so its actual
output is the identity. No stage input has been replaced or restarted.

## MC4. Transfer to a finite ordinary original input, with boundary fee

Restrict the ORIGINAL X to N consecutive sites, P dividing N, and rank
standardize once. Put D=C=max_r|V(r)|. The finite original raw values
and every full-pass endpoint stay between i-D and i+D, by coordinatewise
monotonicity of runner sorting. All runner inversions have distance at
most2D and each key's destination is within2D of its entry site.

The existing FD locality proof gives dependency radius at most4D per
complete pass. At the kth entry the finite and periodic fields agree
on [4D(k-1),N-4D(k-1)). Away from an additional2D boundary margin,
all same-runner inversion partners therefore agree. This compares the
actual complete-insertion inversion counts, not just endpoint labels.

For each pass g<=2P, each boundary left site has at most2D/g inverted
right partners. Since D>=P, a conservative count gives an extra fee
at most48D^2 L/g per pass over the periodic N-site count. Also

    sum_(g in word)1/g
      <=1+sum_(s>=1)(s+1)/B^s<=4.

Consequently the FINITE actual moves satisfy the explicit safe bound

    W_finite<=N*m*(B-1)+192D^2 L.                  (MC7)

Every gap-pass comparison count obeys C_key<=W+(N-g)_+, so all scans
and comparisons are included in

    TOTAL_finite<=2N*m*(B-1)+384D^2 L+2NL.         (MC8)

The final actual gap1 sorts the finite original input. The boundary term
is independent of N at fixed B,m and is not silently discarded. For
N>=D^2 L it is O(N), so this whole family has a genuine paid cost
O(N[mB+m^2]) along the full actual word. There is no assertion that all
ordinary inputs obey MC7 or that a prefix can cheaply force this family.

This demonstrates a consistent residual-digit account over many
successive costly scales. Extending its carry-cone invariant or its
one-time activity budget to arbitrary non-tensor inputs remains the
global upper obligation. The already proved519 mean result is not
reopened or claimed again.

## Later scope correction: arbitrary coefficients really do reactivate

The once-activation rule above is restricted to its power-clock family.
It does not extend to arbitrary integer digit coefficients. The later
exact BF theorem in
`scratch-agent-oct28-algebra-global-binary-coefficient-fold-history.md`
gives one B=2 original field with every digit active at every scale,
and exact whole-period fee P*m*(m+3)/4. The later PB construction in
`scratch-agent-oct28-algebra-global-plateau-coefficient-reactivation.md`
extends repeated activation through a genuine constant-radix SC cooling
plateau. The root integration
`scratch-root-oct28-sparse-cooling-whole-word-boundary.md` proves that
the proposed theta1/4 SC whole-word fee itself fails. These later results
do not contradict MC1--8; they prevent applying its special nonrenewal
property to the entire retained image or to arbitrary ordinary inputs.
