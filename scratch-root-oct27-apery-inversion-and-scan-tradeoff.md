# Exact semigroup image price and an all-word scan/move tradeoff

2026-10-27. Root integrates the new Apéry specialization AR with explicit
whole-word accounting. The logarithmic lower order below is classical,
not a claim of a new matching Shellsort bound. The Bernoulli distance-set
mechanism was already developed in the project's Oct14 density-grid
note; AR's useful specialization is exact Apéry distances and all finite
lengths, including the reverse-minimum-gap supplement.

Dependencies:
`scratch-agent-oct27b-lower-apery-random-subset-source.md` (AR1--10),
`scratch-root-cayley-density-grid-finite-source-approximation.md` (prior
cyclic ball/density-grid mechanism). Root independently checked AR's
overlap averaging, directed feasibility, periodic inversion counts,
finite phase window, and all small-length cases. No old audits rerun.

## IS1. Every cofinite retained image has a nearly genus-sized hard source

Let S be a numerical semigroup of multiplicity m>=2 and genus G, and
let J=ceil(log_2 m)+1. For an ordinary length-N permutation define

    B_N(S)=max {Inv(x): x holds every gap in S}.

AR1 and the elementary missing-distance upper give, for every N>=2,

    N min(N,G)/(2048J) <= B_N(S)
       <= sum_(d notin S,1<=d<N)(N-d)
       <= N min(G,N).                              (IS1)

For the lower, AR1 uses min(N,F+m); since every positive hole is at
most F, G<=F<F+m. For the upper, each inverted pair must have a hole
as its physical distance, and there are exactly N-d pairs at distance d.
The maximizer is one ordinary input; the upper sum is not assumed
simultaneously attainable. Gap1 insertion on that input makes exactly
Inv(x) successful shifts. Thus IS1 approximately characterizes the
worst actual final-pass move stock of ANY such retained image, within
a logarithmic factor, without choosing a different source per hole.

This is an image statement. It does not say that a given paid prefix
pushes a specified input distribution onto that maximizing state, or
that this stock is a lower bound for every following word's cost.

## IS2. A finite certificate for any complete fixed word

Let w be any legal fixed word that sorts all length-N ordinary inputs,
with arbitrary order and repetitions. Choose integers

    2<=beta<=ell<=N,
    S=< {g in w: beta<=g<ell}, ell, ell+1 >.

This S is numerical regardless of the gcd of the scheduled subset. Its
multiplicity is at least beta and at most ell. AR's source, copied into
increasing rank blocks of length ell, initially holds every scheduled
gap >=beta. Complete gap sorts preserve all held orders, so these
large passes remain inert through the ENTIRE word, even if smaller
passes are interleaved before them. Every successful shift that remains
is a transposition at distance below beta, removing fewer than2beta
ordinary inversions. Hence

    max_x W(w,x)
       >= N min(ell,F(S)+m)/(8192 J beta).          (IS2)

The adjoined ell and ell+1 describe original-source order properties;
they are not actual passes or unpaid acquired prerequisites. The input
depends on the given whole word and chosen window, and is then fixed
through its full history. Lower bounds from different windows must not
be summed without a separate simultaneous-source argument.

Let r count the DISTINCT gaps of w in [beta,ell), and let
k=floor((ell-1)/beta). If

    binom(k+r,r)<beta,                             (IS3)

there are fewer than beta<=m represented values below ell, so not all
m Apéry representatives can be below ell. Thus F+m>=ell, and

    max_x W(w,x)
       >= N ell/[8192 beta(ceil(log_2 ell)+1)].     (IS4)

This finite condition needs no large-generator asymptotic hypothesis.
Repeated gaps do not increase r, while all their actual scans still
contribute to the word's cost.

## IS3. A concrete move lower in terms of distinct small gaps

Put L=floor(log_2 N)>=64. Let P be the number of distinct gaps of w
strictly below sqrt(N). Sorting every input requires gap1 somewhere,
so P>=1. Assume

    P <= (L/64)^2.

Set t=ceil(sqrt(P)), a=floor(L/4), and u=floor(L/(16t)). Then
t<=L/32 and u>=2. Consider the t disjoint windows

    [beta_j,ell_j)=[2^(a+ju),2^(a+(j+1)u)),
    j=0,...,t-1.

Every window lies below sqrt(N), since a+tu<=5L/16<L/2. Some window
contains r<=P/t<=t distinct scheduled gaps. For that window k=2^u-1.
The coefficient count satisfies

    binom(k+r,r) <= (k+1)^r =2^(ur)
                  <=2^(ut)<=2^(L/16)<2^a<=beta_j.

The first bound simply places each of r coefficients in0,...,k,
overcounting those with total above k. It also holds when r=0.
Apply IS4 and use ceil(log_2 ell_j)+1<=L+1:

    max_x W(w,x)
       >= N 2^u/[8192(L+1)]
       >= N 2^(L/(32t))/[8192(L+1)].               (IS5)

All inequalities include the integer rounding. This is a successful-
shift lower on a single ordinary input, not a network-comparator count.

## IS4. All scans, long gaps, and the classical logarithmic order

Let B(w)=sum_(g in w)(N-g) be the exact scan count. Each of the P
distinct small gaps appears at least once, and N-sqrt(N)>=N/2, so

    B(w)>=P(N-sqrt(N))>=NP/2.                      (IS6)

No N-per-pass charge is assigned to gaps near N. Duplicates and all
other gaps only add their actual nonnegative scan count. Actual key
comparisons always satisfy C(w,x)>=B(w) and C(w,x)>=W(w,x).
Therefore, in the range of IS5,

    max_x C(w,x) >= max{ NP/2,
       N*2^(L/(32ceil(sqrt(P))))/[8192(L+1)] }.
                                                               (IS7)

Equivalently take the maximum of IS5 and IS6.
If P>(L/64)^2, scans already give Omega(NL^2).

Optimizing the two alternatives gives the known all-word order

    max_x C(w,x)=Omega(N (log N/loglog N)^2),

and the same lower for TOTAL. For example, if P is at least a sufficiently
small constant times (L/log L)^2, scans suffice. Otherwise the exponent
in IS5 is at least4log_2 L for sufficiently large N; its move lower
exceeds the required order. Finitely many smaller sizes are absorbed
in the constant.

The principal result here is the explicit finite IS2--7 certificate
with actual moves, exact scans, arbitrary order and repetitions. The
last asymptotic order is NOT an improvement over the classical Poonen
lower. In particular it does not match Pratt's worst-case upper and
does not justify ending the main research objective.

Fresh finite verification in
`verify_root_oct27_apery_scan_tradeoff.py/.json` independently checks
4030 numerical windows by residue Dijkstra, including3181 successful
coefficient-count gates;253 arbitrary-order words with repetitions and
their exact scan sums;27 rounded parameter cases through65536-bit
size logarithms; and19 explicitly generated sparse-word window choices.
The script uses integer counts and exact binomial coefficients. The
ordinary-source construction and its literal history checks are supplied
by AR's separate fresh audit. Neither test set is a replacement for the
all-size proof or evidence of a better asymptotic order.
