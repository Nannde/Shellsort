# Exact two-ray dynamics for a paid odd acquisition

2026-10-18. New all-parameter positive interface for the repeat-capable
sparse binary construction. This keeps the actual evolving even ray;
it does not prove the required growing-scale compression rate.

Let S be any genuine retained numerical semigroup containing even 2e
and odd R. Write

    E={u>=0:2u in S},
    O={u in Z:R+2u in S}.

Here E is a numerical semigroup, O is a bounded-below cofinite integer
semimodule, and O can contain negative integers. The common retained R
gives the exact sandwiches

    E subset O,             R+O subset E.                 (CR1)

Both follow by adding R in S; E+O subset O and R+O+O subset E also
hold. At the true even-child checkpoint S=<2T,R>, R in T, one has
E=O=T, with no loss of the other retained constraints.

For a new odd positive gap g=R+2h, exact fundamental eligibility is

    h notin O,       R+2h in E,       R+3h in O.           (CR2)

These are respectively g missing, 2g held, and 3g held. Execute that
actual complete matching pass and adjoin g. Since 2g was already held,
the whole numerical-semigroup extension is S'=S union(g+S). Splitting
the SAME extension into its two rays gives

    E'=E union(R+h+O),
    O'=O union(h+E).                                      (CR3)

The new even part is thus not generally the original T. Freezing it
throughout a repeat-capable odd phase loses genuine positive progress.
CR1 is preserved, either by the retained-R argument or directly from
CR3 and CR2. In contrast, the static-window construction has all pair
sums of supported new gaps already held, and admits a simpler fixed
entry formula. The two situations must not be conflated.

## Exact finite Apéry vectors and conductors

Let A_s=min(E intersect(s+eZ)), B_s=min(O intersect(s+eZ)). B_s may be
negative. CR3 is the explicit paired min-plus update

    A'_s=min(A_s, R+h+B_(s-R-h mod e)),
    B'_s=min(B_s, h+A_(s-h mod e)).                        (CR4)

Both right-hand sides use the OLD vectors. This updates the actual
parent semigroup after one pass, including its even improvement.
Define C_E=max A-e+1 and C_O=max B-e+1. CR1 gives

    C_O<=C_E<=C_O+R,
    c(S)=max(2C_E-1, R+2C_O-1).                           (CR5)

The second line follows by listing the parent Apéry entries as
2A_s at even residues and R+2B_s at the odd residues R+2s modulo 2e.
Subtract 2e-1 from their maximum. It holds also when one ray's
conductor is zero or negative.

Thus to make a parent conductor <=lambda C+O(R), lambda<2, from the
actual child T of conductor C, the odd phase must really decrease its
evolving E conductor to <=lambda C/2+O(R). Merely adding a few odd
representatives while treating the even ray as fixed cannot establish
that compression. This identifies the positive shared work performed
by the successful sparse-greedy finite examples.

## Every paid parent step contains a genuine child acquisition

Put u=R+h=(R+g)/2. Under CR2,

    2u=(R+2h)+R in E,
    3u=(R+3h)+2R in E,

where the second uses R+O subset E. Also E' contains E union(u+E)
by E subset O. Therefore, if u was a child hole, the same parent pass
has genuinely acquired a fundamental child generator u. If u was
already held, CR3 can still have additional progress through O\E.
This statement is arithmetic acquisition, not a claim that the
ordinary numerical fee equals a free child pass's fee.

Conversely, to implement a desired child addition u by the physical
odd gap 2u-R, the exact predecessor conditions are

    2u-R>0,
    u-R notin O,
    2u-R in E,
    3u-2R in O.                                          (CR6)

The last two are payable predecessor requirements. An ordinary
fundamental child condition 2u,3u in E does not imply them. This is
the explicit obstruction to freely replaying a child compression word
at its parent. One can ensure these conditions above the real ray
conductors, or prove them from the rich acquired child profile; their
cost cannot be omitted.

The remaining positive target is a deterministic choice of only
O(J/log J) CR2 updates per node that forces both ray conductors down
by the factor in CR5, uniformly in the already acquired sparse child
profile and the original R=2^J+1. Such an estimate would feed the
previous slowly varying all-N bootstrap. CR1--6 do not supply it.

## A bounded discrepancy between the actual two rays

In fact their entire set discrepancy has the uniform finite bound

    D=|O\E|<=R.                                          (CR7)

Use Apéry minima modulo the genuinely retained R. In each residue,
E contains the arithmetic ray starting at a_r and O the ray starting
at b_r. CR1 implies a_r-R<=b_r<=a_r. These two minima have the same
residue modulo R, so a_r-b_r is either zero or R. Each residue therefore
contributes at most one extra O point. Negative points are included.

If one actual odd step adds A=|E'\E| even-ray points and
B=|O'\O| odd-ray points, then

    A-B=D-D'.                                            (CR8)

Consequently the accumulated even and odd arithmetic progress of an
entire parent phase differs by at most R. This is an exact shared
profile identity. It does not assign one ordinary numerical fee to
each newly retained integer, and no such fee identification is used.

For the uniform-A=2 oldgreedy candidate, the exact same-source root
ray profile reveals why its finite low exponents are insufficient:

    J       child C       final C_E      final C_O       D
    10          912             791             277       498
    11         3032            2936            1977       907
    12         3636            3636            1854      1684
    13        16499           16202           11959      3712
    14        43750           42502           34340      7149

The top even ray barely compresses in these cases; the favorable whole
finite conductor also reflects the bottom repeat budget. This is not
a lower theorem against the unbounded family. It directs the positive
search toward scores that pay actual even-ray compression, rather
than fitting the final finite exponent alone.

The new constructor additionally offers exact integer policies that
prioritize total Apéry sum, even-ray maximum, or even-ray sum. Through
J14, total-sum priority lowers the finite A2 conductor from85064 to61103,
while its top C_E still remains30552 from child30552. Other ray-first
priorities did not supply the required growing-scale contraction.
These are exploratory design comparisons; no finite sample is used
as an all-size improvement or exclusion.
