# An arbitrary non-dyadic first escape from a signed row cone is costly

Date: 2026-10-10. Independent scratch. Shared main file unchanged.

The complete four-family dyadic union has already been ruled out by the
specific target 3Q-1. This note does not repeat that family theorem.
Instead it proves a uniform first-escape interface for any completed
local prefix with a specified signed cone, covering arbitrary new phases
in a whole interval, including a concrete non-dyadic connector 7r/4.
It also specifies when the cone hypothesis is destroyed by visible past
connectors, which remains the important open boundary.

## 1. General signed-cone prefix assumptions

Let r be an even integer, r>=16384, and put

    B=floor(r^2/64)+1.

Consider a next target q with

    3r/2 <= q <= 2r-2.                               (1)

Assume the actual completed prefix contains both source generators

    2r-1, 2r+1,

and every completed generator below B admits a representation

    g=r T_g+e_g,
    T_g positive integer,
    |e_g|<=T_g/2.                                   (2)

Other earlier gaps may be arbitrary but must be at least B. No assumption
that the previous generators belong to one of the four closed families
is made. The actual complete earlier semigroup is S.

These assumptions require D>=B; then the two source generators are
legal. Every earlier gap is >q by decreasing execution, and the sources
satisfy that requirement throughout (1).

### Theorem 1 (uniform arbitrary-phase cone-escape Green lower)

Under these assumptions,

    Gamma_q(S;B)>=r^3/2^40.                          (3)

Consequently one legitimate input fixed by the **whole** earlier prefix
has next-pass moves at least

    floor(D/B) Gamma_q(S;B)>=Dr/2^41.               (4)

The constants are conservative. The essential point is that the bound
holds for every integer q in (1), not just one rounded dyadic target.

## 2. Proof: signed envelope and dense source set

Adding representations (2), any semigroup point x<B has

    x=r T+e, |e|<=T/2.

Since x>=(r-1/2)T, the cutoff implies

    T<B/(r-1/2)<r/32

for r>=16384. Thus |e|<r/64<r/2. This is the unique centered quotient
and remainder of x modulo r. Any x<B whose centered pair has
`|e|>T/2` is therefore a hole. Generators >=B cannot enter a
representation below B, so arbitrary invisible extras cause no problem.

Take

    J=floor(r/256), n=floor(J/32),
    G={u(2r-1)+v(2r+1):0<=u,v<=n}.

The source generators have gcd one and the coefficient ranges are small,
so these source points are distinct. Their number is

    |G|=(n+1)^2>=J^2/1024.

A source has signed coordinates

    s=r[2(u+v)]+(v-u).

Write d=2r-q, so 2<=d<=r/2. For times 1<=j<=J,

    s+jq=r[2(u+v)+2j]+(v-u-jd).                     (5)

All translates are positive and below B, because

    s+jq<=(4n+2J)r+n<r^2/64<B.

Their centered quotient is no larger than 2(u+v)+2j: the uncentered
remainder v-u-jd is at most n-2<r/2, so centering can only decrease
the quotient. Its allowable cone half-width is consequently at most

    2n+J.

## 3. Proof: uniform rotation escape, including near resonance

Put W=J+3n. If the cyclic distance of jd from zero exceeds W, then the
cyclic distance of v-u-jd exceeds W-n=J+2n. Thus its actual centered
remainder has absolute value greater than the allowable cone width;
all sources s in G are sent to holes.

For d>=4, the bad phase residues form the cyclic arc

    [-W,W] modulo r.

Its size is 2W+1. Let C=2J+6n+2, and choose

    a=ceil(C/d), delta=a d.

Because J>=64, n<=J/32 and J<=r/256,

    a<=C/4+1<=3J/4,
    C<=delta<C+d<=C+r/2<=r-C.

Hence the bad arc and its delta translate are disjoint. Every pair of
times j,j+a has at least one good member, and summation gives at least
(J-a)/2>=J/8 good times among 1,...,J.

For the near-resonant distances d=2,3, use a more precise no-carry
argument rather than this phase-distance bound. For j>=4n+1,
`v-u-jd` is negative and has absolute value <r/2, so (5) is already
centered. Its deficit exceeds the cone width exactly when

    jd+u-v > u+v+j,
    (d-1)j>2v.

This holds for all such j, yielding at least J-4n>=J/8 good times.
Thus the nearest genuinely cone-breaking negative offsets are included;
there is no unproved equidistribution step.

Each source and each good time gives a distinct Green pair. Hence

    Gamma_q >= (J^2/1024)(J/8)=J^3/8192
             >=r^3/(512^3*8192)=r^3/2^40.

The reflected principal ideal realizes the Green count exactly. Physical
block copies with increasing contiguous rank bands remain fixed by all
preceding generators, including the arbitrary invisible extras. Since
B<=D, floor(D/B)>=D/(2B)>=D/(2r^2), proving (4). QED.

## 4. A concrete non-dyadic connector and cheap high-root entry

Take r divisible by four and the proposed escape connector

    q=7r/4.

It is a genuinely different phase from the rounded powers and the
3-times-power-minus-one motif. It lies strictly outside the slope-1/2
signed cone in its centered row: its centered coordinates are
`T=2,e=-r/4`, so `|e|>T/2`.

Theorem 1 proves that inserting this connector as the first locally
cone-breaking entry, while all earlier generators below B still obey
(2), costs Omega(Dr) actual moves. Merely choosing a non-dyadic phase
therefore does not repair the descending bridge cheaply.

For example the cheap high-root motif in the previous note has minimum
extra gap H=Theta(D/L) and total prefix cost O(DL). If subsequent
completed generators below B obey (2), choose r=Theta(sqrt H) with
B<H. All the high-root extras are then invisible to these blocks, and
this first non-dyadic escape costs

    Omega(D sqrt H)=Omega(D^(3/2)/sqrt L).

This supplies a precise actual-cost barrier for entering an unchanged
signed-cone descendant from an otherwise paid cheap high prefix. It
does not ignore earlier high extras: B<H is the explicit reason they
cannot alter the local poset.

## 5. Necessary and sufficient boundaries that must not be conflated

1. A previous genuinely cone-breaking generator **below B** invalidates
   hypothesis (2), so the lower cannot be recycled after ignoring it.
   This is the surviving route: use an already-visible parent to alter
   local signed row geometry before the first escape under consideration.
2. A previous generator >=B cannot change the cone below B, irrespective
   of phase, spectrum, number, or its own paid cost.
3. Cone-compatible new gaps need not be costly. If 2r-1 has completed,
   gap 4r-2=2(2r-1) is in its additive closure and is an online no-op.
   This is a genuine sufficient zero-move condition, but it supplies no
   new cone-breaking relation.
4. The endpoint 2r-1 is deliberately excluded from (1): it is a source
   generator and already sorted. Including that endpoint would make the
   theorem false. The next integer 2r-2 is covered by the d=2 proof.
5. If r is much larger than sqrt D, this B is outside the array. The
   present cubic lower does not apply. A high-scale first connector can
   still be paid by O(D^2/r), as the prior cheap motif demonstrates.

These boundaries explain why the result is a first-escape theorem rather
than a universal no-go for all correlated non-dyadic families. A complete
family with earlier visible non-dyadic connectors may destroy the cone;
its actual cost and the resulting new state require a separate proof.

## 6. Finite diagnostics

Independent tests for r=16384,32768,65536 covered every distance
2<=d<=r/2. They verified C<=a d<=r-C and a<=3J/4 for d>=4, all source
plus shift cutoffs, and the good-time count >=J/8 (using the exact
near-resonant criterion for d=2,3). The worst phase-good counts were
32/64,64/128,128/256. These diagnostics support the rotation algebra;
the actual cost theorem is the signed-cone and Green construction above.

A stronger independent check at r=16384 enumerated all 8,191 target
distances and all chosen good times, then checked every one of the nine
explicit sources against the actual centered quotient/remainder. All
4,678,218 source-translate pairs stayed below B and violated the signed
cone inequality, as required. This verifies the carry interpretation
in addition to the rotation count; it does not replace the general proof.
