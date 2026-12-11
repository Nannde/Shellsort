# Every sparse-anchor row can be costly on one actual plateau history

2026-10-28. A chronological coefficient construction extending BF and
the lower lane's general-base all-active recurrence. It gives one
ordinary input whose digits reactivate through an entire constant-radix
cooling plateau. It is a boundary for the concrete SC fixed word, not a
lower bound for arbitrary Shellsort schedules. HC's exact prefix image,
DR's named-key reflection, and FD's finite locality are explicitly used.

## PB1. One fixed plateau, and coefficients chosen once at its entrance

Fix t>=1, B=2^t, and any strictly decreasing dyadic anchors

    H_s=2^h_s,  s=0,...,L,
    H_s/H_(s+1)>=2.

At stage s<L execute the actual anchor H_s followed by H_s+d_j in
descending j, where d_j=B^j<H_s. Then execute the next anchor H_(s+1).
Duplicate consecutive anchors may be deleted. A top partial digit has
radix b_(j,s)=2^min(t,h_s-jt); all lower digits have radix B.

For each j present at stage s, define its coefficient BACKWARD, once
and before the input is supplied. After the last stage set every
remaining coefficient to2d_j. Generally prescribe the post-row value

    beta_(j,s)=gamma_(j,s+1)  if d_j<H_(s+1),
                2d_j         otherwise,

with beta_(j,L-1)=2d_j at the terminal boundary, and put

    gamma_(j,s)=2(H_s+d_j)-beta_(j,s).             (PB1)

Induction gives the exact integer properties

    gamma_(j,s) is divisible by2d_j,
    H_s+2d_j<=gamma_(j,s)<=2H_s,
    2d_j<=beta_(j,s)<=H_s.                        (PB2)

Indeed a surviving future gamma is at most2H_(s+1)<=H_s, and a
removed digit's2d_j is also at most H_s. No coefficient is chosen from
the evolving numeric input; PB1 is a parameter-only fixed construction.

Let P=H_0, write r=sum d_j u_j in its actual mixed radices, and form

    C_0=(1/2)sum_j gamma_(j,0)(b_(j,0)-1),
    V_0(r)=C_0-sum_j gamma_(j,0)u_j,
    X(i)=i+V_0(i mod P).                          (PB3)

This is a zero-mean integer bijection: each coefficient
d_j-gamma_(j,0) is an odd multiple of d_j, hence a unit in the true
power-of-two digit radix. It defines ONE original field for the entire
plateau, not one separately chosen input per stage.

## PB2. The complete actual row reflects every digit

At a current stage H=H_s, induction gives the actual centered field
with coefficients gamma_(j,s). Before descending digit j, the higher
digits have already been changed to beta_(l,s)<=H. Write d=d_j,
b=b_(j,s), gamma=gamma_(j,s), g=H+d. Adding a positive runner distance a
increments this digit by a, with carry z=floor((u_j+a)/b).

If z=0, no higher digit changes, and

    X(i+a g)-X(i)=a(H+d-gamma)<0.

Thus exactly the candidates a=1,...,b-1-u_j are inverted. For z>=1,
adding z to the higher mixed-radix integer has a total positive digit
increment at most z: implement it as z successive unit additions, each
of which has exactly one positive digit increment1. Every higher
coefficient is at most H, so its total adverse contribution is at most
H z; higher digits that decrease only help the raw order. Consequently

    X(i+a g)-X(i)
       >= a(H+d-gamma)+(b gamma-H)z.              (PB4)

This is positive for every gamma in [H+2d,2H]. It is affine in gamma,
so it suffices to check the endpoints. At gamma=H+2d it is
H[(b-1)z]+d(2bz-a), positive because a<=b(z+1)-1<=2bz-1.
At gamma=2H it is H[(2b-1)z-a]+ad, positive because
(2b-1)z-a>=(b-1)(z-1)>=0. Top carry into a whole H period contributes
additional positive physical order and cannot invalidate this bound.

The COMPLETE runner inversion list is therefore exactly

    a=1,...,b-1-u_j.                              (PB5)

The actual named-key motion is g(b-1-2u_j), reflecting u_j to b-1-u_j
with no changes to lower or higher digits. The output coefficient is

    gamma'_j=2(H+d)-gamma_j=beta_(j,s).            (PB6)

The center changes by (b-1)(H+d-gamma), precisely the change needed
for the new coefficient half-sum. This is DR's actual inversion and
destination proof for a wider coefficient interval, not a binary-only
model or an uncharged abstract reflection. Per H-period the genuine
complete pass costs H(b-1)/2 successful shifts. All digits in every
stage are active on this SAME original input.

## PB3. Exact anchor reduction, including a split partial digit

After the row, let h=H_(s+1), R=H/h. Split the current top digits at h.
For the possibly cut digit at place d_l<h write
u_l=v_l+b'_l w_l, where b'_l=h/d_l; its retained lower part has radix
b'_l. All digits at places d_j>=h are wholly in the high part.
Write the field as

    X(i)=i+C-f_low(i mod h)-f_high(floor(i/h) mod R).

Every high coefficient is an even multiple of h: for the split digit,
gamma_l b'_l/h=gamma_l/d_l is even, and for a whole removed digit this
follows from2d_j dividing gamma_j and h dividing d_j. Its centered
high average is therefore

    C_high=(1/2)sum highcoeff*(highradix-1)=h beta,
    beta integer.

For a fixed h-residue u, the h-runner raw values are

    u+C-f_low(u)+h[k-b(k mod R)],
    b(v)=f_high(v)/h.

The map k->k-b(k mod R) is an integer bijection with mean displacement
-beta. Its residue map is triangular with odd unit at every high
power-of-two digit. Its increasing rearrangement is therefore exactly
k-beta, with the mean fixing its integer alignment. The actual
complete h-sort has endpoint

    X_after(i)=i+(C-C_high)-f_low(i mod h).        (PB7)

The remaining coefficients are UNCHANGED, and C-C_high is their exact
new half-sum. No global rank translation or independent child input is
introduced. This also handles an anchor that cuts only part of the
highest base-B digit. The anchor's actual moves are nonnegative and
remain in the full fee; no particular reverse-block anchor formula is
needed for the row lower bound.

PB6 and PB7 prove the full chronological invariant by induction.

## PB4. Periodic and finite same-input fee

Per original P-period the row moves over the plateau are exactly

    W_rows_per_P=(P/2) sum_(s=0..L-1) sum_(j:d_j<H_s)(b_(j,s)-1).
                                                        (PB8)

All anchors are additionally executed. In particular, the row fees
cannot be amortized to O(P sum_s m_s) on this entire coefficient family
when B grows: the factor B-1 is genuinely repaid at every stage by
the already evolving coefficients, rather than by reinstalling a source.

For a finite ordinary input, restrict the ORIGINAL X to N consecutive
sites, P dividing N, and rank-standardize once. Let D=C_0. Every actual
full-pass raw endpoint stays within i+-D. With T the total plateau
pass count, the FD dependency-radius proof gives exact finite/periodic
agreement at the kth entry away from4Dk sites of each boundary.

If N>=32D(T+1)+16P, at least N/2 starts in whole P-periods remain far
enough from the boundary for the COMPLETE inversion lists PB5 to
agree. Put b_max=max_j b_(j,0), the largest actual initial radix; every
later radix is at most b_max. Their inversion partners have positive
runner distance at most b_max-1 along gaps at most2P. Since
D>=P(b_max-1)/2, the same O(D) partner margin is already covered by
this condition, including a top-only partial digit with B>P. Thus the
actual finite word has

    W_rows_finite>=(N/4) sum_s sum_j(b_(j,s)-1).   (PB9)

All prerequisite prefix comparisons/scans and the entire actual tail
remain paid. The bound does not replace a finite insertion fee by an
infinite mean without a physical interior argument.

## PB5. Genuine production plateau of SC

Use SC's theta=1/4 fixed word on original N=2^h_0. In the exponent
range [h_0/4,h_0/2], the radix exponent t=floor(log_2 h/4) changes at
most once. One constant-t subinterval has length at least h_0/8.
Trim a fixed number of stages at either end and at radix transitions.
It still contains Omega(h_0/log h_0) stages because each cooling step
is O(log h_0), and h stays Theta(h_0).

At its first current anchor P<=2^(h_0/2), HC says that the whole prior
positive image equals the previous same-t table class after the trimmed
margin. PB3 initially holds every older aligned K P+d_j with K>=2:
adding d_j has at most one positive mixed-radix digit increment1 and
all coefficients are at most2P, so its raw increment is at least
K P+d_j-2P>0. Higher offsets are P multiples. Therefore this SAME
ordinary input is fixed by the entire actual preceding prefix; only
its comparisons/scans occur there. HC makes all still older table
constraints positive consequences of that same previous table.

Here D and T are P times a polynomial in h_0 and a polynomial in h_0,
respectively. The actual production length N=2^h_0 therefore satisfies
PB9's finite margin for all sufficiently large h_0. No artificial
enlargement of an already specified production input is needed.

Each stage has m_s=Theta(h_0/log h_0) digits, all but one of full radix
B=Theta(h_0^(1/4)). Applying PB9 to all these actual stages gives

    W_SC(N,x_N)
       =Omega(N h_0^(9/4)/(log h_0)^2).           (PB10)

Moves after this chosen plateau are nonnegative and all remaining
passes, including final1, still genuinely sort the same original input.
This disproves the desired WHOLE-SC bound O(N h_0^2/(log h_0)^2), not
only its already disproved SC7 per-stage estimate. It also precludes
an O(N h_0^2) whole-word move bound for this particular theta1/4 family.
It is not a lower bound for all fixed schedules and does not reopen
the already established519 secondary mean result.
