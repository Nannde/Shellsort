# The full retained semigroup forces a large binary matching cone

2026-10-19. Live whole-history continuation with actual-history and
transport. The entry matching-cone statements are proved. No MOVE
admission, final lower bound, or improved asymptotic order follows alone.

## HC-S1. Use all retained sums on the SAME ordinary input

At one COMPLETE checkpoint of a length-N ordinary array x, suppose all
positive distances in an additive semigroup S are genuinely held. Include
0 in S. If i<j is inverted, set h=j-i, A=x_i>B=x_j, and define

    L=floor((h-1)/2),       M=|S intersect[0,L]|.

For every s in that SAME retained set of offsets,

    x_(i+s)>=A>B>=x_(j-s),       i+s<j-s.

The left endpoints i+s are distinct and all lie strictly to the left
of ALL right endpoints j-s. Thus these M physical pairs are a genuine
vertex-disjoint matching of binary10 inversions at EVERY numeric cut
B<v<=A. If nu_x(v) is the maximum matching size in the FULL physical
binary inversion graph, then

    nu_x(v)>=M                    for all B<v<=A.        HC-S1

There is no addition of independently attained atom capacities. These
are explicit ordinary positions and values on the same input. Equality
at s0 is allowed in the displayed weak inequalities; A>B is strict.

## HC-S2. Initial consecutive anchors give a quadratic cone in depth

Take the genuinely retained pair q,q+1. For any integer k with0<=k<q,
the values

    a*q+c*(q+1),       a,c>=0, a+c<=k,

are all distinct and are at most k*(q+1). Distinctness follows by writing
the value as t*q+c with0<=c<=t<=k<q. Consequently, if

    k*(q+1) <= floor((h-1)/2),

then the same ordinary inversion satisfies

    nu_x(v)>=(k+1)(k+2)/2.                              HC-S2

One may always choose k=min(q-1,floor((h-1)/(2(q+1)))). In particular
for h comparable with b*q and1<<b<=q, this supplies Omega(b^2) simultaneous
guards, with fixed absolute constants whenever h/(b*q) is bounded below.
For the raised construction at physical depth j, the ORIGINAL physical
q,q+1 remain held throughout all completed passes, even though the
local2^j-runner analysis sees only modulus q/2^j and anchor q+1.
At its long gaps h>=2^j*(q+1)/3, HC-S2 therefore yields a quadratic-in-
2^j global cone (away from fixed small-depth constants), stronger than
using only one local held divisor. This is a cross-packet constraint.

## HC-S3. The checkpoint qualification is essential

For a genuinely matching complete g-pass, every successful physical
g-pair is already inverted at that pass's ENTRY: its two sites undergo
no other swap during the pass. Thus HC-S1--2 apply at this ONE actual
entry to all cuts crossed by that pair.

An arbitrary partial subset of the disjoint swaps need not preserve
every old held distance. Therefore these statements do NOT assert that
the whole old semigroup holds before each individual microexchange,
or that its instantaneous global nu still exceeds the entry cone after
other successful pairs have already been performed. A microstep-level
barcode argument must retain this distinction, use whole-batch accounts,
or separately pay any intervening real rank loss.

The global binary matching rank is nonincreasing under actual inverted
exchanges, but nonincrease is not a lower bound at later microtimes.
Neither a large entry cone nor no copying of inverse edges forces a
strict rank decrease at every successful gate. The remaining task is
to link these shared guards to the actual whole-word rough-key service,
without multiplying a separately maximized node cost by the number of
nodes or resetting the previously paid parent acquisition.

A fresh literal check prepared126 actual ordinary entries by fullq and
q+1 passes, then verified9,354 actual inverse cones and50,929 exact
binary matching cuts, using the physical-cut minimum vertex-cover formula.
This checks the indices and quantified thresholds. The offset injection
above, rather than those finite cases, proves HC-S1--2 for all parameters.
