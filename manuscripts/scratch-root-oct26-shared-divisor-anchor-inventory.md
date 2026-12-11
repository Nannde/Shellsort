# One paid orbit supplies a simultaneous divisor-anchor inventory

2026-10-26, solo continuation. Unregistered, not Lean verified.
This is a uniform shared-acquisition theorem, not a complete sorting
complexity bound. It uses the actual one-state metric of DO1--6.

Fix A>=2, M=2^A-1. Execute T tight sweeps on
X_A={2^j/M:0<=j<A}. DO1 gives a single actual checkpoint with
d(x)<=delta=(2/3)^T for EVERY x in X_A.

For any divisor a|A, a>=2, put m_a=2^a-1. The exact positive identity

    1/m_a = sum_(j=0)^(A/a-1) 2^(aj)/M              SI1

uses already paid orbit points. Multiplying by2^r,0<=r<a, gives
the corresponding identity for EVERY point of the smaller doubling
orbit, without wrapping (aj+r<A). Subadditivity on the SAME current
metric therefore proves simultaneously

    max_(0<=r<a) d(2^r/m_a) <= (A/a)*delta.          SI2

All future valid acquisitions decrease the metric, so the entire
inventory persists throughout any later sequence of block uses.
No fractional cost splitting, independent best state, or stochastic
WORD/INPUT conversion is involved.

Given arbitrary predetermined tolerances epsilon_a>0, choose

    delta <= min_(a requested) (a*epsilon_a/A).

The whole inventory then costs at most

    A*ceil(log_(3/2)(max_a A/(a*epsilon_a)))          SI3

requests (use0sweeps if the logarithm is nonpositive). Positions have
denominators dividing M. Repeated uses at the SAME rational coordinate
do not incur additional acquisition. Block requests themselves still
have their actual BC fee. Refining an existing inventory from delta0
to delta1 requires only the additional sweeps justified by DO1, never
a restart from d0.

## Direct finite q version

For q divisible by M and genuine entryFix(q,q+1), perform DO4's
integer candidate requests. At the actual checkpoint,

    w_(q/m_a)/(q(q+1))
        <= (A/a)*[(2/3)^T+3/(q+1)].                SI4

The analogous inequality holds on the entire smaller orbit. This
follows by summing the ACTUAL finite Apéry inequalities, not by
assuming the continuum word and integer word are identical. All
N-length move/comparison/scan fees are bounded by DO4 with a=A.
Requested tolerances below the displayed rounding floor are not
certified by SI4; one must increase q or prove a sharper integer bound.

## Honest scope of the saving

For equal epsilon, independently constructing each a-orbit has the
available certificate O(sum_requested a * log(1/epsilon)), whereas
SI3 costs O(A[log(1/epsilon)+log A]). This is an improvement of that
ACQUISITION CERTIFICATE when the requested divisor inventory is large.
It is not a lower bound for all independent methods, nor automatically
an improvement of an entire sorting word.

For a geometric nested list a=A,A/2,A/4,..., sum a<2A. Thus the shared
inventory gives no growing saving merely by applying it to ordinary
binary recursion. A proposed global gain must use an architecture
with more genuinely shared requests, without paying for all divisors
as extra useless passes. Also a scaled request1/(P*m_a) is NOT the
same coordinate1/m_a. SI2 cannot be transported to that new coordinate
for free. This scaled-coordinate distinction is critical to BC's
successive block recursion.

The remaining positive problem is to construct blocks whose needed
anchors remain in this paid inventory, or derive a legal additional
composition that shares scaled-coordinate anchors. SI1 alone does
not close that obligation and must not be iterated as if it did.

## Scaled coordinates that really do share the inventory

There is an exact sufficient test for a desired scaled anchor u/D:
if D divides M and0<u<D, write b=u*M/D in binary and let h(b) be
its Hamming weight. Its binary terms are actual members of X_A, so

    d(u/D)<=h(b)*delta,
    d_hat(u/D)<=h(b)*[delta+3/(q+1)].                SI5

This permits scaled-coordinate sharing when P*m divides M; it does
not require P*m itself to be Mersenne. All numerator bits and their
costs are explicitly available before the blocks execute.

For example let A=2^J, and use the integer factors f_j=2^(2^j)+1,
0<=j<J. Their prefixes P_j=product_(i<j)f_i satisfy
P_j=2^(2^j)-1, so each P_j and P_j*f_j divides M=2^A-1. The same
paid orbit therefore supplies anchors at ALL those scaled reciprocal
coordinates. This identity needs no primality assumption on the f_j.
It is a possible legal architecture for sharing; it does not yet
improve the total count, since log M~A and the largest orbit still
has A points. Requiring terminal precision exp(-Theta(A)) and using
the present sweep certificate yields O(A²), not o(A²).

Fresh finite verification used A4,6,8,12 and q=2(2^A-1), four actual
sweeps each. It checked232 simultaneous smaller-orbit identities
and rational/integer bounds, with all final Apéry values independently
recomputed by Dijkstra (largestq8190). No asymptotic inference from
these checks. The all-size proof is the positive identities above.

## Progressive deadlines telescope on the live history

Suppose predetermined blocks are to be executed at stages1..K, and
each stagej requires finitely many rational anchors u/D with D|M,
at tolerances epsilon_(j,u,D). Let b=uM/D and h=popcount(b). Choose
nondecreasing integer deadlines t_j so that

    h*(2/3)^t_j <= epsilon_(j,u,D)

for all demands at stagej; take the running maximum of the least
sufficient integers. Before stagej execute exactly t_j-t_(j-1)
complete X_A sweeps, t_0=0, evaluating every action on the CURRENT
state after all earlier blocks. Then every stage receives its true
required anchors, and the total orbit-request count is at most

    A*t_K, not A*sum_j t_j.                          SI6

Proof: at entry max_X d<1. DO1 multiplies it by at most2/3 on each
sweep. Every intervening legitimate block only decreases every d(x).
Induction at each actual boundary gives max_X d<=(2/3)^t_j;
SI5 supplies the requested anchors. The sweep counts telescope exactly,
without one extra ceiling penalty perstage. Every block's own request
count remains additional and is never included in the savings.

The same statement holds for the direct integer compiler, using
h*((2/3)^t_j+3/(q+1))<=epsilon_(j,u,D). If a demanded tolerance is
at or below the certified rounding floor, this particular bound gives
no finite deadline. q must be chosen beforehand to avoid that case.
No observed ordinary-input statistic controls the schedule: all
deadlines and gap requests derive from finite arithmetic histories.

SI6 is the actual shared-cost statement, not a sum of independent
perblock maxima. A complete architecture must still bound BOTH the
common exponentA (which determinesM) and all block request counts.
For a fixed m repeated through many scales, requiring m^K|2^A-1
can force large A. It is therefore invalid to claim a global loglog
saving from SI6 while omitting that denominator cost.

Reproducible checks are in verify_root_oct26_shared_anchor_inventory.py:
232 smaller-orbit checks,440 general divisor-coordinate checks,
independent finalDijkstra throughq8190, and8exact Fermat-product
families all passed. No registered file or old audit was modified.

The same checker also runs54live orbit inequalities with off-orbit
paid blocks inserted between deadlines1,3,6. Both rational and true
integer states are carried forward, and the request counter is exactly
A*deadline at every checkpoint. All passed; no prefix reset is used.
