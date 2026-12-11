# A constant binary bank and linear global-rank-span critical bank

2026-10-19, root synthesis of global_construction_oct19's binary hook
idea and joint_history_oct19's critical fractional absorption. All-size
static capacity, not an actual full-history complexity upper. Foreign
production remains unpaid. No Lean verification or registration.

Use the INTEGER-length critical kernel from
scratch-joint-history-oct19-critical-frame-capacity.md:

    S=<2,3>, ell(h)=minimum number of positive S-summands equal to h,
    w(h)=beta^ell(h)-eta,
    K(h)=sum_(d smooth,d|h) d*w(h/d),
    A(h)=sum_(d smooth,d|h) d.

Fix beta,eta with 0<eta<beta<1. Let F={ell<=L}, with L fixed and
beta^(L+1)<=eta/2. Then F has a polylogarithmic counting function and

    h outside F => K(h)<=-(eta/2)A(h),  A(h)>=1.     (BC1)

The critical fractional proof applies with an ARBITRARILY SMALL
fixed received fraction, by increasing its constant threshold. In
particular, take its large-positive absorption load at most
(eta/4)A(t), instead of (eta/2)A(t). Thus for EVERY ordinary array,
and equally for a binary array, it proves the stronger residual bound

    sum_h K(h)D_h
      <= sum_(h<J) p(h)D_h
                    -(eta/4)sum_(h outside F)A(h)D_h,
    p(h)=max(K(h),0),                               (BC2)

for a finite constant J. No integrality or distinctness of the key
values is used in physical-lag transitivity or fractional absorption.
This explicit leftover negative mass is essential to the following
improvement.

## Binary inputs have only constant positive capacity

Let b be ANY finite binary string, not assumed balanced. Write r for
the number of adjacent 10 descents. For each physical distance h,

    D_h(b)<=h*r.                                    (BC3)

Every inverted pair crosses at least one adjacent 10 boundary, and
at most h pairs of fixed distance h cross any fixed boundary. Therefore
the positive short-lag term in BC2 is at most

    B*r,  B=sum_(h<J) h*p(h).

Let Z=sum_(h outside F)D_h(b) be its total number of hole inversions.
We need a lower bound on Z that uses r, not the string length.

Because F is uniformly zero-density, choose a constant J0>=16 with
#(F intersect[1,t])<=t/8 for all t>=J0. Process every f in F, f>=J0,
in increasing order and choose DISTINCT globally fresh lags u,v
outside F with u+v=f. The usual fresh-pair construction succeeds:
the forbidden set has at most three times #(F intersect[1,f]) elements,
so fewer than f-1 choices fail by u or v forbidden or by u=v.

Transitivity, summed over these fresh pairs, gives

    sum_(f in F,f>=J0)D_f(b)<=Z.

The short F-lags are bounded by C0*r using BC3. Hence the FULL binary
inversion count I satisfies

    I<=C0*r+2Z,  C0=sum_(f in F,f<J0) f.            (BC4)

On the other hand

    I>=r(r+1)/2.                                   (BC5)

Indeed select the 1 and 0 defining each of the r adjacent descents,
in physical order. The selected 1 at descent i precedes each selected
0 at descents j>=i; these are r(r+1)/2 DISTINCT inverted pairs.
Combining BC4 and BC5 gives

    Z>=r(r+1)/4-(C0/2)r.

Insert this and A(h)>=1 into BC2:

    sum_h K(h)D_h(b)
      <= [B+eta*C0/8]r-eta*r(r+1)/16
      <= C_binary,                                 (BC6)

where C_binary is finite and independent of string length, population,
and placement. The r=0 case is zero. The potential can be negative;
BC6 is a uniform UPPER capacity only.

This proof includes the CRITICAL frame weight d. The simpler sufficient
condition sum_(h in F)K_+(h)/h<infinity is not required: the critical
fractional absorption leaves the negative reserve needed in BC2, and
a separate UNWEIGHTED sparse-F cover proves BC4.

## Coarea now costs N, rather than N squared

Let x be an ordinary permutation of ranks 0,...,N-1, and define
b_tau(i)=1_(x_i>tau) for tau=0,...,N-2. The exact identity

    (x_i-x_j)_+=sum_tau b_tau(i)[1-b_tau(j)]

gives, with the SAME kernel K at every threshold,

    Xi(x):=sum_(i<j)K(j-i)(x_i-x_j)_+
           =sum_tau sum_h K(h)D_h(b_tau).

Applying the constant bound BC6 to these ACTUAL threshold strings yields

    Xi(x)<=C_binary*(N-1)=O(N).                     (BC7)

The threshold sum is exact on one input. Unlike applying an O(N)
binary cap N times, it has no extra N factor. No rank compression,
independent maxima, or extra input is introduced.

Equivalently this is a common linear initial upper capacity for ALL
physical smooth divisor frames with weight d AND ORIGINAL GLOBAL
NUMERIC RANK-SPAN fees:

    Xi(x)=sum_(d smooth) d
      sum_(i<j,d|(j-i)) w((j-i)/d)(x_i-x_j)_+.

At an actual smooth-gap exchange of original numerical span delta,
the own pair has credit K(g)*delta=(beta-eta)A(g)*delta, comparable
to g*delta. This is the gross own-pair term, NOT its net change.
The full four-region rank-lifted identity in
scratch-root-oct19-critical-signed-frame-capacity.md applies with
phi(delta)=delta; all remaining terms must be kept.

Every exact-lag global-rank-span inventory L_(h,0) is monotone under
complete gap passes (§504), but Xi has signed physical coefficients.
Thus negative coefficients can create positive Xi production when
their monotone inventories dissipate. The linear initial upper does
not license discarding that production, restarting the bank at every
node, or asserting an O(N) weighted movement upper. The actual next
obligation is the signed full-history production estimate strong
enough to change the final asymptotic order. Main goal stays ACTIVE.

## Stieltjes coarea permits position-dependent rank excess

BC6 holds for arbitrary binary strings, without permutation assumptions.
Thus for ANY finite real array y, integrating its actual binary threshold
strings over the interval [min y,max y] gives

    sum_(i<j) K(j-i)(y_i-y_j)_+
       <=C_binary*(max y-min y).                    (BC8)

This is a finite Stieltjes/ordinary threshold integral; signed K causes
no interchange difficulty since the physical pair sum is finite. For
an ordinary rank permutation x and any fixed c>=0, take y_i=x_i+c*i.
Then

    sum_h K(h) sum_i(x_i-x_(i+h)-c*h)_+
       <=C_binary*(c+1)(N-1).                     (BC9)

Thus the joint critical bank also admits physical-distance-dependent
numeric threshold r_h=c*h. No separate bound for N thresholds or N
physical lags is summed. For each fixed lag h its hinge is monotone
under every COMPLETE pass (§504 applies with r=c*h). Own matching
gap g has thick-pair credit K(g)*(delta-c*g)_+; this is only one part
of its actual net change. Signed negative-lag depletion remains in the
full history, so BC9 is a useful thick/thin initial bank and not a
complexity upper.

The same argument works with any deterministic real position profile
q_i by taking y_i=x_i+q_i and paying its ACTUAL total range. It does
not authorize a new time-dependent profile for free, or treating y as
an actual Shellsort orbit under permutation of the x keys.
