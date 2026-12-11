# Old rotated orders sharply constrain an additive field in the new frame

2026-10-28. A quantitative source-model theorem for the new rotating
sparse architecture. It explains why the earlier AF/PB source cannot
simply be rewritten in the new digit frame. This does not give a
general actual-fee upper, and does not assume arbitrary input states
remain additive after real passes.

## RC1. Exact old and new units, and an ordinary finite interpretation

Let H=2^h, B=2^t and R>=2 be a power of two, and suppose

    rho=2R+3<B,    lambda=rho-B.

Let c_old be odd modulo RH, and choose odd c modulo H with

    lambda c=c_old modulo H.

The actual old and proposed new gaps at place d_j=B^j<H are

    G_j=RH+(c_old d_j mod RH),
    g_j=H+(c d_j mod H).

Every G_j<2RH. Write u(i)=(c^(-1)i mod H) in its actual mixed-radix
digits u_j, with full radix B except possibly the top radix b_*.
Consider ANY real additive field

    X(i)=i+C-F(u(i)),
    F(u)=sum_j gamma_j u_j.                       RC1

The coefficients can have either sign and no size bound is imposed.
The mean center C is irrelevant to the inequalities. This is a model
of one raw periodic source, not an assertion about all reachable states.

The source need not itself be an integer bijection. To give an ordinary
finite interpretation, restrict it to N consecutive sites and refine
ties by increasing original physical position before rank-standardizing
once. If the resulting ordinary input holds G_j, then the corresponding
raw pairs have X(i)<=X(i+G_j). Taking N>=(2R+1)H ensures that EVERY
physical phase i in [0,H) and its G_j-partner are present. Thus the
following necessary conditions apply to genuine ordinary rank-refined
finite inputs as well as to the periodic raw field.

## RC2. Sharp one-coordinate necessary bounds, even with signed coefficients

For EVERY nontop digit j, the old G_j-order implies

    -G_j/(B-rho) <= gamma_j <= G_j/rho.           RC2

Indeed adding G_j to a physical position adds lambda d_j modulo H
to its new-frame coordinate. Fix current digit u_j=0. Since
lambda=rho-B<0, the current digit increases by rho and the encoded
higher integer decreases by one modulo its full range. Average the
raw inequality over ALL higher digit phases, keeping lower digits fixed.
The higher field has the same finite average before and after this
cyclic decrement. Its contribution cancels exactly, leaving

    rho gamma_j<=G_j.

This is an average over the physical phases of ONE deterministic raw
array. It is not a reconditioned input distribution or a separately
selected state. Negative higher coefficients cause no problem.

For the other direction, set u_j=B-rho. Adding lambda d_j then reduces
this digit to zero without changing any higher or lower digit. The raw
inequality becomes -(B-rho)gamma_j<=G_j, giving RC2's lower bound.

At the top radix b_*, let eta=rho mod b_*. Since b_* is a power of
two and rho is odd, 1<=eta<b_*. The old top gap adds eta to its top
digit modulo b_*. The maximum change in its weighted field gives

    -G_*/(b_*-eta) <= gamma_* <= G_*/eta.        RC3

For one coefficient with all other coefficients zero, RC2 (or RC3)
is exactly the condition for this one old gap order. Thus the displayed
coefficient bounds are sharp for that individual constraint; jointly
holding the entire old table may impose more constraints.

Because G_j<2RH and rho=2R+3, every positive nontop coefficient is
strictly below H. Every negative nontop coefficient has magnitude less
than 2RH/(B-rho), which is smaller by the factor R/B when R/B is small.

## RC3. Nonnegative coefficients obey a stronger simultaneous origin budget

Suppose all gamma_j>=0. Evaluate one old nontop gap at physical i=0,
whose new-frame coordinate is zero. The new coordinate is

    lambda d_j mod H=H-(B-rho)d_j.

Its current digit is rho and EVERY higher digit is at its maximum.
Therefore the single genuine raw order X(0)<=X(G_j) gives

    rho gamma_j +sum_(l>j)(b_l-1)gamma_l <=G_j.    RC4

The current term alone again gives gamma_j<H; the remaining positive
sum is a real joint restriction on all higher coefficients. This is
stronger than separately assuming each coefficient is at most 2H.

If the top radix b_*>rho, RC3 has eta=rho, and its nonnegative top
coefficient also satisfies gamma_*<H. In particular this holds whenever
H is a complete power B^m, whose top radix is B>rho.

Hence, when b_*>rho, EVERY nonnegative coefficient in RC1 is below H.
For any proposed new gap g_j and positive runner distance a, its digit
coordinate adds a units beginning at digit j. The sum of positive
digit-unit increments is at most a, by successive unit addition. With
all coefficients nonnegative and less than H, the weighted field
increase is strictly below aH. Consequently

    X(i+a g_j)-X(i) > a(g_j-H)>0.                RC5

EVERY new g_j order is already held. The real H-pass is inert as well,
since X(i+H)=X(i)+H. Thus the entire current row is inert on this
nonnegative additive source model when its old orders genuinely hold.
Its actual comparisons and root scans are still paid.

If b_*<=rho, all nontop coefficients are still below H, but the one
top coefficient can be larger. No conclusion that the row is inert is
asserted in that partial-top case.

## RC4. Scope for the continuing lower construction

AF/PB require active current coefficients exceeding the actual current
gap H+(c d_j mod H)>H. RC2 rules out such a nontop coefficient in the
new frame on ANY additive source holding the true old rotated table.
For a nonnegative source at a full-radix checkpoint, RC5 is stronger:
all current passes are already ordered, regardless of coefficient size
before applying the old-order constraints.

This does not mean the new rotating row is cheap for an arbitrary
ordinary input. A nonlinear periodic height, mixed signs with carry
effects, or the actual nonadditive field produced by prior passes is
not covered by RC5. It also does not preserve this model for free
through the full word. The theorem is a concrete restriction on a
candidate word-dependent hard-source construction, with the changing
unit and all genuine prior orders retained.

The fresh independent audit checks 1,729 signed sources holding the
entire true old table, 1,977 coefficient-bound instances, 1,924 joint
origin budgets and 961 nonnegative whole-row inert sources. It verifies
64 exact single-constraint boundary cases with integer-scaled arithmetic.
Nine literal finite ordinary histories retain 12,060 key comparisons
and 11,948 scans. Eight have no shifts, as predicted by RC5. The ninth
is the genuine partial-top exception H=32,B=16,R=4,c_old=1,gamma=(0,64):
it holds the entire old table but incurs 135 shifts in the real new row.
This confirms the stated top-radix caveat instead of extrapolating RC5
past its premise. All checks completed with exit code zero.
