# Exact repeated digit activation on one complete binary sparse-anchor history

2026-10-28. A new full-history calculation extending MC/DR. It gives a
whole-word quadratic-logarithmic move family for the B=2 sparse-anchor
word. This is a lower/calibration for THAT fixed word only, not a lower
bound for all Shellsort schedules. It also precisely characterizes a
larger additive coefficient class and its residual activity budget.

## BF1. Arbitrary independent integer coefficients

Fix P=2^m, d_j=2^j. Choose independently

    gamma_j=2d_j x_j,
    1<=x_j<=2^(m-j), integer.                     (BF1)

Set C=(1/2)sum gamma_j and V(r)=C-sum gamma_j u_j, where u_j are the
binary digits of r. The ordinary integer field X(i)=i+V(i mod P) is a
zero-mean integer bijection: its jth digit coefficient d_j-gamma_j is
an odd multiple of d_j, so the low-to-high residue map is triangular
with a unit at every digit. Unlike MC, no clock order or carry-cone
inequality is assumed.

Execute the complete fixed word whose stages s=m,...,1 consist of
anchor H=2^s followed by H+2^j for j=s-1,...,0, ending with anchor1.
Consecutive duplicate anchors can be omitted. This word sorts every
ordinary finite input because of its final gap1; all scans are paid.

## BF2. One actual digit pass is a coefficient fold

At stage H=2^s, the actual field has period H and all remaining
coefficients satisfy

    2d_j<=gamma_j<=2H,
    gamma_j is a multiple of2d_j.                 (BF2)

Before descending current digit j, all higher coefficients have already
become at most H. Write g=H+d_j. If gamma_j<=H, the COMPLETE g-pass is
inert. To see this, adding a positive runner distance a increments the
binary integer starting at digit j by a. The sum of POSITIVE changes
of its digit values is at most a: implement the addition as a successive
unit additions, each of which has exactly one positive digit change1.
All coefficients affected are at most H. Thus the raw value difference
is at least a(H+d_j)-aH=a d_j>0, including arbitrary carries and wraps.

If gamma_j>H, its integer granularity gives gamma_j>=H+2d_j. The ONLY
runner inversions are adjacent and start at current bit u_j=0. For
a=1, no carry then gives difference H+d_j-gamma_j<0; with bit1 the
carry is ordered. For even a=2b, the current bit is unchanged, and the
higher integer increases by b. Its positive coefficient cost is at most
bH, giving value difference at least bH+2b d_j>0. For odd a=2b+1>=3:
starting bit0, the cost is at most gamma_j+bH<=2H+bH, while the physical
increment is (2b+1)(H+d_j), hence the difference is positive for b>=1.
Starting bit1, the current coefficient decrease only helps, and the
higher cost is at most (b+1)H, again giving a positive difference.

Thus the pass is genuinely matching on this source and costs H/2 moves
per current period when active. It flips the current bit and no other
digit, with named-key motion g(1-2u_j). Reexpressing the SAME key at
its actual destination changes only this coefficient:

    gamma'_j=2(H+d_j)-gamma_j,                    (BF3)

which lies in [2d_j,H] and remains a multiple of2d_j. Other coefficients
are unchanged, and C changes to their correct half-sum. A passive digit
is unchanged. This proves the inductive higher-coefficient premise.

The top digit j=s-1 now has gamma=H=2d_j (its only possible entry values
were H,2H). The real next anchor h=H/2 sorts each reversed top-bit pair,
costs H/2 moves per old period, deletes that coefficient, and carries
all lower coefficients unchanged. Remaining coefficients are at most
H=2h, proving BF2 for the next scale. The same original input is followed
through every actual pass, without reinstalling a stage tensor.

## BF3. Exact full-history activity count

For digit j, let l=m-j and initialize the integer x_l=gamma_j/(2d_j).
Its successive scalar maps are

    x_(r-1)=x_r                         if x_r<=2^(r-1),
            2^r+1-x_r                  otherwise,
    r=l,l-1,...,1.                                (BF4)

The second branch is exactly one actual active digit pass. Let A_j be
its number of second-branch choices; 0<=A_j<=m-j. Every stage anchor
has price P/2 per original period, and every digit activation also has
price P/2. Therefore the exact whole-word periodic move fee is

    W_per_P=(P/2)[m+sum_j A_j].                   (BF5)

This recovers the power-clock MC family: a power-clock digit activates
at most once. General integer coefficients can activate repeatedly.

In particular choose, independently for each l=m-j,

    x_l=(2^(l+2)+3-(-1)^l)/6.                    (BF6)

These are integers, x_0=1, and x_l=2^l+1-x_(l-1). Thus every branch
of BF4 is active. All m(m+1)/2 possible digit activations occur on ONE
original field, and

    W_per_P=P*m*(m+3)/4.                          (BF7)

The coefficients are all approximately4P/3, with small digit-dependent
integer corrections. Unlike selecting a fresh worst tensor per stage,
BF6 is one fixed ordinary integer-bijection input and BF3 proves its
entire actual chronology. In particular the nonregenerating power-clock
activity from MC does not extend to arbitrary integer coefficients.

## BF4. Finite ordinary arrays, paid boundaries and scans

Restrict the original field to N sites with P dividing N and rank
standardize once. Let D=C=max|V| and L=m(m+1)/2+m+1 be the literal
pass count. The same bounded-envelope and dependency-radius argument
as FD/MC applies: each pass has raw dependency radius at most4D, and
finite/periodic entries agree away from a4D margin per preceding pass.

For N>=16D(L+1)+4P, at every active macro and every noninitial anchor,
at least N/2 left-start sites in whole P-periods have their full entry
inversion partners in that common interior. Each periodic active pass
has P/2 inversions, so its actual finite fee is at least N/4. Hence the
BF6 source has

    W_finite>=N*m*(m+3)/8.                        (BF8)

Increasing N by a fixed factor if needed absorbs integer endpoint-period
rounding; a safe sufficient condition is N>=32D(L+1)+8P. The final gap1
is actually executed and sorts the finite rank-standardized input.
Actual comparisons and scans of the full word are paid literally.

This proves an Omega(N log^2 P) whole-word move family for this specific
B=2 schedule. It does not settle growing-radix SC, arbitrary nonadditive
inputs, or the unrestricted optimal Shellsort bound. No already proved
secondary519 result is reopened.
