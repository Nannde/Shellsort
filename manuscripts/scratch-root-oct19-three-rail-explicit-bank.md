# Explicit signed banks with only three negative smooth rails

2026-10-19 root+transport route. This replaces the dense negative
background by three explicit rough-core classes. It is a static bank
and a more localized actual depletion interface, NOT a new Shellsort
complexity order. The complete production bill remains to be estimated.
No external S-unit theorem, registration, or Lean verification is used.

Fix ANY real p>=0. Let S={2^a3^b:a,b>=0}, and let

    B_p=sum_(a=0..3,b=0..2) (2^a3^b)^(p+1),
    c_p=min(1/[4(16^p+27^p)], 1/[164 B_p]).

Define the physical kernel on positive integer lags by

    K_p(h)= c_p*h^p                  if h in S;
           -(h/r)^p                if h in r*S, r in {5,11,17};
            0                       otherwise.     (TR1)

The three negative rails are disjoint, because their 2,3-rough cores
are distinct. Every number and coefficient is explicit. In particular
there is NO negative background on other rough cores.

For ANY finite ordinary input x, its unweighted signed inversion bank
has upper C_p N. For ANY finite binary string b it has the stronger
uniform upper

    V_p(b)=sum_(i<j) K_p(j-i)1_(b_i=1,b_j=0)
                    <=41*c_p*B_p<=1/4.             (TR2)

Consequently every ordinary rank permutation satisfies

    Xi_p(x)=sum_(i<j)K_p(j-i)(x_i-x_j)_+
                       <=(N-1)/4.                 (TR3)

The last bound is exact coarea on the SAME input, with original ranks.
It does not state nonnegativity or free time-monotonicity of Xi_p.

## Every large positive lag splits into negative rails

For smooth g, use the FIRST applicable case:

    16|g:          g=5*(g/16)+11*(g/16);
    16 not|g,
       27|g:       g=5*(2g/27)+17*(g/27).          (TR4)

Every child lies on one of the three rails. The only exceptions have
v2(g)<4,v3(g)<3, precisely twelve lags, all at most72.
Ordinary physical three-site transitivity gives D_g<=D_u+D_v for each
split. A negative lag5s can receive from at most TWO parents,16s and
27s/2 (the latter only when integral and its first-case test fails).
A lag11s receives only from16s; a lag17s receives only from27s.
The coefficient received by5s is at most

    c_p(16^p+27^p)*s^p<=s^p/4,

and the other rails satisfy the same bound. Therefore all large
positive lag contributions are paid by at most one quarter of the
negative coefficient of each physical rail lag. For ANY input,

    V_p(x)<=c_p sum_(twelve exceptions g) g^p D_g(x)
                        -(3/4)sum_(r=5,11,17;s in S)s^p D_(rs)(x).
                                                        (TR5)

In particular the finite positive exceptional sum is O_p(N), proving
the first stated ordinary unweighted upper. This is a finite-load
cover, not a globally fresh summand construction.

## Two fixed forbidden probes pay binary short-edge production

For a binary string let k be its number of adjacent10 descents. Every
fixed physical lag g has D_g<=g*k, so the short positive sum in TR5 is
at most c_p*B_p*k.

The exact conductor of <5,11> is40: every integer at least40 is a
positive/nonnegative combination of5 and11. Select descents with
indices1,42,83,... in their physical order. Between the HIGH endpoint
of one selected descent and the LOW endpoint of the next, their
physical distance is at least83, hence representable by5 and11.
Along a positive5/11-step path inside this interval, some step MUST
be a binary inversion (the path starts1 and ends0).

Successive such intervals overlap only at the two adjacent sites of
their common selected10 descent. An edge of length5 or11 cannot lie
in that intersection, so the chosen inverted probe edges are distinct.
There are floor((k-1)/41) such intervals. Thus

    k<=41[D_5+D_11+1].                            (TR6)

For k=0 the same bound is immediate. Combine TR5,TR6, and s^p>=1 for
the two probe lags5=5*1 and11=11*1:

    V_p(b)<=41c_p B_p(D_5+D_11+1)
                               -(3/4)(D_5+D_11)
           <=41c_p B_p<=1/4.

This proves TR2 without all-rough negative reserve, quadratic total
inversion counting, asymptotic density estimates, or ineffective
constants. TR3 is its exact threshold integral. The binary proof
also permits arbitrary nondecreasing real rank transforms or position
shears, with the actual total transformed range in place of N-1.

## The negative actual clocks are now spatially localized

For a numeric descending smooth word, consider a complete-pass
checkpoint with remaining largest gap G. A rail lag r*d, with d
smooth and r in {5,11,17}, is already held once both2d and3d have
actually been executed (or are vacuous). Indeed every such r is a
nonnegative combination of2 and3. Thus an inverted rail lag can only
persist while G>=2d, up to whether the current checkpoint is taken
just before or just after equality. In particular

    active negative lag h=r*d <=(17/2)G.           (TR7)

This is a COMPLETE-PASS checkpoint fact, not a microstate restriction.
All exact-lag global-rank-span and rank-excess inventories remain
monotone under complete passes by §504. They can nevertheless make
Xi_p grow when negative-weight inventories are depleted.

For fixed p>0 the total negative coefficient magnitude below physical
scale L satisfies

    sum_(r=5,11,17;s smooth,rs<=L) s^p
                                  =O_p(L^p log(L+2)). (TR8)

For each fixed3-adic exponent, sum over powers2 is bounded by a
constant times its largest term, at most L^p; there are O(log L)
possible exponents. In contrast the old critical all-rough divisor
kernel had sum A_1(h) of order L log²L. Thus at p=1 the actual negative
support in this explicit bank has one fewer logarithmic multiplicity.
This is a simplification of the bill, not an upper on its cumulative
same-input depletion.

No conclusion W=O(NlogN) or sub-Pratt follows from TR7-TR8 alone.
Own smooth credit is c_p*g^p for unweighted inversions and
c_p*g^p*delta for the rank-span bank. The corresponding actual
internal/external corrections, or positive-pass versus negative-clock
depletion terms, remain necessary. The all-N fixed word, gross-to-net
conversion, and scans/comparisons still have to be paid. Main research
continues ACTIVE beyond this explicit static construction.
