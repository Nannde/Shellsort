# A true ordinary-input obstruction to sparse pointwise band drift

2026-10-27. This limits a specific derandomization of518. It is not a
lower bound on all Shellsort schedules. A fixed set of few gaps in one
scale can all be inert on an actual high-energy ordinary input. The
input can also genuinely hold h and h+1 if those are included in the
same simultaneous approximation.

## SB1. An exact simultaneous approximation with nonzero frequency

Fix h>=32 and a nonempty finite set G in [h,2h) of size m. Put

    P=floor(h/16),
    b=floor((P-1)^(1/m)).

Assume b>=2. Consider the P points indexed by j=0,...,P-1,

    ((j g mod P)/P : g in G)

in [0,1)^m. Divide the cube into b^m equal half-open boxes. Since
b^m<=P-1, two points lie in one box. Their index difference k obeys
1<=k<P and

    ||kg/P|| <=1/b for every g in G.               (SB1)

This is the elementary simultaneous Dirichlet pigeonhole argument;
no primality condition on P or probabilistic input is required.

## SB2. A zero-mean affine integer bijection fixed by every target gap

Set A=hb/4. For residues r mod P define

    f_r=||kr/P||,
    z_r=floor(A f_r/P),
    mu=sum_(r=0)^(P-1) z_r,
    v_r=P z_r-mu,
    X_i=i+v_(i mod P),    i in Z.                 (SB2)

The v_r are integers of mean zero. Moreover X_i mod P=i-mu mod P,
so X is a genuine bijection of the integers and X_(i+P)=X_i+P.
The triangle wave is1-Lipschitz on the circle. Hence for g in G,

    |v_(r+g)-v_r| <= A||kg/P||+P
                  <=h/4+P <=5h/16 < h <=g.

Thus X_(i+g)>X_i for every i. Every requested g-sort is inert; arbitrary
repetitions and arbitrary orders drawn from G are also inert. These are
strict value comparisons, not a tie-broken surrogate model.

## SB3. Its displacement variance is genuinely large

Let L=P/gcd(k,P)>=2. The multiset of f_r is repetitions of the complete
triangle-wave grid {||j/L||:0<=j<L}. Direct sums give

    Var(f)=(L^4+2L^2-3)/(48L^4),  L odd,
    Var(f)=1/48+1/(6L^2),         L even.

In particular Var(f)>=1/48. Write Pz_r=A f_r+e_r, where -P<e_r<=0.
The centered error has standard deviation at most P/2. Reverse triangle
inequality for the centered Euclidean norm therefore yields

    sqrt(Var(v)) >= A/sqrt(48)-P/2 >= A/(2sqrt(48)),
    Var(v) >= A^2/192 = h^2 b^2/3072.              (SB3)

For the second inequality use P/A<=1/(4b)<=1/8<1/sqrt(48).
There is no assumption that k is coprime to P; the formula explicitly
covers all possible nonzero frequencies, including order two.

## SB4. Transfer to one ordinary finite input, with no dynamics boundary

Put D=max_r |v_r|. Choose N a positive multiple of P with

    N>=max(2h,8D+4P).

Take X_0,...,X_(N-1) and rank-standardize these N distinct integers once,
obtaining an ordinary permutation x of0,...,N-1. Since all target gap
orders already hold, every real complete g-pass for g in G leaves x
unchanged. No periodic-to-finite evolution approximation is needed.

For an integer threshold y in [D,N-D], each residue's count of finite
raw values below y is its unclipped arithmetic-progression count. Thus

    #{0<=i<N:X_i<y}
      =sum_(r=0)^(P-1) ceil((y-r-v_r)/P)
      =sum_r ceil((y+mu-r)/P)-sum_r z_r
      =y+mu-mu=y.                                (SB4)

Consequently if 2D<=i<N-2D, then X_i lies in [D,N-D), and its finite
rank is exactly X_i. The ordinary displacement x_i-i therefore equals
v_(i mod P) on this entire interior. It contains complete periods of
total length at least N-4D-2P>=N/2. With Q(x)=sum_i(x_i-i)^2,

    Q(x)>= (N/2) Var(v) >= N h^2 b^2/6144.         (SB5)

This is one finite ordinary original input, simultaneously fixed by
every sampled gap. Its length is part of the construction and satisfies
the premise N>=2h of518. It does not claim that an equally strong
witness fits every preassigned N/h ratio.

## SB5. The support-size consequence and exact scope

Suppose a distribution supported on G, with any positive weights,
were claimed to obey for EVERY ordinary N>=2h and EVERY entry x

    E_g Q(F_g x) <= (1-delta)Q(x)+C N h^2,         (SB6)

where delta>0 and C are constants independent of h,N,x. On the input
above every F_g x=x. Equations SB5--6 force

    b^2 <=6144 C/delta.                           (SB7)

Since b=floor((P-1)^(1/m)), bounded b forces m=Omega_(C,delta)(log h).
In particular, neither a constant-size support nor m=o(log h) can
inherit518's pointwise constant contraction with O(Nh^2) noise.

To require the entry additionally hold h and h+1, perform SB1 on
G union {h,h+1}; both extra gaps lie in [h,2h). The same construction
is genuinely fixed by that acquired entry, and the denominator m merely
increases by at most two. Execute h,h+1 as an actual original prefix:
it is inert on this witness and its comparisons/scans remain paid.
This still does not accommodate an arbitrary large set of previously
held parent gaps for free; those add their own approximation constraints.

The result explains one obstacle to deterministic sparse band selection.
It does not exclude a method using stronger reachable-history conditions,
a changing cross-scale potential, direct actual-cost selection without
SB6, or a different output target. It does not prove a worst-case
complexity bound for general fixed words or change the positive
random-WORD and fixed-law-mean conclusions of518--519.

The global construction lane independently checked the residue
bijection, all orders, triangle-grid variance and finite-boundary
argument. The new checker `verify_root_oct27_sparse_band_drift.py/.json`
constructs24 exact ordinary witnesses, including acquired h,h+1 cases,
with71776 total keys. It executes144 actual repeated/nonmonotone passes;
all are inert, with233422 actual comparisons and the same number of
scans. It checks the exact interior rank identity and energy lower bound.
The all-size support lower follows from SB1--7, not extrapolation of
these finite examples.
