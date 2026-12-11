# An explicit robust bank supported on three negative rails

2026-10-19. Independent transport continuation, using the two fixed
splits and root's explicit one-middle 5/11 path argument. This is an
effective all-size signed capacity and exact actual-history ledger.
Its remaining negative depletion is NOT paid here; no improved final
Shellsort order is asserted. No frozen verifier or registration is used.

Fix any real p>=1. Let S=<2,3>, and write h=s(h)r(h), with s smooth
and gcd(r,6)=1. Define the finite set

    T={2^a 3^b: 0<=a<5, 0<=b<3},
    Bp=sum_(g in T) g^(p+1), Cp=sum_(g in T) g^p,
    c=min(1/(128*32^p),1/(124*Bp)).

The kernel has only three negative rough rails:

    K(g)=c*g^p                         if g is smooth,
    K(h)=-s(h)^p                       if r(h) in {5,11,17},
    K(h)=0                            otherwise.                (TR1)

For one ordinary permutation x of ranks 0,...,N-1, put
I_h=sum_i 1[x_i>x_(i+h)], S_h=sum_i(x_i-x_(i+h))_+, E_h=S_h-I_h.
The robust potential is

    R(x)=sum_(g smooth)c*g^p(S_g+I_g)
                     -sum_(r(h) in {5,11,17})s(h)^p E_h.

Then

    R(x) <= (c*Cp+32*c*Bp) N
                  -(1/2)sum_(three rails)s(h)^p E_h.           (TR2)

In particular R(x)<=C_p N with explicit finite C_p, for all N and all
ordinary inputs. Constants depend on p, and this does not give a
uniform bound if p is allowed to grow without accounting for c,C_p.

## Two alternatives avoid the unique middle numeric key

For a physically inverted parent edge a>b, delta=a-b, and a distinct
intermediate key z, let e1,e2 be the two child rank excesses. Then

    delta+1 <= 4(e1+e2)                                      (TR3)

unless delta=2 and z=b+1. If b<z<a, the sum is delta-2; otherwise an
inverted child has excess at least delta. There is at most one
exceptional physical middle site, because keys are distinct.

For every smooth g outside T choose its axis deterministically:

* If 32 divides g, the alternatives are the splits
  (10g/32,22g/32) and (15g/32,17g/32).
* Otherwise 27 divides g, and the alternatives are
  (5g/27,22g/27) and (10g/27,17g/27).

Both alternatives have integral positive children and different middle
sites, so at least one obeys TR3. All child rough parts belong to
{5,11,17}. Select the first valid alternative for that actual parent.
The selection may depend on its actual key values; the kernel and
word do not. This is a proof assignment on the one original input.

## Exact multiplicity of the received bill

A received negative edge of physical lag r*s determines its possible
positive parent lags from the following table; fractional entries are
used only when integral and satisfying the declared axis condition.

    rough5:   16s, (32/3)s, 27s, (27/2)s
    rough11:  16s, (27/2)s
    rough17:  32s, 27s.

For each displayed parent lag, the fixed child edge can be the left or
right child of at most two physical parent edges in total. Each parent
contributes at most 4c*g^p by TR3. Thus the received coefficient is at
most 8c times the sum of the displayed g^p. There are at most four
entries, all <=32s. Consequently it is <=32c*32^p*s^p<=s^p/4.
This explicitly includes the reuse of the rough5 rail; it is not a
freshness assertion. Positional boundaries only remove assignments.

After routing every positive parent outside T, at least three quarters
of each negative excess coefficient remains:

    R <= c*sum_(g in T)g^p(S_g+I_g)
                       -(3/4)sum_(three rails)s(h)^p E_h.     (TR4)

## A fixed 5/11 path avoids one middle site

Every integer K>=61 has two internally vertex-disjoint directed paths
from 0 to K with steps 5 and 11. If 11 does not divide K, take the
unique 1<=u<=10 with 5u=K mod11 and v=(K-5u)/11>=1. The paths
5^u 11^v and 11^v 5^u have disjoint interiors: an intersection would
require a nonzero multiple of 11 among integers of absolute value<11.
If 11 divides K, then K>=66. Take the all-11 path and
5^10 11^(K/11-5) 5. Every interior vertex of the second path is
nonzero mod11; hence their interiors are disjoint.

Consider any ternary physical string with at most one MIDDLE site.
Let s be its number of HIGH-to-LOW descents after omitting MIDDLE
only when defining the label order, retaining every original position.
Select descent indices 1,32,63,... . For each consecutive selected
pair, take the original interval from the earlier HIGH to the later
LOW. Its length is at least 63, so one of the two paths avoids MIDDLE
and contains a genuine HIGH-to-LOW edge of lag 5 or 11. Successive
intervals can overlap only in the selected descent's endpoint interval,
of length at most 2; therefore they cannot share a lag5 or lag11 edge.
This injects all but one selected descent into distinct negative edges:

    s <=31(D_5^HL+D_11^HL+1).                                 (TR5)

The same argument works without a middle site.

## Paying the finite short positive span

For each actual numeric threshold tau, use the ternary labels HIGH
above tau, LOW below tau, MIDDLE at key tau. Write s_tau for the
preceding descent count. The binary label HIGH above tau, LOW
otherwise has adjacent descent count r_tau<=s_tau+1. For a short
physical lag g, its binary inversion count is <=g*r_tau. Exact coarea
and TR5 therefore give

    sum_(g in T)c*g^p S_g
       <=c*Bp*sum_tau(s_tau+1)
       <=31c*Bp(E_5+E_11)+32c*Bp*N.

Here E_h=sum_tau D_h^HL exactly, and no physical coordinate was
compressed. Since 31c*Bp<=1/4 and s(5)=s(11)=1, this consumes at
most one quarter of those two negative coefficients. The short count
term is <=c*Cp*N. Substitution in TR4 proves TR2, with at least one
half of every rail coefficient still unused.

## Exact whole-word consequence, with its unpaid term retained

For every complete ordinary pass let

    u_(h,t)=drop(S_h+I_h), v_(h,t)=drop(S_h-I_h).

Complete-pass shifted-hinge contraction gives both clocks >=0.
For a matching smooth g-pass (entry holds 2g and 3g), its own clock is
u_(g,t)=sum_(actual successes)(delta+1)>=2W_t. Hence for any ordinary
sorting word whose selected matching passes have smooth gaps, and
nondecreasing analysis prices a_t>=0, whole-time Abel using TR2 gives

    2c sum_selected a_t*g_t^p W_t
      <= C_p*N*a_final
                +sum_t a_t sum_(three rails)s(h)^p v_(h,t).   (TR6)

For numeric-descending smooth support, a rail h=r*d is already held
once both 2d and 3d have been executed, because r is in <2,3>.
Thus its depletion clock can be nonzero only at current gap g>=2d
(including the completing 2d pass). This is a COMPLETE-CHECKPOINT
statement; no restriction on insertion microstates is asserted.

At prices g^-p the own span bill can already be Theta(N^2) in the
first gap~N/2 pass of a random ordinary permutation. Thus an O(N logN)
upper for that entire negative span bill cannot hold. Prices g^(-p-1)
instead give own delta/g and can pay delta>=g successes; thin successes
still require a different shared mechanism. TR6 is not a final bound.

This finite-rail certificate replaces an ineffective rational S-unit
construction for this particular kernel. Its purpose is to make the
actual remaining bill three explicit families, not to count static
capacity as a solution of the global Shellsort problem.

Fresh exact-arithmetic probes (not frozen tools): p=1,2,3 each checked
all ordinary permutations of lengths 2 through 8 against TR2; each p
also checked 55 smooth nonexception parent gaps from valuations
0<=v2<10, 0<=v3<7. The two explicit 5/11 paths were checked for every
K from 61 through 10000. All passed. These finite checks only check
the written assignments; the all-size assertion is proved above.

## A legal whole-history transfer into future positive clocks

For any positive physical a,b, pointwise on one ordinary input,

    E_(a+b) <= (S_a+I_a)+(S_b+I_b).                          (TR7)

Indeed the positive parts give S_(a+b)<=S_a+S_b by the intermediate
physical site, summing all parents; the child's positional boundary
can only add terms. Subtracting I_(a+b)>=0 proves the weaker stated
inequality without any numeric-middle exception.

For a sorting history and any nondecreasing nonnegative prices a_t,
apply Abel to D=E_(a+b)−(S_a+I_a)−(S_b+I_b)<=0, whose terminal value
is zero. This gives the actual same-history inequality

    sum_t a_t v_(a+b,t)
          <=sum_t a_t[u_(a,t)+u_(b,t)].                       (TR8)

Thus rails 5d,11d,17d can transfer respectively to the smooth pairs
(2d,3d),(8d,3d),(8d,9d), respectively. Already held child clocks vanish
for the entire complete pass. TR8 does not assert a microstep sign.
Its transfer constants are too large for a direct strict absorption
against the tiny positive coefficient c in TR1. Off-diagonal smooth
clocks are still actual work; this is not a proof that their aggregate
is bounded by the own clocks, nor a new final order bound.
