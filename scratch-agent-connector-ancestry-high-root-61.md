# Connector ancestry, the high-root boundary, and a cheap two-connector target

Date: 2026-10-10. Independent scratch. No edits to the shared main file.

We consider legal decreasing schedules containing an unchanged Hibbard
backbone down through p0=2m-1 (section 108 notation), interleaved with
arbitrary extra gaps. An extra means a genuinely non-Hibbard gap;
duplicate Hibbard entries can be removed. All arguments are actual
prefix-fixed witnesses, not sums of independent per-pass maxima.

## 1. A scalable arbitrary-target Green lower

Let r=2^k-1 be the smallest Hibbard gap strictly above target q, so

    (r-1)/2 <= q < r.

Suppose the completed local prefix contains the earlier Hibbard gaps
r,2r+1,4r+3,... and every completed extra gap is at least the block
length B below. The prefix may be truncated above B; only r and 2r+1
must be present as literal generators.

Take any integer R with

    64<=R<=r/128,
    n=floor(R/16),
    W=R+3n,
    B=(W+2)r+n+1.

Then B<=2Rr<r^2 and

    Gamma_q(S;B)>=R^3/2048.                          (1)

If B<=D, copying the principal witness gives

    kappa_q >= D R^2/(8192 r).                       (2)

### Proof

The earlier Hibbard representation is

    s=rZ+(Z-U), 0<=U<=Z.

Below B<r^2, it has no carry, so every semigroup point satisfies
`s mod r<=floor(s/r)`. Use

    G={u r+v(2r+1):0<=u,v<=n},
    |G|=(n+1)^2>=R^2/256.

For d=r-q and 1<=j<=R, all s+jq are below B and have quotient at
most W. Every residue jd mod r in `[n+1,r-W-1]` sends every s in G
to a hole.

The bad residues form one cyclic arc J of size W+n+1=R+4n+1.
Put C=R+4n+2. For d=1, all j>n are good. For d>=2, set
`a=ceil(C/d), delta=a d`. Because n<=R/16, R>=64 and R<=r/128,

    a<=C/2+1<=3R/4,
    C<=delta<C+d<=C+(r+1)/2<=r-C.

Hence J and its delta translate are disjoint; each pair j,j+a has a
good member. There are at least (R-a)/2>=R/8 good times. Multiplying
by |G| proves (1). Finally floor(D/B)>=D/(2B)>=D/(4Rr), giving (2).
The copied blocks have increasing contiguous rank bands, so every
preceding pass is a no-op on one input. QED.

### Corollary 1.1 (the finite-cutoff version)

For the **first** genuinely new connector, no previous extras exist.
Choose

    R=floor(min{r/128,D/(2r)}).

Whenever R>=64, this condition implies r<=D/128 and r>=8192.
Thus 2r+1<D is legal and retained by the unchanged Hibbard backbone,
and the hypotheses hold. Then

    kappa_q >= c min{D r,D^3/r^3}                    (3)

for an absolute c>0. One can safely take c=2^(-29).

The proof uses floor(x)>=x/2 at x>=64. If r<=8sqrt D, the r/128
branch applies; if r>=8sqrt D, the D/(2r) branch applies. Thus the
local cubic lemma weakens to D^3/r^3 above the square-root regime;
one must not extrapolate Omega(Dr) there.

This is a lower for an actual first-connector pass, not a bound inferred
from its capacity upper. When R<64, the exact alternatives are r<8192 or r>D/128.
The first is a low/bounded-scale case, the second a high-scale case.
They are treated separately in the global-first-connector argument below.

## 2. The first extra root has to be above D^(2/3)/L^(1/3)

### Theorem 2 (high-root necessary scale)

Fix K>=1. If an unchanged-Hibbard-plus-extras family has worst total
moves at most KDL, L=ceil(log_2D), then it has a genuinely new connector
and its first (largest) such gap g_max satisfies

    g_max >= c_K D^(2/3)/L^(1/3)                    (4)

for all sufficiently large D.

#### Proof

Without extras, the section 97 target at sqrt D already costs
Omega(D^(3/2)). If g_max<=sqrt D/8, that same target occurs before
any extra gap; again the family exceeds KDL.

Otherwise g_max>sqrt D/8. If g_max>D/260, (4) is immediate for large D.
For sqrt D/8<g_max<=D/260, the next Hibbard r obeys

    g_max<r<=2g_max+1<=D/130+1.

For sufficiently large D, the R of Corollary 1.1 is at least 64; the
required generators r and 2r+1 are legal and retained. Its lower (3)
applies. The branch with r<=8sqrt D costs Omega(D^(3/2)), excluded.
Thus the branch D^3/r^3 must be at most KDL, implying

    r>=c'_K D^(2/3)/L^(1/3).

Since r<=2g_max+1, (4) follows. QED.

This strengthens the earlier square-root first-patch obstruction. It
still permits roots at D/L and does not pay the subsequent descent.

### Corollary 2.1 (arbitrarily many low extras cannot save the backbone)

If all genuinely non-Hibbard extra gaps are at most 2sqrt D, the family
has worst moves Omega(D^(3/2)), regardless of their number or phases.

Proof: if their maximum is at most sqrt D/8, the unpatched sqrt-D
Hibbard target is first. Otherwise the first new connector g_max is
between sqrt D/8 and 2sqrt D; its next Hibbard r<=4sqrt D+1, so the
r/128 local Green branch applies and gives Omega(D^(3/2)). QED.

## 3. Cheap targets need visible extra ancestors

The high-root boundary does not remove the small-scale visibility
condition. For the following statement use the fixed block

    B(q)=floor(r(q)^2/64)+1,

where r(q) is the next Hibbard gap above q. For q>=32,

    B(q)<=q^2/8.

### Theorem 3 (actual connector ancestry)

Let A_K=max{8192,2^34 K L,p0}. Under the KDL worst-moves budget, every
retained gap q with

    A_K<q<=2sqrt D

must have a preceding genuinely non-Hibbard extra gap g with

    q<g<B(q)<=q^2/8.                                (5)

#### Proof

Here r(q)>=16383 for large D, and B(q)<=D. If every earlier extra
were at least B(q), the fixed-block arbitrary-target Green lemma
would force kappa_q>=D r(q)/2^34>Dq/2^34>KDL. Thus one earlier extra
is below B(q). Its gap is greater than q by decreasing order. QED.

This is a chronological parent condition, not merely a terminal
semigroup relation. It applies to both Hibbard targets and extra
connector targets in that range.

Follow one such parent upward whenever it is still <=2sqrt D. Since
gaps strictly increase backward in time and the word is finite, the
chain must eventually reach an extra root >2sqrt D. Along every edge,

    log(g/8)<2 log(q/8).

Assume p0=O(L), as in section 108. Take the smallest retained Hibbard
p>A_K; for sufficiently large D it
exists below 2sqrt D and p=O_K(L). If k extra ancestors are needed to
reach >2sqrt D, then

    2^k log(p/8)>log(sqrt D/4),
    k>=log_2(L/log(L+2))-O_K(1).                     (6)

No summation of different input lower bounds is made: each violation
of (5) provides one input exceeding the whole budget. The ancestry
count is a necessary structure of surviving cheap words, not a proof
that the ancestors' joint cost exceeds KDL. The stopping ancestor above
2sqrt D is not necessarily g_max: it may already have earlier visible
extras. Theorem 2's stronger high-root bound applies only to the global
chronologically first/maximal new connector, not to every such stopping
ancestor.

## 4. A cheap two-connector motif above the square-root regime

A blanket claim that two visible extra connectors must be costly is
false at high scales. Let q=2^k>=8 and D>4q. Execute the decreasing
union of

    all legal Hibbard gaps >=2q-1,
    g1=3q-1,
    g2=q+1,

then execute target q. The earlier Hibbard prefix contains 2q-1 and
4q-1. The only genuinely new **preceding connectors** are g1 and g2;
q itself is the next target and is also a non-Hibbard gap if counted
in the whole schedule.

### Proposition 4 (two high connectors make a target uniformly linear)

At target q, every input satisfies

    kappa_q <=3D.                                   (7)

The whole prefix including target q has worst moves O(D^2/q) and
comparisons O(D^2/q+D log(D/q)).

#### Proof

The completed semigroup has the positive relations

    (q+1)+(2q-1)=3q,
    (q+1)+(3q-1)=4q.

Hence its target-q quotient contains <3,4>, whose positive holes are
1,2,5. The exact hole-layer bridge gives

    kappa_q <=sum_{j in {1,2,5},jq<D}(D-jq)<=3D.

Every executed gap is at least q. The Hibbard reciprocal sum in this
range is O(1/q), and the two extra connectors plus q add O(1/q).
Universal chain-pair bounds therefore give O(D^2/q) total moves.
The number of passes is O(log(D/q)+1), giving the comparison upper.
QED.

Choose q as the largest power of two at most D/(16L). Then q=Theta(D/L),
D>4q, the whole prefix costs O(DL), and the target q is uniformly O(D).
Its first new connector 3q-1 is much larger than sqrt D. The scaled
Green lower at that first connector is only Omega((D/q)^3)=Omega(L^3),
which is consistent with this paid actual upper. This is a concrete
cheap counterexample to extrapolating the low-scale first-connector
lower beyond its finite-cutoff regime.

Conversely, if D>=q^2, the same two-connector motif has actual cost
Omega(Dq) already at g1=3q-1. Its next Hibbard is r=4q-1, and the
fixed-block B<q^2/4 is inside the array. The target q still has the
linear upper (7). Thus in the low regime the connectors do pay for
the cheap target; in the high regime the first connector is affordable.

This prefix does not meet the relaxed terminal footrule radius. Its
minimum gap is q, so the fixed length-q block reversal has footrule
at least Dq/8=Omega(D^2/L). For this q, that is far larger than
D L^2/(log L)^2. Cheap high-scale target repair is not the missing
complete early anchor.

## 5. What a two-connector joint lower would still need

The parent condition (5) is unavoidable below sqrt D, and (4) locates
an initial high root. Neither makes a chain of paid costs additive.
An ancestor below the child's critical B can alter the row envelope;
it may make the child's own pass genuinely cheap as Proposition 4
shows. A universal lower must either track the exact local semigroup
created by that ancestor, or pack different creation costs on one
input with a valid position/rank capacity. Simply reusing the original
pure-Hibbard witness after a visible ancestor is not justified.

The results do not prove arbitrary Hibbard-plus-extras schedules fail.
They exclude all-low extras, force a quantitative high initial root,
and force chronological visible ancestry through the dangerous lower
scales. A high-root descent satisfying these constraints remains open.


## 6. Finite diagnostics

Independent checks for r in {8191,16383,32767,65535} and several legal
R values verified 229,376 scaled rotation parameter cases: a<=3R/4,
C<=a d<=r-C, B<=2Rr, and, through r=32767, the actual good-time
count >=R/8. A further 320 randomly chosen actual orbits for q in
{8,16,32,64}, D in {8q,16q} confirmed the two-connector target's exact
hole-layer upper. The target theorem is the deterministic quotient
semigroup argument, not an inference from these random checks.

