# One all-active ordinary input for every radix of the complete cooling word

2026-10-28. A positive same-original-input extension of algebra's BF
binary coefficient-fold construction, credited to
`scratch-agent-oct28-algebra-global-binary-coefficient-fold-history.md`.
The exact DR digit reflection and anchor reduction are reused. The new
choice of a coefficient recurrence makes every offset activate at every
stage for EVERY integer radix B>=2, with all carries accounted for.

This proves a full-word lower for this specified fixed-radix word. It is
not a lower for all schedules or a matching unrestricted Shellsort bound.

## AF1. Prescribe all future coefficient folds in the original input

Let B>=2, m>=1, P=B^m and d_j=B^j. Set

    x_0=1,
    x_l=B^l+1-x_(l-1),  1<=l<=m.                 AF1

The recurrence gives the elementary bounds

    1<=x_(l-1)<=B^(l-1),
    (B^l+1)/2 < x_l <= B^l,                      AF2

for l>=1. For B=2 the strict lower bound follows recursively as well:
x_(l-1)<=2^(l-1), so x_l>=2^(l-1)+1.

Choose the one original coefficient list

    gamma_j=2d_j x_(m-j),
    C=(B-1)/2 sum_j gamma_j.

For i=qP+r, r=sum_j d_j u_j, define

    X(i)=i+C-sum_j gamma_j u_j.                   AF3

This source is fixed once B,m are fixed. No stage input is subsequently
replaced or reconditioned. The coefficients lie in [2d_j,2P] and C is
an integer. The displacement has mean zero and |X(i)-i|<=D=C.

AF1 gives x_l congruent to 1-x_(l-1) modulo B, starting from x_0=1.
Thus x_l is congruent to 0 or 1 modulo B. Each diagonal coefficient
1-gamma_j/d_j=1-2x_(m-j) is congruent to +1 or -1 modulo B. Consequently
the base-B triangular residue map r -> X(r) mod P is a permutation for
EVERY B, including odd and composite B. Periodic translation by P then
makes X a genuine bijection of the integers.

## AF2. The entire fixed word and its actual chronological state

For s=m,m-1,...,1 execute anchor H=B^s, followed by offsets

    H+d_j,   j=s-1,s-2,...,0.

After all these stages execute anchor 1. There are
L=m(m+1)/2+m+1 actual complete insertion passes. All requests, key
comparisons and root scans are retained. This fixed word sorts every
finite ordinary input through its actual final gap one.

At entry to stage s, the SAME actual periodic state has period H and
coefficient gamma_j=2d_j x_(s-j), for j<s. During this stage higher
already processed digits have the future-stage coefficients
2d_l x_(s-l-1), while lower unprocessed digits retain the entry ones.
In particular every higher coefficient is at most

    2d_l B^(s-l-1)=2H/B<=H.                      AF4

The current coefficient gamma=2d x_(s-j), d=d_j, satisfies

    H+d<gamma<=2H,
    gamma'=2(H+d)-gamma=2d x_(s-j-1)<=2H/B.        AF5

The strict first inequality follows from
gamma=2H+2d-2d x_(s-j-1) and 2d x_(s-j-1)<=2H/B<=H.
It gives gamma>=H+2d>H+d.

## AF3. The complete inversion list, including arbitrary carries

At an offset g=H+d and physical site i, let u be its current base-B
digit j. For a positive runner distance a, put z=floor((u+a)/B).
Adding ag changes that digit by a-Bz and increments the higher integer
by z. Adding z to a nonnegative base-B integer produces at most z
positive digit-unit increments: implement it as z successive unit
increments, each with one +1 digit and only nonpositive carry resets.
Net positive change is bounded by total positive path change.

All higher coefficients are nonnegative and at most H by AF4. Therefore
their weighted increase is at most Hz, even with every far carry and
whole-period wrap. The raw key difference obeys

    X(i+ag)-X(i)
      >=a(H+d)-gamma(a-Bz)-Hz
       =a(H+d-gamma)+(B gamma-H)z.                AF6

For z>=1, a<=Bz+B-1. Since H+d-gamma<0, substituting this upper
bound for a gives the LOWER bound

    X(i+ag)-X(i)
      >=z[(B-1)H+B d]+(B-1)(H+d-gamma).

The first coefficient is positive. Minimize at z=1 and use gamma<=2H:

    X(i+ag)-X(i)
      >=(B-1)(2H-gamma)+(2B-1)d>0.               AF7

For z=0 there is no higher carry, and the exact difference is
a(H+d-gamma)<0. The COMPLETE actual inversion list is therefore

    a=1,...,B-1-u.                               AF8

These are precisely the DR digit-reflection partners. The real complete
insertion fee is H(B-1)/2 per current H-period. Every named key moves
by g(B-1-2u), reflecting only this digit to B-1-u. Reexpressing that same
numeric key at its actual destination changes only its coefficient:

    gamma -> gamma'=2(H+d)-gamma,

with the center changing to the appropriate half-sum. AF1 makes this
EXACTLY the desired next-stage coefficient in AF5. The chronological
invariant closes through all descending offsets, without a carry cone
or independent next-stage source.

## AF4. Every real anchor reduces the period, and the whole word is costly

At the end of stage s, its highest remaining digit j=s-1 has coefficient
2d_j x_0=2d_j. Put h=H/B=d_j. For each fixed lower residue, the B
keys in the old H-period are reversed with consecutive numeric spacing
h. The actual complete h-pass sorts these keys, costs H(B-1)/2 per
old H-period, and removes exactly that top digit. The centered remaining
field has period h and coefficients 2d_j x_(s-1-j), as required for
the next stage. This is the DR anchor identity with lower digits carried
unchanged. The top P-anchor is inert; the final gap-one anchor is paid.

All m(m+1)/2 offsets activate, and all m period-reducing anchors each
cost P(B-1)/2 per original P-period. Thus

    W_per_P=P(B-1)m(m+3)/4.                      AF9

This is one fixed original ordinary integer-bijection source through
the entire fixed word. It supplies actual repeated digit activity and
does not reset a worst tensor independently at different checkpoints.

The original source is P-sorted and holds every K P+d_j, K>=2. The same
positive-unit bound applied to the initial coefficients (all<=2P)
gives X(i+a(KP+d_j))-X(i)>=a d_j>0. Any actual earlier aligned prefix
using those orders is inert on this same source and retains its genuine
comparison and scan bill.

## AF5. One original finite ordinary input, with a paid boundary

Restrict AF3 to N sites, with P dividing N, and rank-standardize those
distinct raw keys ONCE. Let L be the actual whole-word request count,
including any old aligned inert prefix. The real finite array is an
ordinary permutation, and every subsequent pass is literal insertion.

The original envelope |X(i)-i|<=D=C persists under every inverted
exchange. The existing FD locality argument gives a complete-pass
dependency radius at most 4D. After t passes, finite and periodic raw
states therefore agree farther than 4Dt from either physical boundary.
Every counted inversion in AF8 has span below B(H+d)<=2BP; this is
also below a fixed multiple of D+BP. Use the safe common margin

    R=4D(L+1)+2BP.

For N>=8R+8P, more than N/2 sites in complete original P-periods lie
inside this common bulk with all their counted inversion partners.
At least half the full-periodic move density survives on the same
actual finite input. Consequently

    W_finite>=N(B-1)m(m+3)/8.                    AF10

The real final gap-one pass sorts that finite input; its comparisons
and scans, and those of every earlier pass, remain the word's true
cost. Formula AF10 is a lower for this specified word only. General
growing-radix schedules which cool by less than a factor B have a
different partial-digit geometry; no extension to them is asserted here.

## AF6. Every within-stage permutation has the same complete fee

The all-active source also handles ANY permutation of the offsets within
each stage, with the anchor positions kept fixed. Thus ascending order
has exactly the same repeated activity and full movement fee AF9.

At stage s define the entry and reflected coefficients

    U_j=2d_j x_(s-j),
    L_j=2d_j x_(s-j-1)=2(H+d_j)-U_j.

The recurrence gives the exact adjacent identity

    B L_j=U_(j+1),    j<s-1.                     AF11

At an arbitrary intermediate mask, each coefficient is U_j or L_j,
according to whether its unique current-stage offset has executed.
Hence EVERY mask satisfies the carry cone B gamma_j>=gamma_(j+1),
since gamma_j>=L_j and gamma_(j+1)<=U_(j+1).

Consider an unexecuted current digit j, whose coefficient is U_j>g.
Write z_l for all base-B carries after adding a at this digit. The
exact difference, with the finite top wrap retained, is

    X(i+ag)-X(i)
      =a(g-U_j)
       +sum_(l=j)^(s-2)(B gamma_l-gamma_(l+1))z_l
       +B gamma_(s-1)z_(s-1).                    AF12

Every carry is nonnegative and every listed carry coefficient is
nonnegative. At the first carry, for j<s-1, AF11 gives

    B U_j-gamma_(j+1)
      >=B(U_j-L_j)=2B(U_j-g).

For the top digit the final term has coefficient B U_j, which is
also at least 2B(U_j-g) because U_j<=2H<2g. Thus if the first carry
z_j>=1, AF12 is at least

    (U_j-g)(2B z_j-a)>0,

using a<=Bz_j+B-1. If z_j=0 then all higher carries vanish and the
exact difference is a(g-U_j)<0. The same complete inversion list AF8
and same coefficient reflection therefore hold for ANY current mask.

The actual offset maps commute on this restricted source family: each
reflects its own digit and changes its own coefficient from U to L,
leaving the others unchanged. After every offset has executed, the
stage endpoint and next anchor are identical for all permutations.
The proof follows one actual complete word at a time. It does not
commute arbitrary Shellsort passes on arbitrary inputs.

The fresh independent all-inversion-partner audit checks 23 periodic
histories with 246 complete passes and 45,775 moves, plus four literal
finite ordinary histories with 37 passes, 747,840 exact bulk comparisons,
838,497 successful shifts, 1,687,365 key comparisons and 849,139 root
scans. The arbitrary-order extension separately checks 112 mixed-mask
passes and 40 complete words with randomized row orders. All checks
completed with exit code zero; the all-size proofs are AF1--AF12.
