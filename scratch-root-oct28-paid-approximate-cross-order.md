# A single coupled reference pays approximate cross-orders through actual discrepancy loss

2026-10-28. Solo continuation of MP's actual donor payer. This reuses
the established adjacent-NUMERIC-label first-collision contraction
(sections307/506 and the paid-cleanup-deferral note). The new part is
its exact application to nonlast insertion work and MP's weighted
donor fee. It does not claim that the initial reference distance is
small or that a new optimal schedule has been constructed.

## AC1. Complete insertion's nonlast work has the same collision support

For a real complete g-pass on an ordinary permutation x, let W_g be
successful moves, I_g the number of outer insertions with at least one
success, and E_g=W_g-I_g the number of NONLAST successes. For each
outer root i, let l_i be the number of earlier keys in its original
g-runner prefix that exceed x_i. Standard insertion gives exactly

    W_g=sum_i l_i,
    I_g=sum_i 1{l_i>0},
    E_g=sum_i (l_i-1)_+.

Consider two original arrays differing only by swapping the adjacent
numeric labels a,a+1. If the two positions belong to different
g-runners, ALL l_i remain identical and the outputs still differ by
that same adjacent-label swap. If they belong to the same runner,
the outputs coincide. In that case, only the later of the two original
positions changes its l_i, by exactly one; every other comparison with
a third value is identical. Increasing that l_i increases W by1,
and increases exactly ONE of I and E by1: I if its old l_i was0,
and E otherwise.

Thus, for any fixed nonnegative real weight d, the actual fee

    J_(g,d)=W_g+2d E_g=(2d+1)W_g-2d I_g

is identical on an uncoalesced adjacent-label edge, and differs by
either1 or2d+1 on a coalesced edge. This statement concerns complete
ordinary insertion, including its nonempty-insertion counts; it does
not identify the intermediate histories of the two arrays.

## AC2. One pair of actual histories, retaining the unspent distance

Let dist(x,y) be the minimum number of adjacent-NUMERIC-label swaps
between ordinary permutations. This is the project's numeric-label
Kendall metric, not a sum of physical key displacements. Put

    K=dist(x,y), K'=dist(F_gx,F_gy).

Along a shortest length-K path, let z edges coalesce under the complete
g-sort. The remaining output path has length K-z, hence K'<=K-z.
Using AC1 on that ONE path proves

    |J_(g,d)(x)-J_(g,d)(y)| <=(2d+1)(K-K').     AC1

Separately |W_x-W_y|, |I_x-I_y| and |E_x-E_y| are each at most K-K'.
The corresponding actual-comparison statement is the already established
first-collision theorem. No distance is reinitialized after the pass.

Now fix ONE numeric word g_1,...,g_T and TWO original ordinary inputs
x_0,y_0. Execute that word on both, obtaining x_t,y_t. Define
K_t=dist(x_t,y_t). Choose d_t>=0 so that the reference y_(t-1) genuinely
holds at least d_t distinct complementary pairs g_t-r,g_t+r at that
entry. In particular d_t=0 is always allowed. The numbers may be chosen
from known retained orders; once chosen, the SAME d_t is used in both
fee expressions. MP's actual exact-held theorem gives

    J_(g_t,d_t)(y_(t-1)) <= Inv(y_(t-1))-Inv(y_t).

Sum AC1 and this inequality through the SAME complete histories:

    sum_t [(2d_t+1)W_t(x)-2d_t I_t(x)]
      <=Inv(y_0)-Inv(y_T)
        +sum_t (2d_t+1)(K_(t-1)-K_t).          AC2

Every term on the right is a real initial/final quantity or an actual
nonnegative distance decrease. This is a whole-word correction, not
one unrelated repaired input per pass. Passes without useful reference
orders can remain with d_t=0; their actual moves are not omitted.

Ordinary inversion count is1-Lipschitz for this metric. Substituting
Inv(y_0)-Inv(y_T)<=Inv(x_0)-Inv(x_T)+K_0+K_T and telescoping the unit
distance coefficients gives a convenient target-only form:

    sum_t [(2d_t+1)W_t(x)-2d_t I_t(x)]
      <=Inv(x_0)-Inv(x_T)+2K_0
          +2sum_t d_t(K_(t-1)-K_t).            AC3

The original AC2 is often sharper, especially when its reference
inversion drop is known exactly. If d_t<=d_max, the extra term in AC3
is at most2K_0+2d_max(K_0-K_T). Unspent K_T has not been silently spent
again. For a complete sorting word both histories end at identity,
so K_T=0, but K_0 remains a genuine initial cost.

All failed comparisons and scans remain those of the actual x history:
C_t<=W_t+(N-g_t)_+ and the scan sum is deterministic. AC2--3 do not
assert that a weighted move sum alone supplies a useful TOTAL bound;
the actual d_t profile, I_t and scan count still need to be controlled.

## AC3. How a reference may be obtained, and what is actually paid

For example choose two desired orders a,b and define analytically
y_0=F_b F_a x_0. Order preservation makes y_0 genuinely a,b-sorted.
This is ONE reference for the entire subsequent word. It is not an
executed substitution of x_0, and its cost cannot be declared zero.

Let S_d(x)=sum_(k>=1)sum_i(x_i-x_(i+kd))_+ be the full d-runner
positive-span inventory. Each original inverted named pair in a real
d-pass crosses exactly once, so S_d(x) is its total exchanged numeric
span. A physical swap of labels differing by delta can be implemented
by2delta-1 adjacent numeric swaps. Consequently the actual repair path
gives the legitimate initial-distance bound

    K_0 <=2S_a(x_0)+2S_b(F_a x_0)
                  -W_a(x_0)-W_b(F_a x_0)
         <=2[S_a(x_0)+S_b(x_0)].              AC4

The last step uses the already established universal fixed-lag span
contraction, summed over all b-multiples. This is an INITIAL stock
payment, not its net drop during a later target pass. It remains valid
on MP13's example where both later runner-stock drops vanish. The
stock can be very large; no near-linear guarantee is inferred from AC4.

If a repair is actually executed as part of a proposed schedule, its
ordinary moves/comparisons/scans must instead be included in that
schedule's real prefix. Either interpretation must be fixed explicitly.
Changing reference later requires bounding its new distance and paying
that change; AC2 licenses no free projection or new origin at a band.

The result is a rigorous approximate-cross-order interface with one
shared actual discrepancy budget. The unrestricted all-schedules
matching problem remains OPEN. A useful global construction must still
provide an inexpensive initial reference or a separately paid reference
change, together with a useful complementary-count profile.

## AC4. The initial reference cannot always be close, even when 2g is held

The interface permits an exact lower bound on the distance to ANY
admissible reference, not just the particular two-pass repair in AC3.
For a single target pass choose d=1 and suppose y holds both g-1 and
g+1. Write

    A(x)=3W_g(x)-2I_g(x)-[Inv(x)-Inv(F_gx)].

The single-pass form of AC3 proves

    A(x)<=2K+2(K-K')<=4K,
    K=dist(x,y), K'=dist(F_gx,F_gy).            AC5

There is a sharper SINGLE-pass form. For fixed d>=1 define
A_d(x)=W_g+2dE_g-Inv(x)+Inv(F_gx). Along a coalesced adjacent-label
edge, the change in W equals the change in the entry inversion count;
the outputs agree, so those terms cancel and |Delta A_d|<=2d. Along
an uncoalesced edge, W and E agree, while the entry and exit inversion
differences each have magnitude1; hence |Delta A_d|<=2. The same
shortest-path argument as AC2 therefore gives

    |A_d(x)-A_d(y)|<=2K+2(d-1)(K-K').          AC5b

In particular, for d=1 and y holding the cross-orders,
A(x)<=2K. Thus EVERY such y has dist(x,y)>=max(0,A(x))/2. This
statement does not choose y from a particular repair algorithm or
assume its rank allocation resembles x. Summing this SINGLE-pass
bound independently would recharge K at every checkpoint; AC2 remains
the separate whole-word theorem with one consumed-distance account.

Apply it to MP11's ordinary family of lengthN=g(2m+1), for any fixed
g>=3. That source genuinely holds2g and has

    W_g=m(m+1)/2, I_g=m, Delta Inv=W_g.

Hence A(x)=m(m-1) and

    min_(y holds g-1 and g+1) dist(x,y)
        >=m(m-1)/2=Omega_g(N^2).               AC6

The class is nonempty (the identity is admissible), so this is a real
distance obstruction rather than absent references. It excludes a
universal near-linear Kendall repair from the entire2g-sorted class
to the desired cross-orders. It does not exclude smaller distances
on a more restricted image obtained by an actually paid prefix, nor
another distance or a direct joint-tail account. Thus the positive
AC2 interface and its actual initial-cost requirement are consistent;
the initial cost cannot be erased merely because the later discrepancy
decreases honestly.

## AC5. Exact checks and current boundary

Fresh `verify_root_oct28_paid_approximate_cross_order.py/.json` checks
236,008 adjacent-label/pass cases throughN7, including66,462 genuinely
coalesced pairs and32,056 cases where the nonlast fee changes. It checks
the separate W/I/E changes, J's weighted bound and AC5b's sharper
single-pass residual bound, not merely endpoint
sorting or an expanded comparator network.

It also executes122 paired complete ordinary histories with1,329 common
passes, including repeated/nonmonotone/vacuous requests and final1. Each
history defines its analytical reference ONCE, retains all intermediate
distances, derives each d_t from that reference's truly acquired
semigroup, and checks AC2 and AC3 at EVERY checkpoint. The analytical
repair's actual fees and its AC4 distance bound are recorded separately;
they are not mistaken for passes executed on the target. All checks
finish with exit0.

For MP9's seven-key counter, analytical repair(2,4) has K_0=7. The
target word(3,5,3,1) has distances7,4,4,4,0, so the unchanged middle
distance is not charged again. The weighted actual left side is9,
the AC2 bound17, and the actual target costs7 moves,21 comparisons,
16 scans. For MP13's eighteen-key source repaired by(3,5), K_0=47;
the word(4,7,2,4,1) has distances47,44,26,14,14,0 and actual target
costs24 moves,91 comparisons,72 scans. Its AC2 bound is206 for weighted
left side26. These values validate the bookkeeping and also illustrate
that a correct bound need not be sharp enough for the desired rate.

AC6 follows analytically from AC5 and MP11's exact family, not from
minimizing over a finite sample of references. No new optimal Shellsort
rate or full-prefix near-linear reference theorem is claimed.
