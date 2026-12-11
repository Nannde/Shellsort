# Exact cold-band collisions and the necessity of a layer-dependent proof

2026-10-28. Analytic all-m evaluation of the first CT transition and an
actual-layer support bound. These refine the proof obligations in TC/PS;
they do not prove the uniform diagonal lower or the main optimum.

## CB1. Only one gap is active in the first band, for every m>=2

Let R=2^m,m>=2,P=11(R/2)^2 and start the CT transition at v0=0. The
lifted original has displacement

    w_i=R-1-2*((3^(-1)i) modR).

It is R-sorted and3-sorted: increasing the physical index by3 changes
the raw key by1, or by1+2R at the residue wrap. Complete passes preserve
both orders. Its displacement magnitude is at most R-1, so every gap
at least2R is initially sorted and remains inert.

The CT band consists of priorities P/9<pi<=P, with pi(r2^a3^b)=r4^a9^b,
r in{1,5,11}. All b>=1 requests are inert by retained3-order. All a>=m
requests are inert by retainedR-order. For b0,a<m, band membership leaves
only the following potentially relevant cases:

* r1: none. Even a=m-1 has priority R²/4<P/9.
* r5: a=m-2 gives g=5R/4; a=m-1 gives g=5R/2>=2R.
* r11: a=m-2 gives g=11R/4>=2R; a=m-1 gives g=11R/2>=2R.

Smaller a have priority below the band. Thus ALL requests except
g*=5R/4 are genuinely inert on the original, and remain inert after
the active pass. This covers the whole band in its actual priority order,
not a selectively executed substitute word.

For j=(3^(-1)i) modR, increasing i by g* changes j by3R/4 modulo R.
If j<R/4, the raw-key difference X(i)-X(i+g*) is R/4>0; otherwise it
is negative. There are exactly R/4 inverted left endpoints. They form
the actual matching, so

    b_1=R/4.                                       (CB1)

The incoming token records therefore have exactly three fibers:
R/4 tokens move right at that one pass, R/4 move left, R/2 never move.
In the notation of TC/PS,

    f_(m,1)=R/2, C_(m,1)=3R²/8.                    (CB2)

This is an all-m proof, not a finite extrapolation of the earlier tests.
The m1 first band is empty in moves and is outside CB1--2.

## CB2. Its energy is already of order R cubed, despite only order R moves

The permutation of residue indices gives Q(w)=R(R²-1)/3. Each of the
R/4 swaps has g*=5R/4 and raw span R/4, hence energy drop2g*d per swap.
Therefore the exact cutoff-state energy is

    Q(v1)=17R³/96-R/3.                              (CB3)

Thus an entry with energy Theta(R³), the appropriate held parent orders,
bounded displacement and an affine-bijection residue map can still have
only R/4 moves and a constant fraction of all token pairs colliding.

The state v0=0 also satisfies every held-order constraint at the cutoff,
zero charge and the CT bound |v|<3R². An upper collision theorem claimed
for EVERY state satisfying just those static properties would fail on
its next transition by CB2. For m>=3,3R²/8>R²2^(-m/2).
This does NOT refute PS4, whose premise concerns late states on the
particular trajectory from0. It shows that premise must actually be used.
Nor does this example rule out stronger static constraints encoding the
layer-specific coarse charges or other actual-history information.

## CB3. Only O(k) passes in layer k can be active, regardless of m

The original X_(m,k) holds both R-order and3^k-order. The CT band entry
is a real prefix image of it, so both are retained before and throughout
the band. Thus a request r2^a3^b is inert if a>=m OR b>=k.

Fix one core r and one b<k. As a increases, its priority increases by4.
The band has priority ratio9 and a strict lower endpoint, so it contains
at most TWO such a: three would have largest/smallest ratio at least16.
There are three cores and k possible b, hence at most6k candidate
noninert passes. Each actual matching pass pays at most R/2, proving

    b_(m,k)<=3Rk,
    sum_(k=1)^q b_(m,k)<=3R q(q+1)/2.               (CB4)

This holds on the same genuine CT history for all k>=1. Combine it with
the older band-length upper when k is larger than m. It is an upper,
not evidence for a lower of the same form.

An immediate useful boundary is that the first q=o(m) layers can supply
only o(Rm²) moves. Also no statement b_(m,k)>=epsilon Rm can hold for
all m after a FIXED number of initial layers: at any fixed k, CB4 is
O(R), while Rm grows. A proof using a warm-up must permit its length
to grow with m, or must lower-bound cumulative late-layer fees directly.
This is consistent with TC/PS targeting k>=m/2, and with the observed
long fixed-m transients; neither observation supplies the missing proof.

## CB4. Independent audit and next scope

The checker verifies the exact first-band formulas for m2,...,14,
32764 signed residue start calculations, the three complete trace fibers,
and CB3 with exact integers. It then checks54 real CT layers,1206 actual
pass entries and their retained3^k-order, identifies the eligible core/
binary/ternary exponents, and verifies CB4. Every check passes.

The analytical argument above is the all-size proof. The implementation
does not assert PS4 for arbitrary static states, extrapolate fixed-m
cycles, or turn the O(Rk) upper into a lower. The remaining constructive
task in this branch is a uniform bound on the actual late-state record
collisions or another unweighted fee invariant. The mixed candidate's
move order and the all-schedule optimal asymptotics remain unresolved.
