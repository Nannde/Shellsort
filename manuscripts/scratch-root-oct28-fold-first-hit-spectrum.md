# Exact first-over-budget spectrum, including oversized leading gaps

2026-10-28. All-size identity for the existing exact two-sorted action
model. This closes the local algebraic description of q>M but does not
bound the global optimum R(K) or settle unrestricted Shellsort complexity.

## FH1. A leading fold's first bad start is an explicit affine function

For a fixed decreasing odd word ending1, let

    b_K(w)=min{e>=1:A_w(e)>K}, K>=0.

It exists, since the leading quotient tends to infinity with e. For the
base word(1), b_K=K+1. For w=(q,u), q=2r+1>1, define

    H=max_(0<=e<=r) A_u(e),
    z=max{e<=r:A_u(e)=H}.                              (FH1)

Thus z is the LAST occurrence of the central maximum, not its first.
Then the exact formula is

    b_K((q,u)) = b_K(u),                  if K<H,
               (K-H+1)q-z,              if K>=H.       (FH2)

Proof: if K<H the suffix already exceeds K inside[0,r], where the new
gap is inert; the first such point is unchanged. If K>=H the central
interval is good. On the next centered cell with quotient d>=1,

    e=dq+t, -r<=t<=r,
    A_(q,u)(e)=d+A_u(|t|).

All cells with d<=K-H are entirely good. In cell d=K-H+1 the threshold
on the suffix is H-1, so the first bad point occurs at the first central
MAXIMUM encountered while t increases from-r to r. Its location is
t=-z, proving FH2. No assumption on the relation between q and a separate
test radius M is needed. Unit slope implies A_w(b_K)=K+1 exactly.

For fixed w, once K reaches H at its largest gap, b_K is affine with
slope q. Lower budgets recursively use the shorter suffix. Thus the
whole budget-to-first-hit function is a finite piecewise-affine function
with integer breakpoints computable from the suffix central maxima and
their LAST locations. The function need not be convex.

For example w=(11,3,1) has

    b_0,...,b_5 = 1,2,5,6,17,28.

Its consecutive differences1,3,1,11,11 are not nondecreasing. Convexity
cannot be used to extrapolate the high-budget affine branch downward.

## FH2. Oversized gaps cannot be locally discarded

At M=8, suffix u=(5,1) has the action profile on0,...,8

    (0,1,2,3,2,1,2,3,4).

Prepending q=13>M changes it to

    (0,1,2,3,2,1,2,3,2),

reducing the maximum action from4 to3. The only smaller legal odd
prepend that preserves this suffix and has q<=M is7; its profile is

    (0,1,2,3,4,3,2,1,2),

still with maximum4. Therefore the rule 'delete every q>M or replace it
with one smaller prepend while keeping the same suffix' is false.
The globally different word(9,3,1) also attains cap3; this example does
not prove that oversized gaps are indispensable for the optimized radius.

For q>M the correct direct condition is

    A_u(e)<=K on[0,r],
    A_u(e)<=K-1 on[q-M,r].                            (FH3)

Both intervals are integer intervals; M<q<=2M-1 gives q-M<=r<M.
The second is the SAME suffix's reflected upper-window obligation.
It cannot be replaced by a fresh suffix optimized only on that window.
FH2 packages this overlap and the last central peak exactly.

## FH3. Action radius remains distinct from actual worst moves

At N=16, the existing exact actual-input formula gives worst moves21
for BOTH(5,1) and(13,5,1), despite their different maximum edge actions
on0,...,8. Their common worst template uses j=3; the improved uppermost
action does not control that template. Word(7,5,1) has worst26, while
(9,3,1) has worst18. These are stated word costs, not optimized N16
merger values. They emphasize why a capacity improvement must still be
transferred through the whole sum-plus-occupation objective.

The verified R(1..5)=1,4,13,40,121 remains compatible with an exponential
all-K capacity, but FH2 alone does not prove it. A uniform bound must
control the joint possibilities for(r,H,z) over the SAME suffix, including
cases where a long low-cost interval follows its last central maximum.
The previous false per-word recurrence and the nonconvex example above
exclude two tempting one-statistic replacements for that obligation.

## FH4. Reproducibility and scope

`verify_root_oct28_fold_first_hit_formula.py` implements FH2 separately
from the feasibility search, then checks5120 word/budget pairs against
direct evaluation of EVERY start through the claimed first bad point.
It also checks the oversized-gap counterexample, nonconvex spectrum,
and the exact original-input word-cost examples. Its output is PASS.
The proof of FH2 is analytic for every finite word and budget; the finite
audit is only an implementation check. No optimized asymptotic theorem
or completion of the main goal is claimed.
