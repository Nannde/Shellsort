# One linear initial bank for all divisor frames, including weight d

2026-10-19. An all-size positive static capacity for one ordinary input.
This removes the strict sigma<1 restriction in the integer-additive
frame construction. It does not yet pay actual foreign-frame production
and is not a new Shellsort worst-case order. Research continues beyond
this capacity statement. No frozen registration, old verifier or Lean
source is changed.

## Statement on one ordinary permutation

Let S={2^a 3^b:a,b>=0}, and let ell(h) be the least number of elements of
S summing to the positive integer h. Fix 0<beta<1 and eta>0. Set

    w(h)=beta^ell(h)-eta,
    K(h)=sum_(d|h,d in S) d*w(h/d),
    V(x)=sum_(i<j,x_i>x_j) K(j-i).

There is a finite constant C(beta,eta), independent of N, such that

    V(x)<=C(beta,eta) N                              (CF1)

for EVERY ordinary permutation x of length N. In particular all divisor
frames share a single linear upper capacity even with frame weight d.
When g is smooth, every quotient g/d is smooth and

    K(g)=(beta-eta) A(g),
    A(h)=sum_(d|h,d in S) d,
    smoothpart(h)<=A(h)<=3 smoothpart(h).             (CF2)

Thus a true global unit exchange at smooth physical gap g drops this
same potential by exactly K(g), of order g if beta>eta. This last fact
uses that a unit exchange changes only its own physical inversion edge;
it does not assert positivity for a nonunit exchange or for foreign
frame changes.

## Short sumsets and negative capacity

Choose a finite integer L>=1 with beta^(L+1)<=eta/2, and let

    F={h>=1:ell(h)<=L}.

The elementary bound |F intersect[1,t]|<=C_L(1+log t)^(2L) follows by
counting at most L smooth summands. Multiplication by a smooth number
preserves membership of F. Hence if h is outside F, EVERY quotient h/d
is outside F and

    K(h)<=-(eta/2) A(h).                              (CF3)

Writing p(h)=max(K(h),0), positivity implies h in F, and the actual
positive coefficient has the useful frame decomposition

    p(h)<=sum_(h=ds, d smooth, s in F) d.             (CF4)

The proof uses weighted fractional decompositions of a positive lag
into two negative lags. It neither allocates independently maximized
frame inputs nor requires globally fresh negative lags.

## A uniform balanced-pair lower bound

Write d_h=2^v2(h) 3^v3(h), and tau(d)=(v2(d)+1)(v3(d)+1).
For large h put T=h/(log h)^(2L+3). For an integer u define

    q_h(u)= A(gcd(u,h))

if all of the following hold: h/3<=u<=2h/3; both u,h-u are outside F;
and the smooth part e of gcd(u,h) satisfies e<=T. Otherwise set q_h(u)=0.
Here A ignores nonsmooth factors, so A(gcd(u,h))=A(e). The function is
symmetric under u<->h-u. Put Q_h=sum_u q_h(u). Then, uniformly in ALL
valuations of h, there are constants c>0 and h_0(L) such that

    Q_h>=c h tau(d_h),  h>=h_0.                       (CF5)

To check the boundary cases, fix a divisor e=2^a3^b of d_h. The condition
that the smooth part of gcd(u,h) is exactly e imposes divisibility by e,
and additionally excludes divisibility by 2 and/or 3 in u/e only when
the corresponding exponent of e is strictly below that of d_h. This
is a union of residue classes modulo at most 6e, of density at least
1/(3e). In the balanced interval it therefore supplies at least
h/(9e)-O(1) integers. For e<=T this is >=c_0 h/e once h is large.
Their weights A(e)>=e give >=c_0 h total for EACH such divisor.

If d_h<=T all tau(d_h) divisors are retained. Otherwise an excluded
divisor e>T corresponds to a smooth complementary divisor

    d_h/e < d_h/T <= (log h)^(2L+3).

There are only O_L((log log h)^2) such divisors. But d_h>T entails
log d_h>=log h-O_L(log log h), and tau(d_h)>=c_1 log d_h. Hence at
least half of the divisors remain for all sufficiently large h,
including cases with v2(h)=0 or v3(h)=0.

Finally remove u or h-u belonging to F. There are O_L((log h)^(2L))
such integers, each of retained weight at most A(e)<=3T. Their total
weight is O_L(h/(log h)^3), so they cannot destroy the preceding
c h tau(d_h) lower bound. This proves CF5 without a density assumption
on any rational S-unit layer.

## The reciprocal divisor count in a multiplicative interval vanishes

For X>0 define

    R(X)=sum_(d smooth, X<=d<=2X) 1/tau(d).

It is uniformly bounded, and

    R(X)=O(log log X/log X) ->0 as X->infinity.        (CF6)

Indeed write d=2^a3^b and A_0=floor(log_2 X). For each a the permitted
b-interval has length log 2/log 3<1, so there is at most one b. For
0<=a<=A_0, any permitted b satisfies

    b+1>=c(A_0-a+1).

The possible extra a=A_0+1 contributes O(1/(A_0+1)). The other terms
are bounded by

    C sum_(a=0)^A_0 1/[(a+1)(A_0-a+1)]
      = 2C H_(A_0+1)/(A_0+2).

Bounded X has only finitely many possible d, proving the uniform bound.
The same assertion holds for any fixed multiplicative interval width,
by covering it with finitely many factor-two intervals.

The short-sumset bound also gives

    sum_(s in F) 1/s < infinity.                     (CF7)

Combining CF4, CF6 and CF7 yields

    E(H)=sum_(h in [H,2H]) p(h)/(h tau(d_h)) ->0.     (CF8)

In detail, substitute h=ds in CF4 and use tau(d_h)>=tau(d):

    E(H)<=sum_(s in F) (1/s) R(H/s).

Every fixed s has R(H/s)->0, the summable dominating bound follows
from CF6-CF7, and dominated convergence applies. This can also be made
effective by splitting s<=sqrt(H) and s>sqrt(H), using the elementary
polylogarithmic counting bound on F; no ineffective external theorem
is used.

## Fractional absorption of every large positive coefficient

Let D_h count the ordinary inversions of x at physical lag h. For
u+v=h, ordinary three-site transitivity gives

    D_h<=D_u+D_v.                                    (CF9)

For every positive h>=h_0, multiply CF9 by p(h)q_h(u)/Q_h and sum u.
The coefficient received by a fixed negative lag t is, using symmetry,

    B(t)=2 sum_h p(h)q_h(t)/Q_h.

Only h in [3t/2,3t] can contribute. Also q_h(t)<=A(t), since the
smooth part of gcd(t,h) divides that of t. CF5 therefore gives

    B(t)<=C A(t) sum_(h in [3t/2,3t]) p(h)/(h tau(d_h))
         =o(A(t)).                                   (CF10)

By CF8, choose M so large that B(t)<=(eta/2)A(t) for all t>=M.
Process only positive h>=3M; balanced summands then automatically
have t>=M. Every used summand is outside F by definition of q, so
CF3 absorbs its entire received coefficient. The positive coefficients
at h<3M contribute at most

    N sum_(h<3M) p(h),

a finite constant times N. All other unused negative coefficients may
be discarded in an upper bound. This proves CF1.

The argument uses the same D_h from the one original x at every step;
there is no per-frame initialization and no independent threshold
maximum. CF5 and the balanced restriction are essential: without
balanced summands one fixed negative lag could receive contributions
from infinitely many larger dyadic scales.

## What remains to pay

This is a static initial bank for a concrete signed potential. A full
sort has terminal V=0. A unit exchange at a smooth gap has the large
positive credit CF2, but a nonunit exchange can transport inversions
between many divisor frames, including frames not dividing its gap.
No bound on that actual foreign production is proved here. Applying
CF1 as if every move dropped V, or dropping negative endpoint stock
at intermediate checkpoints, would be invalid. The next obligation is
an actual full-pass/whole-word production estimate strong enough to
turn this shared capacity into an unweighted asymptotic improvement.
