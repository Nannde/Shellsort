# A sharp linear-arity bound for a dense neighboring pass

2026-10-11. Root independent continuation. This is a uniform all-input
positive theorem, not merely a periodic witness computation. It gives
exact asymptotic move/comparison constants for one pass and for the
nonterminal part of a dense arithmetic column. It does not establish
the unrestricted optimum. No Lean verification or priority claim.

## 1. Uniform theorem, including noncoprime gaps

Let r>=2, q>=1 and t>=1 be integers, let p=q+tr, and write

    g=gcd(r,q), m=r/g.

If

    q>=t(r-g),                                          (DA1)

then every N-key array simultaneously r-sorted and p-sorted obeys

    W_q <= floor[N(m-1)/2],
    C_q <= floor[N(m-1)/2]+(N-q)_+.                      (DA2)

The leading move coefficient(m-1)/2 and comparison coefficient(m+1)/2
are sharp for every fixed admissible parameter choice with q fixed
and N tending to infinity. For m=1 the pass is already inert; its
comparison coefficient is1 as usual. No divisibility condition on N
is needed for the bounds.

For coprime r,q, this gives the linear-in-r bound N(r-1)/2, improving
the quadratic-in-r consecutive certificate where it would otherwise
be used. The hypothesis permits some p/q greater than2 as well: it
is an arithmetic semigroup condition, not just a ratio<2 assertion.

## 2. Every large lag in the current chain is already ordered

Split into the g physical residue chains. In their coordinates, put
q'=q/g and p'=p/g=q'+tm. The retained directions are m and p', and
DA1 is q'>=t(m-1).

For any integer ell>=m write ell=am+d, a>=1, 0<=d<m. Then

    ell*q'=d*p'+m*(a*q'-dt).                             (DA3)

The final coefficient is nonnegative, since a*q'>=t(m-1)>=dt.
Thus every positive q'-chain distance ell>=m is in the retained
semigroup. In particular, the array in EACH actual q-chain is sorted
at local distances m,m+1,...,2m-1, not merely at m and m+1.

If m=1 all q comparisons are ordered immediately. Otherwise apply
the half-genus quadratic lemma295 with modulus m and its parameter
equal to1. It gives at most floor[n(m-1)/2] inversions on each actual
q-chain of length n. Summing floors proves DA2 for all finite N.

For clarity, the short potential argument is as follows. Read ranks
in that local m-sorted chain, with residue counts a_i and b_i=ma_i+i.
Use Psi=-sum_(i<j)(b_i-b_j)^2/(4m²). On a legal color0 edge, all
n_i=a_i-a0 lie in[-1,1], by the two retained local directions m+i
and m+(m-i), using the post-increment state for the lower bound.
Hence G0=sum(n_i)_+ <=(m-1)/2+sum n_i/2=(m-1)/2+DeltaPsi.
Spatial symmetry handles the other colors; terminal and initial
potentials agree exactly. This is a proof on every actual rank path.

## 3. An explicit sharp source and its nonidentity output

First suppose gcd(r,q)=1 and m=r>=2. Put c=(r-1)/2 and
s=q^(-1)i mod r. Define

    X(i)=i+(q+1)(c-s).                                  (DA4)

The keys are integers: if r is even then q is odd. Its residue map
has slope-1 after indexing i mod r by q*s, so it is an affine
bijection of period r and mean displacement zero.

At gap p=q+tr the phase advances by1. For nonwrap phases the value
increase is p-(q+1)=tr-1>0; the wrap increase is positive as well.
Thus X is both r-sorted and p-sorted. In q-chain coordinates,

    X(qs)=C+r-1-s, C=(q-1)(r-1)/2, 0<=s<r,
    X(q(s+r))=X(qs)+rq.                                 (DA5)

Each period is a reversed block of r consecutive numerical ranks,
with no inversion between blocks. Its complete q-sort has exact
output

    Y(i)=i+(q-1)(c-s),                                  (DA6)

and performs choose(r,2) moves per full r-site block. DA6 is usually
not identity. This gives the missing positive-cost output fiber even
in the dense situation where302 proved the identity fiber rigid.

Restrict X to N consecutive physical positions. On every q-chain
there are complete blocks and at most two truncated end blocks.
Removing their at most2(r-1)q sites leaves all complete-block costs.
Therefore

    W_q >= N(r-1)/2-q(r-1)^2.                            (DA7)

The source is valid for every N; a negative lower is harmless.
For general g, apply this construction with r replaced by m and
q replaced by q' separately inside each of the g physical chains,
giving distinct global keys by multiplying by g and adding the chain
residue. Their lengths may differ. Summing DA7 gives

    W_q >= N(m-1)/2-q(m-1)^2.                            (DA8)

This matches the leading constant in DA2 without assuming that two
different stage maxima can occur together.

For comparisons, each q-chain of an r-sorted input consists of m
increasing residue subsequences. There are at most m-1 nonroot strict
minimum records per q-chain. Therefore, for N>q,

    W_q+N-mq <= C_q <= W_q+N-q.                          (DA9)

Together with DA8 this proves the sharp comparison coefficient.
Equal keys can be handled by stable increasing physical-index ranks;
the assertions are stated for distinct keys throughout the verifier.

## 4. Exact leading cost of the whole dense arithmetic prefix

Fix r>=2 and L>=2. Let q_j=1+jr and P=q_L. On the entire entry class
Fix(r) intersect Fix(P), execute the prefix

    q_(L-1), q_(L-2), ..., q_1.                         (DA10)

At every actual stage q_j, j>=1, the previous anchor is
p=q_(j+1)=q_j+r. Here g=1,t=1 and q_j>=r+1>r-1, so DA2 applies.
It gives the uniform upper

    W_prefix <= (L-1)N(r-1)/2.                          (DA11)

The common alternating-amplitude source302 is simultaneously valid
for every stage of this same prefix. With r,L fixed, its finite
boundary error is O_(r,L)(1), and its asymptotic move density is
(L-1)(r-1)/2. Thus

    lim_(N->infinity) max W_prefix/N=(L-1)(r-1)/2,
    lim_(N->infinity) max C_prefix/N=(L-1)(r+1)/2.        (DA12)

This is an exact all-input worst leading coefficient for a complete
dense prefix, not just a lower source or a sum of unattainable upper
maxima. All passes in the prefix are retained. The final gap1 has
q=1<r-1 for r>2 and is outside this linear bound; its correct prior
upper remains the cubic r/(r+1) bound. It must not be included for
free in DA12.

The same reasoning applies to any convex congruence-1 chain from302
whose charged stages also satisfy q_j>=((q_(j+1)-q_j)/r)(r-1).
It gives a matching leading bound for those consecutive charged
stages; the source, entry conditions and fixed finite-chain scope
must all be retained.

## 5. Use and limits

DA3 supplies a simple inexpensive local test: a dense previous anchor
can force all long current-chain inversion lags to disappear. The
remaining finite rank congestion has an explicit quadratic potential
and a sharp linear cost. This is a useful positive alternative to
charging every pass with a quadratic arity bound.

DA12 also shows the temporal limit: paying this sharp linear amount
at every dense stage is simultaneously possible, on outputs which
keep changing. A global improvement must reduce the number of such
costly stages, change the retained constraints, or establish a true
history-dependent total bound. Neither the local test nor the exact
arithmetic-prefix coefficient settles the arbitrary-gap optimum.

Exploratory LPs for a few small rank-count graphs suggested this
linear coefficient. The proof above uses only DA3 and the established
quadratic rank inequality, for arbitrary parameters. The verifier
does not use LP output as a certificate or extrapolate from it.
