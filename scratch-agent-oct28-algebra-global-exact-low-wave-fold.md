# An exact nonlinear low-subdigit fold through one actual rotating row

2026-10-28. This analyzes an actual nonlinear postrow field. It does not
assume that changing the odd digit frame preserves additive coordinates.
The construction is distinct from SD's larger positive low-wave row lower:
the present negative wave has a complete exact endpoint formula.

## WF1. A coefficient cone and its fixed original source

Fix H=2^h, B=2^t, an odd current unit c, and a dyadic M>=2 dividing B.
Let u(i)=c^{-1}i modulo H and use its actual mixed-radix base-B digits.
Choose any set of FULL B-digits; assign zero wave to a possible partial
top digit. For each chosen digit put z_j=u_j mod M, with actual current
gap g_j=H+(c B^j mod H). Choose

    0<=beta_j<=H, gamma_j=2g_j-beta_j.

Thus g_j<gamma_j<=2g_j. The one original affine-periodic source is

    X(i)=i-sum_j gamma_j z_j(i).

Unchosen digits have gamma=beta=0. Execute the actual H anchor and
all actual offset passes in descending j, including unchosen and
partial-top passes. The H anchor is inert. There is no assertion yet
that this source holds the entire earlier production prefix.

## WF2. No inversion crosses a current M-block

Before the j-pass, higher chosen digits have already been changed to
their beta coefficients; lower/current chosen digits retain gamma.
The height has this separable form plus a uniform constant. A positive
unit increment of the encoded higher integer can decrease its height
by at most H: zero or more wrapped digits reset their nonnegative
beta waves and contribute positively, while the final nonwrapped
digit costs at most its beta<=H. This also holds at the cyclic top.

For an arbitrary entry partner ell steps to the right along g_j,
write z=z_j(i), z'=z_j(i+ell*g_j), and

    ell=M d+(z'-z), d=floor((z+ell)/M)>=0.

The number q of base-B carries out of the current digit satisfies
0<=q<=d, because every B-boundary is also an M-boundary. Lower digits
do not change. For d>=1 the exact entry increment therefore satisfies

    X(i+ell*g_j)-X(i)
      >=d M g_j+(g_j-gamma_j)(z'-z)-H q
      >=d M g_j-g_j(M-1)-H d
      >=(d-1)(M-1)H+(g_j-H)>0.                 (WF1)

The middle inequality uses |g_j-gamma_j|<=g_j and |z'-z|<=M-1.
The last displayed lower bound is deliberately weaker than the preceding
one. Thus no actual entry inversion crosses a current M-block, however
many base-B carries or high-coordinate wraps a long partner would have.

For d=0, both partners stay in one M-block with no base-B carry, and

    X(i+ell*g_j)-X(i)=ell*(g_j-gamma_j)<0.

All pairs in that block are inverted. A complete insertion pass hence
reverses each M-block, with no other exchanges. This is an exact sort
of the full physical runners, not an isolated digit model.

An unchosen j-pass is inert by the same argument: its current coefficient
is0 and its higher-field loss is at most H q<=H ell<g_j ell.

## WF3. Exact current-row endpoint and physical price

The reversal sends z to M-1-z, staying in the SAME M-block of the same
base-B digit. It changes no other digit coordinate. Substituting the
true destination i+g_j(M-1-2z) gives the exact output height coefficient

    gamma_j -> beta_j=2g_j-gamma_j,

and adds the uniform constant (g_j-gamma_j)(M-1). Descending induction
through ALL actual row passes proves

    X_after(i)=i+C-sum_j beta_j z_j(i),
    C=sum_chosen_j (g_j-gamma_j)(M-1).          (WF2)

For each chosen digit the genuine number of successful insertion shifts
per original H-period is H(M-1)/2. Thus one whole row has

    W_row=H*(number of chosen digits)*(M-1)/2. (WF3)

All comparisons on an actual long finite restriction agree in the
common bulk after the usual bounded-dependency margin. Original-index
lexicographic ties can be carried once from the original input. The
inequalities inside every chosen runner block and between its blocks
are strict, so tie choices do not change the fold.

## WF4. A real next anchor can be inert without a projection

For H=B^m, m>=2, choose precisely the lower m-1 digits and set beta_j=H/4.
Their source and exact output have physical period

    P=M B^(m-2),

because c is odd and only those coordinate bits are read. For dyadic
R with RM<=B^2, P divides the next actual anchor H/R. Consequently
the NEXT H/R pass on WF2 is literally inert. The large low-subdigit
information survives into the next rotated row without an assumed
period reduction or an unpaid sort.

For a partial top H=b_top B^(m-1), the same lower m-1 selection requires
RM<=b_top B. P86's regime B>=R^2, M<=R satisfies this sufficient
condition. Omitting the top wave does not omit its actual offset pass.

The new unit obeys c_new=c/lambda modulo H/R, so the old coordinate
in the exact output is lambda^{-1}u_new modulo P. Although
lambda== -1 modulo M in P86, the old higher-digit low residues have
triangular phase dependence on lower NEW digits. WF2 does NOT imply
an additive or independent wave tensor in the new frame. Establishing
actual reactivation or washout through that next complete row remains
the substantive whole-history question.

The accompanying fresh checker executes the actual periodic complete
sorts with original-index lexicographic ties, verifies every WF2
endpoint and WF3 price, then follows the same field through the next
real anchor and next rotated row. Its numerical next-row records are
diagnostics, not a regeneration theorem or a whole-word rate.

Fresh completed audit:16 actual affine-periodic prefix histories,
32 exact selected folds,11,136 exact endpoint values,16 inert NEXT
anchors and48 actual next-row passes, paying10,756 next-row shifts per
saved original period. One literal finite N=262,144 original is ranked
once by (raw value,original index), executes both rows and a real dyadic
tail ending in gap1, and finishes sorted. Its21 actual complete passes
pay76,110,162 shifts,81,573,119 comparisons and5,467,449 scans. The
first two rows match the periodic raw values AND carried original IDs
at1,048,576 common-bulk checkpoints. The earlier production prefix is
not claimed held or executed in this WF audit. All checks exit0.

## WF5. Exact old-high factorization through the next rotated row

Even though the next frame is triangular, one exact conditional structure
survives. Let u be the OLD coordinate c^{-1}i modulo the true saved period
P. Before the j-pass of the next descending row, its actual raw height
has the form

    -sum_(old l<=j) beta_l (u_l modM)
       +F_j(floor(u/B^(j+1)))+constant.         (WF4)

Here zero beta includes any old unchosen digits. This is an actual
output statement, not an additive fit in the new frame. Every earlier
new higher gap is physically divisible by B^(j+1), so it fixes all
OLD lower digits too. Normalize each of those runner arrays by its
fixed physical lower offset and fixed lower-wave height. Its full
sorted raw output depends only on the old encoded higher coordinate;
the lower terms cancel in every comparison. Induction over the real
complete sorts gives WF4. Equivalently, the raw sorting operator is
independent of how exact raw ties are subsequently resolved; carrying
original IDs gives the same raw output and remains available in probes.

Consequently the ENTIRE conditional distribution of F_j given any
lower new-coordinate phase is identical: an odd triangular change of
frame takes its old high coordinate through a translated permutation
of the same finite cyclic high orbit. This is stronger than equality
of conditional means, but it does not imply independence between
F_j at the two correlated endpoints of an actual runner edge.

For a current new j-gap, lower OLD digits again cancel. An ell-step
comparison involves the same one-variable residual F_j at two high
coordinates separated by the true carry of
c_old^{-1} ell*g_j. The two endpoint residuals can remain strongly
correlated. No fee lower or upper follows from their identical marginal
distributions alone.

The separate fresh probe
`scratch-agent-oct28-algebra-global-triangular-postrow-probe.py/.json`
tests WF4 exactly through six actual next rows with three saved low-wave
digits, rather than just a pure one-digit wave. It executes24 real
next-row passes/320,985 shifts per saved period and verifies299,008
old-high factorization values, all exit0. It records each ACTUAL high
residual's range and centered second moment, keeping its endpoint
dependence. Those finite values do not establish washout, reactivation,
or a whole-history fee theorem.

## WF6. A complete subsequent-row range release despite the correlations

QF's scalar quantile bound and isotonicity give a rigorous next-row
range bound without assuming that the actual high residual has periodM.
At a selected full digit j use WF4 and write its true old-high range
as D_j=max F_j-min F_j. Remove F_j temporarily only in an analytical
comparison array, retaining the exact current wave, lower waves and
physical affine slope. Along the actual new g_j-runner this comparison
array's height has periodM: lower old digits are fixed, and the old
current low subdigit advances by the actual odd increment omega moduloM.
This is the profile -beta_j*((omega*k+phi)modM), with the real omega
and phase. QF1--4 therefore apply; no omega=1 resonance is assumed.
The bound is GLOBAL across all physical runners: because omega is a
unit moduloM, changing phi gives a cyclic translation in runner index
of one fixed phase profile. Actual zero-flux sorting commutes with
that translation, so its output HEIGHT profiles are cyclic translates
with the SAME preserved mean. Their maxima and minima are identical;
there is no independently chosen sorted-index shift for each phase.
Untouched lower-wave constants are subtracted from both comparison
arrays before taking that common global range.

The actual array lies pointwise between this comparison array plus
min F_j and the same array plus max F_j. Complete raw sorting is
isotone and translation covariant. Its actual output consequently lies
between the corresponding scalar-sorted arrays with the SAME constants.
After removing untouched lower waves, the next true residual satisfies

    D_(j-1)<=D_j+g_j(M-1).                     (WF5)

The actual F_j remains correlated at its endpoints; the proof uses a
pointwise sandwich, not independent residuals or a scalar replacement
of the executed array. For an unchosen digit the comparison profile is
constant, so its real pass cannot increase the residual range.
Such an unchosen pass may change the true F_j; it is not assumed inert
once higher residuals have become nonconstant.

Starting with D=0 above the highest saved wave and summing through ALL
real subsequent-row passes yields the complete endpoint theorem

    range(height_after_next_row)
       <=(M-1)sum_(chosen j)g_j
       <2H_next*q*(M-1),                       (WF6)

where q is the number of saved chosen digits and H_next=H/R. The
literally inert intervening anchor was already proved in WF4. For
every saved digit its individual period M B^j divides P and hence
H_next, so B^j<H_next and its requested next-row pass really exists.
There is no selected wave silently omitted above the next table.
For
uniform beta_j=H/4, the exact entry range at that next row is
(H/4)q(M-1), so WF6 is a genuine contraction of range by at least R/8
when R>8. It holds for any allowed odd frames and actual phases.

More generally any nonnegative beta_j gives the same absolute WF6
bound. A wave can resonate and shrink much further, as QF5--6 show;
no residual amplitude lower bound is asserted. The next output may be
nonadditive even in the old frame, and WF6 cannot be iterated across
another rotated row by reinstalling its initial tensor. Thus this is
one actual subsequent-row release theorem, not a perpetual washout or
regeneration law.

Mean height is preserved. If the full-prefix envelope patch has mean
defect E/P and stays pointwise below the baseline through these same
sorts, its final height is bounded above by the baseline maximum and
has total deficit E. For any eta>0, all but E/eta saved original phases
have final height within eta below the baseline; this is a quantile
transfer of WF6, not an unproved uniform bound on the patched range.

The same proof covers arbitrary additive low-M profiles f_j(z_j),
with either sign and any initial amplitude, whenever their common
physical period divides the real next anchor. Replace the current
pure wave by f_j((omega*k+phi)modM); QF's phase-independent global
output range remains at most g_j(M-1). The true high field still
uses the identical pointwise sandwich. This gives WF6 for that one
whole subsequent row without retaining separability in its output.

In particular, apply that general theorem to the POSITIVE SD baseline
at the START of its CURRENT H-row, when it really is separable. Its
true endpoint height range is<2H*m*(M-1), compared with its original
range(RH/4)*m*(M-1) for a full top radix. This is a factor R/8 release
across that actual current row. Its endpoint is generally nonadditive,
so the theorem cannot then be applied to the next H/R-row by reusing
the original SD tensor. WF is different precisely because WF3 proves
that its first real row retains the required separable endpoint.

## WF7. Same-source complete histories reject a free iteration

The new `scratch-agent-oct28-algebra-global-wave-full-history-probe.py`
follows ONE original WF source through its initial exact fold and EVERY
later physical-R stage, retaining the complete nonadditive field and
all original-ID offsets. Every anchor executes, every unit is updated
at its real physical modulus, and a final REAL gap1 executes. No field
is refit, period-reset, or independently selected at a later stage.

The exact endpoint operator applies QF to the TRUE saved period
P/gcd(P,g) on each physical runner. It works for arbitrary actual
profiles, rather than assuming a conditional subdigit periodM. Its
inversion fee is exact as well. The helper is
`scratch-agent-oct28-algebra-global-periodic-quantile-operator.py`,
crosschecked against the independent full inversion-destination operator
on200 complete passes/4,960 raw values, original IDs and move fees.

There are six completed bounded histories, with56 real anchors,
142 real offset passes and six real final1 passes. All complete final
raw heights are constant and original IDs remain attached. In one
saved case B128,M8,R8,m4,c1, the actual per-key costs of successive
stages are

    10.5, 4.422, 4.849, 5.814, 7.801,
    10.732, 12.586, 13.408, 9.572, 6.275,

followed by0.332 at final gap1. The exact saved total is
86.29188537597656 shifts per original key. The corresponding height
range divided by the current H starts at5.25, drops to4.144, and then
rises through values near15 before the terminal stages. Other saved
phases change the numerical values but retain substantial later fees.

This is an explicit boundary for a free iteration of WF6: its first
proved range release does not imply permanently decreasing normalized
range or uniformly cheap later rows on that same source. These finite
cases are not the large-R production regime of WP's compatible patch,
nor a whole-word complexity lower. They identify actual later
regeneration of cost in a complete deterministic trajectory, while
leaving its asymptotic size and an all-input upper unresolved.

## WF8. Actual full-prefix patched sources through the same complete future

WP independently completes the true signed-prefix patch:
`scratch-agent-oct28-lower-exact-wave-prefix-patch.md`. Its formal
production theorem uses M=R/256, signed positive/negative shift
separation before a Cauchy--Schwarz carry-moment bound, and gives
E<=H^2 M/1024. It keeps the WF exact baseline endpoint and one original
prefix-compatible Y<=X with the SAME conserved E through every later
real sort. The large-parameter theorem is not inferred from small cases.

The new `scratch-agent-oct28-algebra-global-patched-wave-full-history-probe.py`
reuses WP's FOUR small nonzero-patch examples and follows each same
Y/X pair through the COMPLETE subsequent rotating stages and real gap1.
It first actually executes all53 prior passes on Y and verifies they
are inert; the baseline X is only an analytical comparator at the
current checkpoint and is not claimed prefix-compatible. Its69
subsequent coupled real passes verify32,512 pointwise ordered values,
constant E, carried original IDs, final gap1 order, and69 robust-margin
transfer bounds. The baseline pays12,560 shifts per saved periods and
the genuine patched sources pay20,436. All checks exit0.

The actual patched fee need not be below the baseline fee. For the
saved H1024,B32,R4 example, the baseline costs7.65625 shifts per key
through the remaining word, whereas its patched original costs11.75.
The defect mean stays3352.09375, but its range after successive rows is

    [2916,4921], [2937,3872], [3161,3616],
    [3303,3402], [3344,3358], [3348,3356].

The corresponding mean-centered variance drops from98385.1005859375
after the current row to3.3037109375 after final gap1. The constant
vertical mean defect can therefore substantially overstate the ongoing
comparison perturbation, despite being indispensable for the original
one-sided coupling.

Root's centered convex-defect theorem in
`scratch-root-oct28-centered-defect-history-transfer.md` formalizes
the improvement:
common complete sorting contracts sum phi(e_i-c) for any convex phi
and FIXED c, where e_i=X_i-Y_i. The mean is conserved, so choosing c
equal to that common mean is allowed. For selected baseline entry
inversions of raw margin tau, an edge can be lost only if
e_left-e_right>=tau. If U bounds selected TOTAL degree, the bound is

    W_Y>=A_tau-U*sum_i|e_i-c|/tau.             (WF7)

There is no factor2: sum of endpoint absolute deviations is charged
once to each incident selected edge and each vertex has degree<=U.
This statement and its general proof are credited to root's centered
defect note, rather than claimed as a new empirical decay theorem.
The present probe adds69 exact mean-centered L1 and squared-defect
contraction checks and69 exact WF7 checks, all passing. Its actual
selected outgoing/incoming maxima and robust counts are saved perpass.

For a true profile periodQ on one physical runner, raw entries x_u and
L=gQ, the selected robust outgoing count at u is computed exactly as

    sum_v max(0, floor((x_u-x_v-tau)/L)
                    -1_(v<=u)+1).            (WF8)

This counts every actual future entry inversion with raw margin at
least tau; it never adds an independent runner state. The fast quotient
sweep was crosschecked on400 direct robust inversion counts in the
same200-profile endpoint audit. The whole-history probe uses tau=g
and retains the exact chronological sum of max outgoing degree/tau.
Centering contracts but has no established uniform decay rate here.
Neither that contraction nor these finite histories transfers a
large-production lower through an arbitrarily long shrinking-scale
suffix without paying its displayed normalized defect terms.

The same four unchanged histories now also instantiate root's CD4--6
ONCE-original-quantile bridge. Compute the original Y key ranks once
using QF's complete gap1 order statistics, and assign those keys the
baseline X multiset, obtaining Z. This is an analytical original-value
assignment, never a reset at an intermediate state. All53 actual prior
Z passes are inert. At each of the SAME69 future passes, Z has exactly
Y's move fee AND its carried-original-ID trajectory. The initial
quadratic X/Z bank is at most four times the centered raw X/Y bank.

Over21,380 actual discordant runner entry pairs,69 exact checks also
verify the weighted DROP bound

    V_XZ(before)-V_XZ(after)
       >=2 sum_discordant_pairs |X_i-X_j|,

and therefore at least2g times the robust selected loss at tau=g.
The spaced original baseline supplies s=1 in root's CD7--12. This
confirms that the weighted-drop interface follows the genuine one
patched source through the complete unchanged suffix; it is not just
a level inequality between independently selected checkpoints. The
bank can still be asymptotically too large, as root's note states.
