# All-parameter bounds for the interleaved positive-parent witness

Date: 2026-10-27. This analyzes the particular witness recurrence requested
by root, independently of root's stronger exact-Apéry program. A negative
conclusion about this witness is not a lower bound on that actual program.

## IW1. The actual positive-parent witness

Let H=2^h, p=2^t-3, and c_j=(-p)^(-j) modulo H. The requested gap in row j
and valuation v has residue c_j 2^v modulo H. Let g_(j,v) be the smallest
positive integer of that residue that is at least

    max(g_(j,v+1)/2, [g_(j-1,v)+g_(j,v+t)]/3).

Out-of-range higher indices use the formal value 0, whose residue is 0;
the required remaining multiple of H is held. Then 2g has the current
higher parent plus a nonnegative H multiple, and 3g has the previous
same-valuation parent plus the current v+t parent and a nonnegative H
multiple. These are actual matching passes. Choosing the prescribed
residue rounds upward by less than H.

Initially g_(0,v)=2^v(H+1) is genuinely held in Fix(H,H+1). It is not
treated as the near-H unit gap. Normalize x=g/H. Without rounding the
recurrence is

    x_(j,v)=max(x_(j,v+1)/2,
                [x_(j-1,v)+x_(j,v+t)]/3).              (IW1)

For the actual upward-rounded witness, the right side changes by a
nonnegative amount less than 1.

## IW2. A paid high-valuation boundary

Choose k high unit seeds as in GC4 and put b=h-k-1. Their exact normalized
Apéry table is a_(d s)=H popcount(s)+d s, d=2^(h-k), so every requested
residue of valuation v>b already has a held representative below
(k+1)H. No matching pass is necessary there. The cost of acquiring this
boundary is O(n k h), not zero.

For the recurrence below, replace any such high index by a fixed valid
representative bounded by k+1. Out-of-range indices are still zero.
The actual exact-Apéry program may choose still smaller representatives.

## IW3. A family of global supersolutions

Set A=k+3. For any rho with 1<=rho<=2 and rho^t<3, put

    lambda=1/(3-rho^t),
    Y_(j,v)=2(2/rho)^b rho^v lambda^j.

Then the rounded witness satisfies, for every j>=0 and 0<=v<=b,

    x_(j,v) <= A+Y_(j,v).                            (IW2)

Proof: the initial value 2^v(1+1/H) is at most Y_(0,v), since v<=b and
rho<=2. High-boundary values are at most A. Induct first on j and then
in descending v. The first recurrence branch is at most

    A/2 + Y_(j,v) rho/2 <= A/2+Y_(j,v).

The second is at most

    2A/3 + Y_(j,v)[lambda^(-1)+rho^t]/3
             =2A/3+Y_(j,v).

Adding the rounding error <1 fits under A because A>=3. This proves
IW2 even when one or both higher parents are boundary representatives.

The particularly simple rho=1 specialization is

    x_(j,v) <= k+3+2^(b+1-j).                        (IW3)

An explicit spatially sharper choice is obtained by minimizing in rho.
Write delta=b-v, z=rho^t. The nonconstant term in log Y is

    -(delta/t) log z - j log(3-z).

Its minimum on 1<=z<=2^t, z<3 is attained at

    z=max(1, 3 delta/(delta+jt)),

with z=1 when delta=j=0 and endpoint clipping if needed. For t>=2 the displayed value is
already below min(3,2^t). This gives a closed-form propagation envelope,
not merely a finite fitted exponent.

## IW4. What this witness can and cannot prove

The rounded witness also has

    x_(j,b) >= x_(j-1,b)/3 >= 2^b/3^j.              (IW4)

This is immediate from its old same-valuation term. Thus if k=o(h) and
j=o(h), its single first-unpreseeded valuation still has a physical gap

    g_(j,b) >= H 2^(h-k-1)/3^j = H^(2-o(1)).

Its direct dyadic basis variance contains (g_(j,b)^2-4^b)/4, so its
associated standard-deviation certificate is H^(2-o(1)) as well. Taking
t of order log h and only j of order h/log h therefore cannot prove a
fixed exponent a<sqrt(2) by this particular basis witness.

More quantitatively, to force every witness gap below H^a up to
polynomial factors, IW4 requires

    k+j log_2(3) >= (2-a)h-O(log h).

Conversely IW3 makes every witness gap O(H poly(h)) after
j>=h-k+O(log h). It gives a genuine full-size constructive acquisition,
but the resulting O(nh^2) pass bill remains the known order. The cheap
high boundary and the simple old-row recurrence alone cannot produce the
requested log-log saving.

This obstruction does not apply when exact positive semigroup closure
replaces the old same-valuation parent by a better multi-root positive
representation. Such a replacement need not satisfy IW4. Root's ongoing
exact-Apéry construction retains that opportunity, so the next task is
to bound its shared positive root representations rather than to treat
IW2 as the final global upper bound.

The companion independent Fraction checker verifies the rho=1 envelope
and the old-row lower term in 435 parameter cases, h=3..20, with 85,600
state inequalities. It uses adversarial rounding error exactly 1, which
dominates the genuine <1 error. This is an exact rational recurrence
check, explicitly not an actual-input insertion audit or an asymptotic
proof by finite fit; the induction above supplies the all-size proof.
