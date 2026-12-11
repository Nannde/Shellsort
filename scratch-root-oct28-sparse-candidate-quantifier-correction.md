# Mandatory correction: every recent logarithmic-pass candidate is excluded from polylog worst-case optimality

2026-10-28. Application of a CLASSICAL theorem already audited in this
workspace on October10. This is a correction to recent research direction
and quantifier summaries, not a new lower-bound theorem or completion of
the main goal. No frozen source or registered audit is modified.

Primary source checked again: Bjorn Poonen, The Worst Case in Shellsort
and Related Algorithms, author manuscript dated October11,1992, published
J. Algorithms15(1993),101--124:
https://math.mit.edu/~poonen/papers/shell.pdf
Section2 explicitly permits arbitrary increment order, repetitions and
N-dependent words chosen before the input. Section10 Theorem3 is the
pass-count lower; Theorem4 is the unrestricted comparison lower.
The prior project audit is scratch-agent-poonen-universal-lower-audit-61.md.

## QC1. What the classical theorem already says

Let m count scheduled increments below N/2. For sufficiently large N,
Theorem3 supplies a worst-input comparison lower

    max_x C_w(x)>=N^(1+1/(432 sqrt(m))).             (QC1)

Replacing m by the total number p of passes weakens this to a valid
lower. This formulation requires no claim that each gap pays Omega(N)
scans: large gaps can have short runners. Standard complete insertion
on distinct ranks is within the theorem's model. The prior audit also
explains stable initial tie-breaking of the source while preserving
every required held order and strict inversion.

For the exact standard successful-shift count W and scan bill
B(w)=sum_g(N-g)_+, the same-input comparison transfer is

    W_w(x)<=C_w(x)<=W_w(x)+B(w)<=W_w(x)+Np.          (QC2)

Thus the SAME comparison witness gives

    max_x W_w(x)>=N^(1+1/(432 sqrt(p)))-Np.           (QC3)

For any fixed A and p<=A lnN, put gamma=1/(432sqrt A)>0. Eventually
exp(gamma sqrt(lnN))>=2A lnN. Equations QC1--3 therefore yield, UNIFORMLY
over EVERY such word,

    max_x W_w(x)>= (N/2)exp(gamma sqrt(lnN)).         (QC4)

This exceeds N(logN)^c for every fixed c. It is a successful-move lower
in this short-pass regime, not an inference from scans alone. The direct
constructive branch of Poonen's proof provides an even stronger route;
the conservative subtraction QC3 already suffices for these candidates.

## QC2. Apply it to all of the recent supports, including their MINIMUM

SN has at most2^17 bitlength(N) high passes plus final1. PN and every
translated-gcd modification have at most twice that many, since the
calendar is unchanged or decreases faster. In particular all have

    p<=2^18 bitlength(N)+1<=2^20 lnN, N>=2.          (QC5)

The final inequality follows from bitlength(N)<=2log2 N for N>=2;
the loose constant also absorbs final1. Filters only remove candidate
gaps. They do not increase the calendar's number of passes. Switching
filters off below a growing cutoff likewise leaves QC5 unchanged.

Use A=2^20 and gamma=1/442368 in QC4. Let F_N be ANY of these supports,
or ANY nonempty subfamily selected from one of them by an offline rule.
Then for all sufficiently large N,

    min_(w in F_N) max_x W_w(x)
       >=(N/2)exp(sqrt(lnN)/442368).                 (QC6)

The same lower holds for worst C and TOTAL. Consequently NONE of their
deterministic members can have worst O(Nlog^c N) for any fixed c,
regardless of how cleverly the offline word is selected.

This applies to:
* strict narrow average family and its mean/energy minimizing words;
* paired narrow support;
* the single-gcd filtered paired support;
* every fixed finite translated-gcd support;
* the growing-set two-regime support, with arbitrary prescribed S_N.

The recent explicit resonant witnesses still prove their stated stronger
MAXIMUM-over-support lower bounds, sometimes Theta(N^1.5). Those findings
are correct but were NOT necessary to rule out these supports as a route
to improved deterministic worst-case optimality. Continuing to patch
their bad support events cannot overcome the pass-count obstruction.

## QC3. The exact correction to earlier prose

The statements that a support-maximum witness does not bound EVERY word
remain logically correct about that witness alone. However, phrasing the
minimum-over-support as a plausible escape to a near-optimal worst bound
omitted the already available classical constraint QC6. Such an escape
to any fixed polylogarithmic worst cost is ruled out.

The precise optimal worst asymptotic WITHIN these supports is not known
from QC6: the lower Nexp(csqrt(logN)) and upper O(N^1.5) do not match.
But resolving that internal gap cannot improve Pratt's O(Nlog²N) upper,
because even the lower QC6 is eventually larger. It should not be pursued
as the main deterministic construction lane.

No average result is withdrawn. The quantities

    sup_x E_WORD TOTAL(w,x),
    E_(uniform original INPUT) TOTAL(w_fixed,x),
    max_x TOTAL(w_fixed,x)

have different quantifiers. The first two may be O(NlogN) while EVERY
fixed word in the support has the large worst-case lower QC6. The worst
input may depend on the selected word. There is no contradiction and no
exchange of the maximum with word expectation is justified.

## QC4. A necessary pass budget for the main comparison/TOTAL goal

Suppose a fixed-schedule family claims max C<=A0 N(lnN)^c for fixed
A0>=1,c>0. Taking natural logarithms in QC1 gives the necessary bound

    m >= [lnN/(432(lnA0+c lnlnN))]^2.               (QC7)

Also each such small-gap pass has scans>N/2 and C>=scans on every input,
so the same hypothesized upper requires

    m<=2A0(lnN)^c.                                  (QC8)

In particular any competitive polylogarithmic worst-case construction
must have Omega((logN/loglogN)^2) small-gap passes, not just O(logN).
An O(Nlog²N) comparison candidate has a viable count window only between
that necessary scale and O(log²N). This is a necessary condition, not
proof of a construction or matching optimality.

For successful moves with UNRESTRICTED pass count, do not use scans as
a move lower or subtract an uncontrolled Np in QC3. Dense schedules can
have expensive scans yet few successful shifts. That branch of the main
objective remains separate and unresolved.

## QC5. Required change in next actions

The recent sparse laws remain valid average-case artifacts and examples
of the randomized/deterministic quantifier gap. Further fixed-offset
filters are not an eligible main worst-case construction while QC5 holds.
The main positive lane must change the executed schedule's pass budget,
for example by an actually paid dense acquisition, and then control its
joint original-input moves/comparisons rather than only its scan count.
The all-word move-normal-form reduction and weighted-ray compiler remain
possible interfaces, with their stated scan and certificate limitations.

This correction is evidenced by the primary theorem, the already existing
scope audit, the proved calendar count and the exact pointwise transfer.
A small finite sorting experiment cannot verify an asymptotic theorem,
and no redundant numerical test is offered as its proof. Main status is
ACTIVE and unresolved; no matching all-schedule conclusion is claimed.
