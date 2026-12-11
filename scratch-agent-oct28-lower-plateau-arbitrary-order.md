# The entire SC plateau obstruction survives every within-row order

2026-10-28. Extension of PB's same-original-input plateau construction,
credited to `scratch-agent-oct28-algebra-global-plateau-coefficient-reactivation.md`.
It reuses AF6's arbitrary-mask carry argument from
`scratch-agent-oct28-lower-all-radix-fold-history.md`. The extra observation
is that SC's actual cooling ratios provide the required coefficient
cone for EVERY mixed mask. This closes an ascending-order escape for
the concrete SC family; it is not an all-word complexity lower.

## AO1. One extra future coefficient row, chosen before execution

Use a constant radix exponent t, B=2^t, and strictly decreasing dyadic
anchors H_0,...,H_L. Count the actual rows s=0,...,L-1. Each row begins
with its real H_s anchor and then executes all H_s+d_j, d_j=B^j<H_s,
in ANY prescribed permutation. The top digit may have smaller radix.
Assume

    2<=R_s=H_s/H_(s+1)<=B/2.                     AO1

At the next, UNCOUNTED anchor H_L choose gamma_(j,L)=2H_L for each
remaining digit. Choose all earlier coefficients backward exactly as
PB, putting

    beta_(j,s)=gamma_(j,s+1) if d_j<H_(s+1),
                2d_j        otherwise,
    U_(j,s)=gamma_(j,s)=2(H_s+d_j)-beta_(j,s).     AO2

These coefficients are parameters of ONE original periodic source.
They are not selected from the evolving input. PB2 still gives

    H_s+2d_j<=U_(j,s)<=2H_s,
    2d_j<=beta_(j,s)<=H_s.

The extra future row ensures a surviving digit's future coefficient is
at least H_(s+1)+2d_j even in the LAST counted row. The actual remaining
word after the H_L anchor is unrestricted and its costs are nonnegative;
no property of that tail is needed for the lower.

## AO2. The future field supplies a cone for every current subset

Fix one counted row, H=H_s and h=H_(s+1). For adjacent current digit
places d_j,d_(j+1)=B d_j<H, AO1 implies

    d_j<H/B<=h/2.

Thus digit j survives the next anchor, and

    beta_j=gamma_(j,s+1)>=h+2d_j.

Consequently

    B beta_j>=B h>=2H>=U_(j+1).                  AO3

At ANY intermediate subset of the current offsets, each coefficient
is U_j (unexecuted) or beta_j (executed). Both bounds in AO3 therefore
give the nonnegative carry cone

    B gamma_j>=gamma_(j+1)                       AO4

for every adjacent actual pair of digits, independent of that subset.
The current top digit has no higher neighbor; its smaller actual radix
causes no exception.

## AO3. Every unexecuted offset has the same actual inversion partners

Consider current gap g=H+d_j and current coefficient U_j>g. Let b_j
be its actual digit radix (B except possibly at the top). The exact
mixed-radix carry formula for adding a at digit j is

    X(i+ag)-X(i)
      =a(g-U_j)
       +sum_(l=j)^(top-1)(b_l gamma_l-gamma_(l+1))z_l
       +b_top gamma_top z_top.                  AO5

Every carry z_l is nonnegative and all coefficients in the sum are
nonnegative by AO4. For a nontop current digit, AO3 gives

    B U_j-gamma_(j+1)
      >=B(U_j-beta_j)=2B(U_j-g).

For the top current digit, its final wrap coefficient b_j U_j is at
least 2b_j(U_j-g), since U_j<=2H<2g. If the first carry z_j>=1, AO5
therefore gives

    X(i+ag)-X(i)>=(U_j-g)(2b_j z_j-a)>0,

using a<=b_j z_j+b_j-1. If z_j=0, every higher carry vanishes and the
exact difference is a(g-U_j)<0. Thus, for EVERY preceding subset of
offsets, the COMPLETE actual inversion list is precisely

    a=1,...,b_j-1-u_j.

The real pass reflects that digit, changes U_j to beta_j, and leaves
all other coefficients unchanged. Its fee per current H-period is
H(b_j-1)/2. Hence every prescribed permutation has exactly the same
row endpoint and row fee. This is an actual statement about this one
source, not commutation of arbitrary Shellsort passes on arbitrary inputs.

PB's actual next-anchor reduction, including a split partial digit,
now carries the same future field into the next row. Induction follows
one original input through the entire counted plateau. Comparisons,
scans, old prefix and eventual actual tail all remain paid.

## AO4. The concrete SC cooling ratio always satisfies the condition

In the actual theta=1/4 SC definition,

    t=floor(log_2 h/4), B=2^t, m=ceil(h/t),
    R=2^floor(log_2(sqrt(m)/(8B))).

Whenever t>=1 and that decrement is positive, m<=h<16B^4, while
R<=sqrt(m)/(8B). Hence

    R < B/2.                                    AO6

This verifies AO1 on each actual constant-t production plateau;
it is not an additional asymptotic guess. Choose one extra future
stage inside the same plateau for AO1's terminal coefficient condition.
Discarding one counted row does not change PB5's asymptotic lower.

HC's exact prefix image is independent of the within-block order,
because it uses the actually acquired semigroup, not an execution
order. The same original source therefore holds the entire earlier
prefix after trimming the same transition margin. PB's finite locality
also uses only the real pass count and initial displacement envelope,
so it applies without change to these different offset permutations.

Thus EVERY variant of the concrete SC word which independently permutes
the offsets inside each row, including fully ascending rows, has a
single original ordinary input with

    W_SC(N,x_N)=Omega(N (log_2 N)^(9/4)/(log log N)^2).

The hard input is chosen from the fixed anchors and does not depend on
their within-row permutations. This refutes the proposed matching-rate
upper for that entire row-order family. It leaves arbitrary choices of
offsets, varying residue units, and the unrestricted optimal Shellsort
complexity open.

The companion fresh audit checks 79 exact arbitrary-mask passes with
26,948 moves, 16 actual anchor reductions (nine rows have partial top
digits), and 60 complete periodic histories with independently shuffled
row orders. Two literal finite ordinary histories retain 19 complete
passes, 949,328 bulk endpoint checks, 1,227,165 actual shifts (672,148
in the counted rows), 2,238,638 key comparisons and 1,011,662 root scans.
It also checks the exact SC cooling-ratio premise at 16,386 finite
positive-decrement parameters. All checks completed with exit code zero;
the unbounded parameter statement follows from AO6, not from that table.
