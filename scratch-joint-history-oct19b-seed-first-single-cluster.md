# A seed-first residue sweep puts every node in one narrow gap cluster

2026-10-19. New constructive all-parameter arithmetic theorem. This is a
different input-independent word from the old reflected SR sweep. Every
acquisition is still a literal complete insertion pass with genuinely
retained 2g and 3g parents. The ordinary whole-word MOVE fee remains open.

## NC1. The new actual request order

Let d=2^J and R=bd+1, b>=1. Start with the genuinely held semigroup
<d,R>. Recursively visit all even residues in twice the new child order
on modulus d/2 and the SAME odd R. At the odd phase, first visit
z=3^(-1) mod d. For d>=8 next visit the classes 7,5,1,3 modulo8,
omitting z at its later appearance. Inside each class retain the old
reflected bit-reversed Gray order. The estimates below actually permit
any fixed internal order within a class. For d2 there is the sole odd
residue1; for d4 use3,1.

At a requested residue r choose the least positive g=r mod d such that
2g,3g are CURRENTLY held. Execute g and adjoin it if it is a current
hole; otherwise skip. Previously held orders persist through all
complete sorts. The request list contains every nonzero residue once.
No property of the input chooses the request order or candidates.

## NC2. Uniform narrow-cluster theorem

At the output, simultaneously,

    w_r <= R/3+5d                 for every odd r,
    w_r <= 2R/3+10d               for every even r.

More strongly, every least qualifying candidate at an odd turn has the
upper bound R/3+5d, whether the turn buys it or skips it. Every NEW
generator at that phase also satisfies the real lower bound R/3.
Consequently the output conductor is at most

    c <= 2R/3+9d+1 <= 10R.

Proof uses the actual chronological prefix, not a simultaneous final
semigroup. The exact even-ray identity is unchanged: the even subword
is twice the new child sweep. Assume the child odd bound with constant
C=5. Its retained representatives at parent entrance therefore obey
w_(2r)/2 <= R/3+(C/2)d for every odd r. A qualifying representative in
a specified residue is less than its real parent threshold plus d.

The seed z has triple residue1, represented by the initial R, while
its double uses the child's odd bound. Thus at its actual turn,

    g_z <= R/3+(C/2+1)d = R/3+(7/2)d.

For r=7 mod8 write 3r=z+2u mod d with
u=(3r-z)/2 mod(d/2). Since z=3 mod8, u=1 mod4 is odd. The seed and
the retained doubled child odd representative genuinely represent the
triple parent. Its third is bounded by

    R/3+[(C/2+1)+C]d/3 = R/3+(C/2+1/3)d.

Together with the double parent and the rounding loss, this gives

    g_r <= R/3+c7*d,       c7=C/2+4/3=23/6.

For r=5 mod8 the triple residue is in the COMPLETED7 class. Its third
is at most R/9+(c7/3)d. This lies below R/3+(C/2)d, since c7/3<C/2.
The actual candidate therefore satisfies

    g_r <= R/3+c5*d,       c5=C/2+1=7/2 <=c7.

At this checkpoint the complete classes7 and5 are genuinely acquired,
with representatives <=R/3+c7*d. Repetitions in their sums are allowed.
For every remaining odd r, 2r is2 or6 modulo8. Every residue of class2
is the sum of two residues in class5; every residue of class6 is the
sum of two residues in class7. This is exact in Z/dZ: each full class
is a coset of8Z/dZ and its twofold sum is the entire stated coset.
Thus there is a retained double parent of size <=2R/3+2c7*d.

Similarly three choices from classes7/5 cover ALL odd residue classes:

    7+7+7=5,  7+7+5=3,  7+5+5=1,  5+5+5=7  (mod8).

Each sum fills its entire coset modulo d and costs <=R+3c7*d.
Both actual parent thresholds for the remaining residue are therefore
<=R/3+c7*d. Including its real residue rounding gives

    g_r <= R/3+(c7+1)d = R/3+(29/6)d < R/3+5d.

The seed,7,5,1,3 bounds all close the induction with C=5. Notice that
the later triple parent of class1 is supplied by THREE already held
7/5 representatives, rather than borrowing the unvisited3 class.
This is the step that permits the order change.

At output all odd residues are cheap. For every even residue t choose
any odd a; t-a is odd too. Adding their genuinely retained cheap
representatives proves the even bound. No future output order is used
in an earlier acquisition. The conductor follows from max(w)-d+1.

For d2, the only odd g has 3g>=R and g<R/3+2. For d4 the seed3 uses
the child odd bound and initial triple parent R; then1 uses that real
seed as its triple parent and its retained child as double parent.
Both lie below R/3+5d. Their sums cover the even residues. These prove
the bases analytically; d8 uses the general coset argument.

The lower bound for NEW generators R/3 is the existing even-first
argument and does not depend on Gray order. Before a first smaller
odd acquisition, an even represented integer2g<2R/3 can use no new
even gap, no pair of earlier odd gaps, and no initial R. Thus d|2g,
impossible for odd g when d>=4. The d2 triple-parent condition gives
its base. This is a statement about new generators, not all held gaps.

## NC3. Exact whole-word physical consequence and unpaid service

Let the original modulus be q. At recursive physical depth j, d=q/2^j
and every physical odd-phase gap is 2^j times its normalized value.
Hence ALL its actual acquisitions lie in the SINGLE interval

    [ 2^j R/3,  2^j R/3+5q ].

The width is independent of j. There is no exceptional first quarter
and no finite-list approximation to growing tropical centers. The
actual input has been changed by every earlier child and node pass;
it is never reset to exploit this localization.

The persistent original-site support stock OS1 still applies to this
new matching word. At depth j there are <=q/2^(j+1) requests, and total
gap length contributed is <=qR/6+(5/2)q²/2^j. Summing J depths gives

    T <= qR*J/6+5q²,
    Phi_final <= N log2(1+qR*J/3+10q²).

For R=q+1 this is O(Nlog q), for ALL finite N. This is capacity, not
admission. Low-gain successful gates still need actual shared payment.
The earlier UC8 large-local-rank-span bank likewise persists after
adjusting its absolute conductor constant. No final o(Nlog²q) MOVE
bound is asserted here.

The intended positive use is a genuine b-dependent service inequality
for these rich-child narrow clusters, retained through the whole
ordinary input. For example a uniform per-node bound
N[1+log(d)/log(2+b)] with b=R/d would sum to O(Nlog q loglog q), but
that bound is currently OPEN. It cannot be inferred from narrow support
alone, independently maximized binary cuts, or a frozen background.

## NC4. Fresh independent arithmetic diagnostic

`scratch_joint_history_oct19b_single_cluster_sweep.py` implements this
new order and least qualifying representatives. With --independent it
recomputes the entire numerical semigroup by shortest paths after EVERY
actual acquisition, compares the full Apéry vector to the constructor,
and checks the parent tests, physical cluster bounds, and final odd/even
bounds. It completed48 sweeps d2..256,b1/2/3/8/31/1000,2959 actual
fundamental acquisitions. All checks passed. It imports no old frozen
verifier. The all-parameter statement is proved by NC2 above; this finite
diagnostic does not supply an ordinary fee estimate.
