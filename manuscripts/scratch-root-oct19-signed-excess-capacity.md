# Exact signed-excess threshold representation; no linear excess cap yet

SUPERSEDED LATER ON 2026-10-19: the missing fixed-r linear capacity is
now proved DIRECTLY in scratch-root-oct19-finite-middle-excess-linear-bank.md
by pair-dependent fractional splits avoiding the r middle sites and
r+1 globally fresh split routes per large F lag. The conservative bound
below is retained as the earlier boundary; it is no longer the best
proved static capacity. Wholehistory signed production remains open.

2026-10-19 root ongoing extension of the constant-binary critical bank.
This records a safe conservative bound and a missing capacity estimate
for actual hinge excess, without subtracting two unrelated signed
upper bounds. Actual wholeword
foreign production is not yet paid. No new final asymptotic result,
registration, frozen verifier, or Lean claim.

Use the critical integer-length physical kernel K(h) and A(h) from
scratch-joint-history-oct19-critical-frame-capacity.md. By the constant
binary-bank proof in scratch-root-oct19-binary-constant-critical-bank.md,
for every binary string b,

    V_K(b)=sum_(i<j)K(j-i)1_(b_i=1,b_j=0)<=C.       (EC1)

The constant depends only on fixed beta,eta. We have

    |K(h)|<=C0*A(h),  A(h)<=3*smoothpart(h).         (EC2)

For each ordinary position z in a length-N array,

    sum_(j!=z) A(|j-z|)<=C1 N(1+log(N+1))^2.        (EC3)

Indeed sum_(h<N) A(h)=sum_(d smooth,d<N) d*floor((N-1)/d)
is at most N times the O(log²N) number of smooth d. EC3 accounts for
both sides of z. This elementary estimate is intentionally conservative.

## Exact two-threshold excess representation

For a rank permutation x and any integer r>=0,

    (x_i-x_j-r)_+
      =sum_(tau=0)^(N-r-2)
           1_(x_i>tau+r) 1_(x_j<=tau).              (EC4)

At a given tau, classify keys as HIGH if x>tau+r, LOW if x<=tau,
and MIDDLE otherwise. There are exactly r middle keys, except empty
threshold ranges where the whole expression is zero.

For each such ternary string, assign every MIDDLE site the binary
value0, retaining HIGH=1 and LOW=0. Its HIGH-to-LOW signed inversion
sum differs from V_K of that binary completion only in pairs incident
to the r MIDDLE sites. Therefore EC1-EC3 give

    V_(HIGH,LOW)<=C+C2*r*N(1+log(N+1))².            (EC5)

This is a safe upper bound; it does not claim a constant independent
of the number or placement of middle keys. Summing EC5 would give a
quadratic bound for fixed r and is NOT the intended improved result.

The reason for retaining this exact representation is to expose the
remaining missing estimate precisely. A useful extension of EC1 would
need a ternary HIGH-to-LOW bound uniform in ambient length for r fixed,
or a single aggregate over the actual r-middle threshold windows whose
incident-pair error cancels. Neither is proved here. The two separate
facts signed-span bank<=CN and signed-count bank<=CN cannot be
subtracted to conclude signed-excess bank<=CN: their lower bounds are
unavailable. No such conclusion is licensed by this note.

Thus despite its filename, the current proved capacity for signed
excess is ONLY the conservative EC5/threshold bound. EC4 is exact and
useful for subsequent same-input analysis. The next research step is
to exploit the fixed global-rank middle population and the actual
physical negative reserve, rather than independently taking absolute
incident-pair error. Main research continues ACTIVE.
