# Exact output of one periodic runner fold, including its phase and tie identities

2026-10-28. A closed formula for the real scalar fold needed in the
low-subdigit postrow analysis. It is a direct order-statistic calculation,
not a new global Shellsort rate. Its application to a multidigit row
requires proving that the current conditional runner really has this
period; no free separability after changing frames is asserted.

## QF1. The actual affine-periodic runner

Index one bi-infinite runner by k in Z, with raw keys

    x_k=g*k+f_(k mod M),  g>0, M>=1.

Here g is the physical spacing in a slope-one source. Original key k
has tie identity k; equal raw values are ordered by that ORIGINAL
identity, which travels with the key. Put L=gM and, for u=0,...,M-1,

    q_u=floor((g*u+f_u)/L),
    r_u=g*u+f_u-L*q_u,       0<=r_u<L,
    b_u=u-M*q_u,
    K=sum_u q_u.                                  (QF1)

Sort the M pairs (r_u,b_u) lexicographically, and call the ordered pairs
(r_[j],b_[j]), j=0,...,M-1. Distinct original indices make these pairs
distinct even when some raw residues coincide. Define

    Z_k=L*floor(k/M)+r_[k mod M],
    I_k=M*floor(k/M)+b_[k mod M].                   (QF2)

The actual zero-flux complete runner sort has output

    y_k=Z_(k+K),  original_id_at_k=I_(k+K).          (QF3)

## QF2. Proof of the alignment, not just the sorted multiset

The input family u+M*z has raw value r_u+L(z+q_u) and original identity
b_u+M(z+q_u). Thus QF2 enumerates exactly the same bi-infinite keys in
sorted order. Any increasing enumeration differs by an integer index
shift. Its average height relative to g*k before applying a shift is

    (sum r_u-g*M*(M-1)/2)/M.

The original mean height is sum f_u/M. Their difference is g*K by QF1.
Shifting the sorted enumeration by K changes its mean height by exactly
g*K. Complete insertion has zero net positional flux per period: its
right and left inversion partners pair as periodic edge orbits. It
therefore preserves the mean height. This forces precisely the shift
K in QF3. It also preserves the average original-index displacement:
sum b_u/M=(M-1)/2-K, so the same K restores that mean to zero.

Equivalently one may use the actual destination k+R_k-L_k, counting all
entry inversions including original-index tie comparisons. The finite
interior complete sort stabilizes to that zero-flux periodic map. QF3
is therefore an actual endpoint statement, not a choice of a convenient
translated sorted array.

## QF3. Sharp conditional amplitude bound and preserved mean

Let h_k=y_k-g*k. Then h is M-periodic and

    sum_(k<M) h_k=sum_(u<M) f_u,
    max h-min h <=g(M-1).                          (QF4)

For the amplitude bound it suffices to examine QF2 without its index
shift, which only cyclically permutes heights and adds a constant.
For 0<=j<l<M, the difference of its heights lies in

    [-g(l-j), L-g(l-j)),

because 0<=r_[l]-r_[j]<L. Both its possible absolute bounds are at most
g(M-1). This proves QF4, including repeated raw residues. The bound is
sharp when every residue r_u is equal: the output heights over a period
then form a descending arithmetic segment of range g(M-1).

For a phase-shifted signed sawtooth f_u=epsilon*a*((u+phi) modM),
epsilon in {-1,+1}, the preserved mean is epsilon*a*(M-1)/2, independent
of phi. Its initial range is a(M-1), while the true output range is at
most g(M-1). The precise residual shape and tie identities are supplied
by QF1--3; they are not generally another linear sawtooth.

## QF4. Exact use and the current whole-history limitation

The highest active low-M subdigit of the SD/WF fields has a scalar
conditional runner of this form, after fixing its lower coordinates.
QF3 can therefore be used with its actual phase and spacing. After a
frame change, the phase can depend on lower full digits. Conditional
means remain controlled, but the residual shapes may retain those
dependencies. Applying QF4 independently to every subsequent digit
without proving its conditional period would be invalid.

In particular an amplitude contraction by R at a current spacing g
does not imply that later stages are cheap: the next physical spacing
may shrink by the SAME factor R. QF3 must be composed with the real
unit change and actual anchor, not replaced by a fresh mean-centered
sawtooth. Neither global reactivation nor its exclusion is proved here.

The standalone checker compares the closed formula against independently
counted complete-runner inversion destinations, including raw ties and
their carried original identities. It checks mean, zero flux and the
sharp amplitude bound for arbitrary finite integer phase profiles as
well as positive/negative sawtooths. These checks instantiate QF1--4;
they are not an all-input Shellsort complexity argument.

## QF5. Exact resonance and the detuning boundary

For the positive sawtooth f_u=a*u, let a=K*g with K a nonnegative
integer and put d=gcd(K+1,M). Its raw residues are the multiples
0,g*d,...,g*(M-d), each repeated d times. QF2 therefore has raw
height -g*(j mod d), before the common index shift and constant.
The EXACT output height range is

    range(height_after)=g*(d-1).                 (QF5)

For M a power of two and K even, d=1 and the output height is CONSTANT.
Its value, fixed by mean conservation, is K*g*(M-1)/2. Thus the general
O(gM) amplitude upper is not a lower bound: a large input wave can
disappear completely under one real pass.

There is an equally exact detuned version. Suppose K is even, M is a
power of two, and

    a=K*g-epsilon,  0<=epsilon*(M-1)<g.

Put v_u=((K+1)u mod M). These are all distinct. Their perturbed raw
residues are g*v_u-epsilon*u: they remain in [0,gM), and their ordering
is still the ordering of v_u, because the perturbation is smaller than
the gap g between adjacent unperturbed residues. Let u_j be the inverse
permutation v_(u_j)=j, and let

    K0=sum_(u<M)floor((K+1)u/M)=K*(M-1)/2.

The integer quotients remain unchanged. QF3 gives the entire actual
output height, with its correct zero-flux phase:

    h_k=g*K0-epsilon*u_((k+K0) mod M),
    range(h)=epsilon*(M-1).                       (QF6)

In the pure unit-frame SD wave with a=K*H and g=H+r, epsilon=K*r.
When K*r*(M-1)<g, its exact height range after the pass is K*r*(M-1),
compared with the original K*H*(M-1). For r=1 this is a factor H,
much stronger than the general factor-R estimate. This observation was
first flagged by the lower lane; QF6 is the explicit residue-quantile
derivation and its precise coprimality/phase conditions.

For a general odd-frame wave on a physical runner, the digit increment
may be an arbitrary unit modulo M. Then f_k=a*((omega*k+phi) mod M),
and QF1--3 still apply, but QF5--6 cannot be reused with omega=1 unless
that equality is established. Likewise a multidigit conditional residual
can obstruct this scalar resonance. Neither this resonance nor a generic
large residual is assumed uniformly along the rotating word.

## QF7. Exact actual move count from the quotient and residue permutation

The quantile formula also gives the complete inversion fee without
enumerating a number of partner distances proportional to the height
range. Let the entry original identities now be I_u=u+z_u,
with I_(u+M)=I_u+M; z is the actual carried identity displacement from
earlier passes, not a reinitialized tie order. Use the pairs

    (r_u,b_u)=(g*u+f_u-L*q_u, I_u-M*q_u)

in QF1. Let pi_u be the zero-based lexicographic rank of this pair.
Distinct named keys make these M pairs distinct. The exact move count
per original runner period is

    W=sum_(0<=u<v<M) |q_v-q_u-1_(pi_v<pi_u)|.     (QF7)

The actual destination index of the original key at runner index u is

    dest(u)=M*q_u+pi_u-sum_v q_v.                 (QF8)

If original identities along the physical runner have slope g rather
than one, replace I_u-M*q_u by I_u-gM*q_u. All other formulas are
unchanged. This is an identity scaling, not numerical reranking during
the execution.

To prove QF7 fix u<v. Periodic edge orbits between these two phase
classes have representatives (u,v+kM), k>=0, and (v,u+kM), k>=1.
Compare their raw values and then their carried original identities.
Writing d=q_v-q_u and b=1_(pi_v<pi_u), enumeration of those two rays
gives exactly |d-b| inverted pairs: when d<=0 only the first ray can
contribute, with -d+b inversions; when d>=1 only the second contributes,
with d-b. The lexicographic residue order treats coincident raw residues
correctly. Same-phase pairs are increasing and contribute zero. Summing
the disjoint phase-pair orbit classes proves QF7. QF8 follows because
this particular key occurs at index M*q_u+pi_u in QF2, whose zero-flux
alignment subtracts sum q.

For a general physical period P and real gap g, split into gcd(P,g)
runner cycles, each of length P/gcd(P,g). Apply QF1--3 and QF7 within
each ACTUAL cycle with the proper affine raw and identity slopes, then
sum. No assumption of one low-subdigit period is needed if the full
true saved period P is used. This gives an exact route to long-history
verification without replacing the nonadditive field by a fitted wave.
It remains an endpoint/fee formula, not an upper bound on the total
fee of an arbitrary schedule.
