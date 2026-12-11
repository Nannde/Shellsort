# Transfer finite partial kernels without discarding retained orders

2026-10-19, root continuation of CB and RK/LR. This is a constructive
interface for the ongoing whole-word search, not a final asymptotic
improvement or a stopping result. No registered material is edited.

## IK1. The hard color-block bridge retains the entire entry image

Let S be any additive set of retained positive gap orders. Fix an
arbitrary finite complete-insertion word w. Define

    A_m(S,w)=max {W_w(z): z is an ordinary S-held permutation of length m}.

Suppose the actual ordinary input x of length N is S-held and has
maximum displacement at most H. For every integer m>2H,

    W_w(x) <= N A_m(S,w)/(m-2H).                         (IK1)

This is CB3a with the conditional finite maximum, not its maximum
over all seed permutations. Here is the additional proof obligation.
For a proof shift s, form CB2's block-ordered repair y_s and monotone
color quotient pi_s. It has exactly the same sitewise colors as x.
Consequently pi_s(y_s) is S-held, since x is S-held.

Apply, to y_s for analysis only, one complete pass at each element
of S below N. Call the result z_s. All earlier orders persist, so
z_s is S-held. Each such pass leaves the color array unchanged:
its entry color array is already sorted along that pass's runners.
Thus pi_s(z_s)=pi_s(x). Also y_s was ordered across its rank blocks;
every cross-block comparison is ordered and each pass preserves
this property. Hence z_s stays block-ordered. Each actual block of
z_s is S-held; sorted-high padding to length m preserves those
same orders. Its w-cost is at most A_m(S,w).

The exact color-coupling identity now compares x directly to z_s.
The same-color part of the ORIGINAL x-history still has averaged
coefficient at most 2H/m. This gives CB3 with A_m(S,w). Concatenated
rank-separated copies of x remain S-held, so the endpoint-removal
argument gives IK1. None of the proof-reference S-passes is executed
on the real input or counted as a free operation in a real prefix.

## IK2. Soft localization also preserves the retained image

For the metric whose generators swap adjacent NUMERIC labels,
each complete gap-sort Q_g is 1-Lipschitz. On adjacent-label input
pairs, the two labels either lie on one g-runner, in which case
their sorted outputs coincide, or on different runners, in which
case all other comparisons agree and the outputs still differ by
that one adjacent-label swap. Paths give the general claim.

Let Q_S be the finite composition of all S-gaps below N. For the
actual S-held x, Q_S x=x. Take CB7's soft-to-hard reference y, whose
maximum displacement is at most 2H and whose numeric-label distance
from x is at most 32 sum_(D_a>H) D_a^2. Put z=Q_S y. Then z is
S-held and its distance from x does not increase. Its maximum
displacement remains at most 2H, since inverted exchanges decrease
all convex displacement moments (or the bottleneck directly).

Apply IK1 to z and the whole-word cost Lipschitz bound between x,z:
for m>4H,

    W_w(x) <= N A_m(S,w)/(m-4H)
                    +32 sum_(D_a>H) D_a^2.             (IK2)

For an actual aggregate exponential checkpoint at scale R, choose
H=C R log(2R), m>=8H. This gives the conditional version of CB9:

    W_w(x) <= 2N A_m(S,w)/m + C' N.                   (IK3)

All retained constraints are shared inside this ONE finite image.
No sum of independent retained-divisor maxima is used.

## IK3. A genuinely paid semigroup acquisition step

On a globally S-held entry, fix a requested gap g and define the
retained orders on its ACTUAL normalized runners by

    T_g={k>=1: kg belongs to S},
    z_g=#{k>=1: kg does not belong to S}.

Assume z_g is finite. In a normalized runner an inverted pair can
only have a physical lag in the complement of T_g. For each key
there are at most z_g smaller keys to its right, and at most z_g
larger keys to its left. Its local displacement, the difference of
these two counts, has absolute value at most z_g.

Take any m>2z_g and any fixed seed word v containing gap1. Set
A=A_m(T_g,v) and P=|v| after deleting genuinely retained T_g passes.
Execute the literal global word g*v. The conditional hard bridge
on every actual normalized runner, summed without endpoint fees,
gives

    exact output Q_g x,
    W_(g*v)(x) <= N A/(m-2z_g),
    B_(g*v)(N) <= N P,
    C_(g*v)(x) <= N A/(m-2z_g)+N P.                  (IK4)

The word includes gap g and therefore sorts even runners longer
than m. It preserves every globally retained order in S. The next
retained image is S+<g>. Its actual entry is the SAME input history.

With m>=4z_g and a finite Pratt seed, IK4 implies

    W+C+B = O(N log^2(2+z_g)).                         (IK5)

Scope clarification: IK5's static numerical-semigroup bound is also
available by the existing smooth-hole completion (registered542).
A numerical semigroup with genus z has conductor at most2z, so
executing its missing 2,3-smooth multipliers requires only
O(log^2(2+z)) genuine parent-ready passes. Thus IK5 by itself does
not escape a primitive pass-count formulation. The new hard/soft
conditional transfer IK1--3 is the useful part: it retains the whole
finite image for arbitrary partial words and actual localization.
In RK the small actual localization ratio may be cheap even when
the retained quotient semigroup's genus is very large.

More significantly, the finite seed in IK4 need only work cheaply
on T_g-held inputs. Replacing A_m(T_g,v) by an unrelated arbitrary
input maximum can lose exactly the joint retained constraints that
the semigroup search is intended to exploit.

For a length-N initial problem, every gap at least N is vacuously
held. Including this tail in S makes all z_g finite from the start.
An entire sequence of such steps is a genuine input-independent
sorting word when its acquired orders include1; every move,
comparison and scan is covered by the sum of its IK4 budgets.
Finding a sequence and conditional seeds whose SUM improves the
final asymptotic order remains the active constructive obligation.

Fresh independent literal checks in
scratch_root_oct19_retained_image_check.py finished successfully:
10,500 conditional hard-transfer histories; 9,625 color-preserving
retained reference closures; 137,624 adjacent-numeric contraction
cases; 1,500 actual quotient-hole displacement cases. These are
scope checks; the arguments above supply the all-size statements.
