# A uniform O(R) conductor for the actual single residue sweep

2026-10-19. New unregistered all-parameter arithmetic theorem for the
genuine root SR constructor. Every acquired order is from a real complete
insertion pass, with its actual retained 2g and3g parents. This improves
the previous R log2d output conductor to an absolute constant times R.
The ordinary whole-history successful-move budget is still required;
this theorem is a support for that ongoing task, not its completion.

## UC1. Constructor and simultaneous induction

Let d=2^J, R=bd+1, b>=1. Begin with S=<d,R> and its Apéry vector
w_r=min{h in S:h=r mod d}, 0<=r<d. Visit residues once in the reflected
bit-reversed Gray order, buying the least positive g in that residue with
2g,3g currently held, unless it is already held. Use the exact original
SR constructor, including skipped residues. All earlier orders persist.

For d>=2 put z=3^(-1) mod d, chosen in1,...,d-1. At the end of this ONE
actual sweep we prove simultaneously

    w_r <= 7R/9 + 6d                  for every r;             (UC1)
    w_r <= 2R/3 + 6d                  for even r;              (UC2)
    w_r <= R/3 + 3d                   for r in A_d,            (UC3)

where A_d consists of all odd residues not congruent to3 modulo8,
together with z. For d2 andd4 all odd residues are in A_d (for d4,
z=3 supplies the only exception).

The exact conductor formula therefore gives

    c_SR(d,R) <= 7R/9 + 5d + 1 <= 6R.                         (UC4)

The second inequality uses d<=R-1 and R>=3. In particular R>=23d+5
implies c_SR(d,R)<=R. For d1, S already contains1 and c=0.

## UC2. Three elementary acquisition facts

First, at a visited residue r, if current bounds on its two parents give

    gamma >= max(w_(2r mod d)/2, w_(3r mod d)/3),

then some positive representative g=r mod d satisfies

    g < gamma+d,       2g,3g in S.

Thus after visiting r, w_r<gamma+d. This holds also if the constructor
skips r: the least qualifying representative is then already in S.
All bounds below allow this full rounding loss d.

Second, the real even subword is exactly twice the child SR(d/2,R).
The child parameter is legitimate because R=2b(d/2)+1. Thus every child
Apéry certificate, doubled, is a genuinely acquired even gap at the real
odd-phase entrance. We do not replace the child ideal by a conductor.

Third, for d>=8 the odd phase has four consecutive low-residue classes,

    3 mod8,       7 mod8,       5 mod8,       1 mod8.          (UC5)

This follows directly by reversing the bits of i xor(i>>1): the top
three Gray bits, after restricting to the second half i, give3,7,5,1.
Each class may have its own internal Gray order; no further ordering
within a class is used below. The inverse z of3 is3 modulo8, hence it
occurs in the FIRST class. Its projection modulo d/2 is the child's
inverse of3.

## UC3. First odd class and its cheap seed

Assume UC1--3 for the true child of modulus e=d/2. Consider an odd
residue r=3 mod8 in the first class. Its double projects to the child
residue r mod e, so its retained doubled-child representative gives

    w_(2r mod d)/2 <= 7R/9 + 3d.

Since 3r=1 mod8, the even residue (3r-1 mod d) divided by2 is EVEN in
the child. The initially retained R, plus the corresponding doubled
child even representative from UC2, gives

    w_(3r mod d) <= R + 2(2R/3+6e)
                  = 7R/3+6d.

The least qualifying representative at this actual turn consequently
satisfies

    w_r <= 7R/9+4d                    for r=3 mod8.           (UC6)

Subsequent acquisitions only improve this bound. Crucially, the seed
z has the stronger bound. Its triple residue is1, for which the initial
gap R remains available. Its double projects to the child's cheap seed.
Thus at z's actual turn

    w_z <= R/3+(5/2)d.                                     (UC7)

This seed is available before the second class starts.

## UC4. The other three classes are all cheap

Take r=7 mod8. Its double again projects to the same odd child residue,
which is cheap by UC3. For the triple parent write, in the cyclic group,

    3r = z+2u mod d,       u=(3r-z)/2 mod e.

Because z=3 mod8, u=1 mod4. Hence u is an odd child residue in UC3.
The real seed gap from UC7 and the doubled real child gap give

    w_(3r mod d) <= (R/3+(5/2)d) + 2(R/3+3e)
                  = R+(11/2)d.

The double-parent half-bound is R/3+(3/2)d, while the triple-parent
third-bound is R/3+(11/6)d. Including the rounding loss d gives

    w_r <= R/3+(17/6)d <= R/3+3d            for r=7 mod8.    (UC8)

Now r=5 mod8 has its triple in the completed7 class. Its double projects
to a cheap child residue, so the parent bounds give

    gamma <= max(R/3+(3/2)d, R/9+d)
           <= R/3+(3/2)d.

Thus its representative is at most R/3+(5/2)d. Finally r=1 mod8 has its
triple in the completed3 class; by UC6 its third-bound is

    7R/27+(4/3)d <= R/3+(3/2)d.

Together with the same cheap double-parent bound this also gives
R/3+(5/2)d. UC3 follows for all three classes and for z. This uses the
real temporal order UC5; no future odd order is borrowed.

## UC5. Cheap odd sums cover every even residue

For d>=8 the set A_d has size3d/8+1, because z supplies one residue in
the excluded3 class. For any even residue t, both A_d and t-A_d are
subsets of the d/2 odd residues, and

    |A_d|+|t-A_d| > d/2.

They intersect. Hence t=a+a' mod d for two residues in A_d. The two
genuinely acquired UC3 gaps, allowing a=a', give

    w_t <= w_a+w_a' <= 2R/3+6d.

This proves UC2. For odd residues UC6 andUC3 give UC1 immediately,
while UC2 also lies below its right side. The induction closes.

## UC6. Small bases

For d2 the sole odd residue has a qualifying least odd representative
g<R/3+2, since2g is a multiple of2 and3g>=R suffices. Thus UC1--3 hold.
For d4 the odd order is3,1 and z=3. Its double projects to the cheap d2
seed and its triple to the initial R, proving UC7. At the later residue1
the double uses the cheap child, while the triple uses that acquired
seed, giving at most R/3+(5/2)d. Both odd residues are cheap. Their pair
sums cover the even residues, giving UC2 and thenUC1. For d8 the general
four-class argument applies; the child's two odd residues are both cheap,
so every projected child residue used in UC3 andUC4 has the stated bound.
No finite enumeration is needed for these bases.

## UC7. What this changes in the actual whole word

At a node of modulus d>=4, the child output conductor C is now at most
6R. Root's actual candidate-window argument therefore gives every new
odd-phase gap

    R/3 <= g <= max(C,R)+d-1 <= 7R.                          (UC9)

The lower bound is the already proved new-generator floor. At physical
recursion depth j all these lengths scale by2^j. Thus every true node
phase uses one absolute-width multiplicative physical window; a fixed
dyadic physical scale intersects only an absolute number of neighboring
node windows. The older O(loglog d) overlap is no longer needed.

This does NOT bound moves by itself. One source may revisit a window,
small numeric spans may dissipate very little quadratic energy, and
initial inverse inventories are still large. The new constant window
is to be used for a same-input cross-node fee with actual endpoint tail
or rank-layer transport, with all earlier acquired orders retained. A
mere sum of per-node maxima would lose the desired sharing again.

## UC8. Actual large-local-rank-span moves are paid over the whole sweep

This consequence is a move theorem, although it does not yet cover the
remaining small-span moves. At physical recursion depth j, all earlier
passes have gaps divisible by2^j. Consequently the key set of every
physical2^j-runner at this phase entrance equals its ORIGINAL key set.
Give these keys their fixed local numeric ranks0,...,n_runner-1. These
rank maps may differ between runners; no global contiguous-rank interval
is substituted for them.

At the odd-phase entrance, the completed child has conductor C<=6R in
its own normalized coordinates. On each parent runner this gives all
even normalized distances >=2C. Adding the genuinely retained odd gapR
gives all odd distances >=2C+R. Therefore EVERY normalized distance
>=13R is truly held in that runner. Its local-rank displacement is at
most13R: a key can only form inversions at smaller physical distances,
so counting smaller and larger keys on either side bounds its position
minus local rank. Summing over all current runners gives the actual
entrance quadratic bank

    Q_j=sum_keys(position_in_runner-local_rank)^2 <=169 N R².

This bank is nonincreasing through the phase. A genuine matching exchange
at normalized gap g and local numeric span delta decreases it by exactly
2g delta. By the real floor g>=R/3, for any fixed tau>0 every exchange
with delta>=tau R consumes at least(2tau/3)R². Thus their WHOLE phase
number is at most

    (507/(2tau)) N.                                       (UC10)

There are at most log2d genuine node phases. Hence, on EVERY ordinary
input, without any periodicity or independent worst-state selection,

    #{SR successes with current-node local span >=tau R}
        <=(507/(2tau)) N log2d.                            (UC11)

For fixed tau this is O(Nlogd). For growing tau^-1 the explicit factor
is retained. The proof pays the true finite runner banks at their actual
phase entries; unequal runner lengths and vacuous gaps only reduce the
banks and the number of successes. The d2 base uses the same parent-tail
bound, or directly its one actual pass.

The remaining successes have local span <tau R, measured in nested
ORIGINAL residue packets appropriate to their phase. They cannot be
replaced by global rank-thin pairs, nor can their repeated activation be
charged to UC10 without further work. Choosing tau to shrink with d
would leave a potentially useful O(Nlogd/tau) large-span budget, but an
actual shared small-span estimate is still required for an asymptotic
improvement. This is the present whole-history constructive obligation.
