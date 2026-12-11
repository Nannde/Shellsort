# Exact budget limitation for carrying one old endpoint at each valuation

2026-10-27. Requested precision for the normalized-spill observation.
This is ONLY a limitation of a stated positive-parent kernel certificate.
It is not a lower bound for the actual word, successful moves, TOTAL,
minimum ready representatives, or unrestricted schedules. SF/RD remain
positive constructions; their output proof does not price genuine
cross-node sharing for free.

## PB1. The restricted certificate and its exact product inequality

Let G_(j,v)>0 be the endpoint requested in row j at valuation v. Let
G_(0,v)=2^v(H+1), H=2^h, as in the true original entry. Suppose the
particular certificate chosen for that request has an odd parent L_(j,v)
and an assigned full ternary kernel depth d_(j,v), such that

    L_(j,v)<=3^d_(j,v),
    L_(j,v) G_(j,v)>=G_(j-1,v).                       (PB1)

For example the SF/OP explicit odd-parent identity has the old same-v
endpoint as a nonnegative summand; all other old/current donors and
H-multiples are nonnegative. Therefore (PB1) follows. This same
inequality holds if the explicit parent itself is 3^d G. It need not
hold for a different genuine Apéry witness built from other old roots.

For EACH fixed v, multiply (PB1) through the ACTUAL row sequence:

    3^(sum_j d_(j,v)) G_(J,v)>=G_(0,v).               (PB2)

This is an exact integer product inequality, with no ceiling estimate,
phase reset or statistical assumption. Therefore

    sum_j d_(j,v)>=max(0,log_3[G_(0,v)/G_(J,v)]).       (PB3)

The max is valid because depths are nonnegative. Summing it over v is
the necessary cumulative budget of THIS certificate family.

## PB2. A near-H terminal table costs a quadratic certificate-depth sum

If its terminal endpoints all satisfy G_(J,v)<2H, then for v>=1,

    G_(0,v)/G_(J,v)>2^(v-1)(1+1/H).

Consequently their full assigned depth sum A obeys

    A>[(h-1)(h-2)/2]log_3 2
                          +(h-1)log_3(1+1/H).         (PB4)

Equivalently, before converting to logarithms the product of the
corresponding exact integer PB2 inequalities yields

    3^A>2^((h-1)(h-2)/2)(1+1/H)^(h-1).

Thus the unpruned h*sum(row depths) bound cannot be improved to
o(h^2) merely by redistributing same-v old-parent contraction among
rows. Allowing individual node depths, different bases, uneven row
sizes or a different order of such independent contractions does not
avoid their cumulative product.

## PB3. Partial output, polylog clocks and ordinary Gaussian certificates

More generally suppose some fixed 0<=delta<1 and C>=1 give

    G_(J,v)<=C H^(1+delta)   for every v.

Then the restricted depth certificate must pay

    A>=log_3 2 sum_(v=0)^(h-1) (v-delta*h-log_2 C)_+.
                                                               (PB5)

For fixed delta,C this is
[(1-delta)^2/2]log_3 2 * h^2-O(h). The exact finite sum in PB5 is the
authoritative statement; the asymptotic formula only describes it.

If the initial endpoint lower envelope is instead
G_(0,v)>=H*2^(v-kappa), the same proof replaces delta*h+log_2 C by
delta*h+kappa+log_2 C. In particular subtracting only kappa=O(log h)
bits from a common initial clock changes this quadratic certificate
sum by O(h log h), for each fixed delta<1. This assertion assumes that
stated lower envelope; it does not assert it for arbitrary preprocessing.

If output concentration is certified specifically by the terminal DEC
basis and V_DEC<=C H^(2a) with fixed 1<a<2, then
G_(J,v)^2<=4V_DEC+4^v<=4C H^(2a)+H^2. Thus it has the displayed
endpoint cap with delta=a-1<1 and another fixed constant. PB5 applies
to THAT basis certificate. A different actual-output Gaussian argument,
another retained basis or full Apéry stock is not restricted by this
inference.

## PB4. Exact scope and the constructive escape

The assigned depth d counts the full selected ternary kernel, before
legitimate omissions. Helpers may be genuinely held already and skipped;
then their actual number is smaller than the left side of PB4. A direct
complete g-sort can also replace a kernel at the same endpoint and pay
its actual nonmatching moves. PB4 is not a lower bound on either of
those paid words. In particular it is NOT a lower bound on a dynamic
selector that obtains its odd parent using some entirely different
positive combination of retained roots.

The actual positive route therefore needs to exploit one or more of:
shared already-retained helper orders; an odd-parent representation
that bypasses the old same-v endpoint; or a joint actual direct-pass
move bound with its scans included. These are real cross-node resources.
Neither an independent per-row initial profile nor the single old-term
product estimate pays them. The new SF output contraction leaves those
resources available and proves a strong output whenever their complete
paid acquisition succeeds; their uniform saving is still open.
