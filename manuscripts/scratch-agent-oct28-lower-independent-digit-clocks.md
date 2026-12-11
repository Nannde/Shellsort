# Independent digit clocks: the carry cone is unnecessary

2026-10-28. Positive extension of DR and MC, credited to the exact
reflection in `scratch-agent-oct27b-global-r2-digit-reflection.md` and the
full-history clock setup in
`scratch-agent-oct27-algebra-global-multiclock-digit-payment.md`.
The new observation is a positive-digit-increment bound. It removes
MC's coupling between clocks entirely. The reflection and reverse-block
anchor formulas are reused, with a fresh all-carry proof below.

This remains a restricted ordinary input family, not an arbitrary-input
upper, an all-word lower, or a main matching complexity theorem.

## IC1. Factorially many independent clocks on one fixed word

Fix B>=2, m>=1, P=B^m, d_j=B^j. Independently choose

    j<=kappa_j<=m,    0<=j<m,
    gamma_j=2 B^kappa_j,
    C=(B-1)/2 sum_j gamma_j.

There is no monotonicity or neighboring-clock condition. On the whole
integer line, with r=sum_j d_j u_j, define

    X(qP+r)=qP+r+C-sum_j gamma_j u_j.             IC1

Every coefficient gamma_j is an even multiple of d_j. Thus the numeric
residue map modulo P is triangular in base B, with diagonal coefficient
1-gamma_j/d_j congruent to -1 modulo B when kappa_j=j, and to 1 modulo B
when kappa_j>j. Both are units modulo B. It is therefore a permutation
of the P residues. IC1 is a genuine integer bijection, has period P
with numeric translate P, and has mean displacement zero.

Execute the fixed complete word: for s=m,m-1,...,1, execute anchor B^s,
then B^s+B^j for j=s-1,...,0; finally execute anchor 1. The word is
independent of ALL clock choices, has m(m+1)/2+m+1 requests, and sorts
every ordinary input because it ends in gap one.

There are (m+1)! clock lists allowing kappa_j=j, and m! lists in which
every digit is initially unretired (kappa_j>j). MC's previous cone gave
only 2^(m-1) lists in this latter subfamily. Distinct coefficient lists
give distinct centered displacement fields, so these are actual numbers
of sources, not redundant parameter encodings.

The source holds every K P+d_j with K>=2, as well as P. For the first
assertion, adding a(KP+d_j) to a physical site adds a base-B units at
digit j, plus nonnegative whole periods. At most a positive digit-unit
increments occur; every coefficient is at most 2P. Thus the raw key
difference is at least a(KP+d_j)-2Pa>=a d_j>0.
These are genuine initial orders if an older aligned prefix uses them.

## IC2. A simple all-carry bound

For any nonnegative integer z and any base-B digit vector, adding z to
the encoded integer causes at most z positive digit-unit increments:

    sum_l max(u_l(new)-u_l(old),0) <= z.           IC2

To see this, perform z unit increments. Each increases precisely one
digit by one, unless it overflows the finite displayed digit range, and
resets any carried lower digits. Hence each contributes at most one to
the sum of positive changes along that incremental path. The positive
part of a net change is at most the sum of its path positive changes.
This argument also covers overflow beyond the highest displayed digit.

Consequently, if all relevant nonnegative coefficients are at most H,
the total increase of their weighted digit sum is at most Hz. Negative
digit changes only reduce that sum. No sign restriction on neighboring
carry coefficients B gamma_l-gamma_(l+1) is required.

## IC3. Exact invariant at an actual offset pass

At stage H=B^s, the actual field has period H. Its remaining digits
j<s have either their initial coefficient 2B^kappa_j with kappa_j<=s,
or the retired coefficient 2d_j. Consider the offset g=H+d_j in the
prescribed descending j order. Every HIGHER coefficient is at most H:

* a higher digit whose clock is s was already reflected in this stage,
  and now has coefficient 2d_l<=2H/B<=H;
* a higher digit waiting for a future stage has kappa_l<s, so its
  coefficient is at most 2H/B<=H;
* an earlier retired higher digit has the first bound as well.

Lower digits do not change when adding an integer multiple of d_j.

If the current digit is waiting or already retired, gamma_j<=H also.
For every a>0, IC2 bounds the increase in the entire relevant weighted
digit sum by Ha. Therefore

    X(i+a g)-X(i) >= a(H+d_j)-Ha = a d_j>0.       IC3

The WHOLE complete pass is inert, including every far runner pair.

If gamma_j=2H, write u=u_j and z=floor((u+a)/B). The new current digit
is u+a-Bz and the higher integer increases by z. IC2 bounds its weighted
increase by Hz. Thus

    X(i+a g)-X(i)
      >= a(H+d_j)-2H(a-Bz)-Hz
       = a d_j + H[(2B-1)z-a].                   IC4

When z>=1, a<=Bz+B-1 gives

    (2B-1)z-a >= (B-1)(z-1)>=0.

Thus every carried runner pair is strictly ordered. When z=0, no higher
digit changes and the exact difference is -a(H-d_j)<0. The complete
entry-inversion list is exactly a=1,...,B-1-u.

The DR named-key argument now applies verbatim: the actual destination
changes by g(B-1-2u), the digit reflects to B-1-u without changing any
other digit, and gamma_j changes from 2H to 2d_j. Its real successful
shift fee is H(B-1)/2 per current H-period. Every initially unretired
digit activates exactly once, at s=kappa_j. Initially retired digits
never activate. This is the same original input and actual word.

## IC4. Paid period reductions and exact whole-word fee

At the end of stage H=B^s, the highest remaining digit s-1 is retired.
Its initial clock was either s-1 (already retired) or at least s, in
which case it has now activated. Its coefficient is 2h for h=H/B.
For each fixed lower residue, the B keys in an H-period are therefore
in reversed order with consecutive numeric spacing h. The real h-pass
reverses that group, costs H(B-1)/2 per old H-period, and removes the
highest digit from the displacement field. The new centered field has
period h and all lower coefficients unchanged.

There are exactly m such anchor reductions (including final gap one),
and exactly a=# {j:kappa_j>j} offset activations. Therefore the exact
complete periodic movement fee is

    W_per_P = P(B-1)(m+a)/2.                      IC5

In particular ALL m! independently clocked unretired sources have the
SAME complete fee P m(B-1), including arbitrarily non-cone lists.
The full comparison and scan cost is still paid for every actual pass,
including every inert offset and anchor. IC5 is a movement formula;
no redundant comparator-network comparisons are substituted.

## IC5. Ordinary finite meaning and proof boundary

Take the same finite consecutive restriction of IC1 for every sample
and rank-standardize its distinct raw keys once. These are genuine
ordinary permutations. Literal finite checks in the companion audit
retain every prefix, ordinary inversion list, actual insertion move,
key comparison and root scan. The periodic calculation supplies a bulk
description; it is not asserted to equal every boundary key's trajectory.

A general finite transfer is available through the existing FD locality
argument with D=P m(B-1), which bounds the original raw displacement.
Each actual inverted exchange retains this envelope. The dependency of
one complete pass at a bulk site has radius at most 4D, since a pair at
distance at least 2D cannot be inverted and a named key's total net
motion is at most 2D. For L real passes, sites farther than 4DL from
the boundary agree with the periodic orbit. This keeps a finite boundary
term instead of treating the whole line as a finite ordinary input.

The increment is the arbitrary-clock all-carry proof, not a general
nonlinear superposition principle. The lower coefficients can interact
with more general heights that do not have this one-clock-per-digit
form. IC2 does not itself control those actual arbitrary inputs.
