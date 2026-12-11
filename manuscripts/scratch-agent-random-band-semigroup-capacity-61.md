# Random phase choices make the static semigroup-capacity sum exceed budget

2026-10-11. Independent asymptotic proof. Shared manuscript and registered
verifiers unchanged. This concerns the prefix-semigroup UNIVERSAL UPPER
CERTIFICATE, not actual moves or actual worst-input comparisons. It shows
that the uniform-random phase route cannot prove sum U=O(B) for the
all-local drift-killer candidate. Actual sorting may cancel or route the
separately counted capacities, so no actual-cost lower is inferred.

## 1. The family and the capacity under study

Take N=2^A and the multiscale word of the all-local obstruction note.
For every dyadic M>=256, sample r_M distinct gaps from [M/2,M), with

    r_M=ceil(max(128,16 ln M/ln ln M)),

and add M/2,3M/4,M-1. Include all small gaps below 256 and sort the
distinct union decreasingly. A sampled phase is valid if

    sum_(g in G_M) dist(g,d Z)>d/4 for every 2<=d<=M/2.

Every full valid word has

    B_N=Theta(N A^2/ln A).                         (SC1)

For a current actual gap q, let S_q be the positive additive semigroup
of ALL preceding, hence strictly larger, word gaps. Define

    U_q=sum_(1<=ell q<N, ell q notin S_q)(N-ell q),
    U_N=sum_(q in Q) U_q.                          (SC2)

Preserved prefix sortedness proves W_Q(x)<=U_N on every original input.
Thus B_N+U_N is a legitimate universal comparison upper certificate.
The present result says this particular certificate is typically much
larger than B_N.

## 2. Precise random experiment and theorem

Fix valid phase sets at scales M<sqrt(N), in any manner. Independently
sample the phases M>=sqrt(N) uniformly without replacement. Then with
probability tending to 1 as A tends to infinity:

* every sampled high phase satisfies the drift-obstruction condition;
* for every random sampled gap q at those scales, its multiples
  2q,3q,...,Kq lie outside S_q, where K=floor(A/100).

Consequently, with probability tending to 1, the full word is a valid
all-local drift obstruction and

    U_N=Omega(N A^3/ln A),
    U_N/B_N=Omega(A)=Omega(log N).                  (SC3)

The same conclusion holds with probability tending to 1 conditional on
all high sampled phases being valid. In particular there are deterministic
valid choices with SC3. The theorem does not cover specially designed
nonrandom phase choices, and does not assert W=Omega(U_N).

## 3. Only O(A) generator labels can participate in a small multiple

Fix a phase M>=sqrt(N) and one labeled sample coordinate q in G_M.
Take 2<=ell<=K and suppose ell q has a positive representation by
preceding gaps. Every such generator exceeds q, so the representation
uses fewer than ell coins, in particular at most K coins. Every generator
is also at most ell q<KM.

Because q>=M/2, all relevant generator labels belong to the bands

    M,2M,4M,..., B<=2KM,

truncated at N. No lower band or small-gap baseline can participate.
There are at most log2 A+2 such bands. At sufficiently large A, uniformly
for sqrt(N)<=B<=N,

    r_B+3<=24A/ln A.                               (SC4)

For an explicit eventual bound, use A>=1024. Then
ln ln B>=ln(A ln2/2)>=ln A/2, and
ceil(max(128,x))+3<=132+x. Since A/ln A>=132,

    r_B+3<=132+32 ln2 A/ln A<24A/ln A.

Also log2 A+2<=2ln A/ln2. Thus the total number p of relevant generator
labels, including the three deterministic labels in each phase, obeys

    p<=128A.                                      (SC5)

This bound may count duplicate numerical gaps, unprocessed lower members
of the current phase, and labels whose values exceed ell q. Those additions
only enlarge the possible representation event. The target sample label q
itself is excluded from the generator list. A deterministic label which
happens to equal q may remain in the enlarged list; that rare coincidence
is harmlessly included in the bad-event bound below.

## 4. Conditional exact-relation bound without order conditioning

Condition on ALL random labels other than the chosen target coordinate q.
This includes the other r_M-1 samples of its own phase. Under this
conditioning, q is uniform on the remaining

    M/2-r_M+1>=M/4

integer values for large A. The without-replacement condition is fully
retained. There is no conditioning on which samples are larger than q.

For any fixed ell and any fixed nonnegative coefficient vector on the
other relevant labels, the equation

    ell q=sum_i a_i g_i                            (SC6)

determines at most ONE possible integer q. The right-hand side is fixed
under the conditioning. Hence its conditional probability is at most
4/M. There are

    binom(p+K,K)

vectors with sum of coefficients at most K, including an unused slack
coordinate. Any actual preceding-semigroup representation is among these.
We have deliberately ignored the conditions g_i>q and sum a_i<ell when
counting; this enlarges the event and resolves the dependence on the
descending order.

A union bound over ell=2,...,K gives

    Pr(some ell q in S_q, 2<=ell<=K)
       <=(4K/M) binom(p+K,K).                      (SC7)

The conditional bound is uniform in all other labels, so it is also valid
unconditionally. It includes exact commensurability with deterministic
gaps rather than presuming those cases absent.

Write c=1/100 and

    eta=c ln(e(128+c)/c)<ln2/4.

The last inequality needs no fitted constant: e<3 gives
e(128.01)/0.01<38403<2^16, so eta<(16/100)ln2<ln2/4.

The standard binomial bound, SC5, and monotonicity of
t ln(e(128+t)/t) for t>0 imply

    binom(p+K,K)<=exp(eta A),

even with the floor in K. Since M>=2^(A/2), SC7 is at most

    4K exp((eta-ln2/2)A)
       <=4K exp(-(ln2/4)A).                        (SC8)

There are only O(A^2/ln A) random target labels in the high phases.
Another union bound shows that, with probability 1-o(1), EVERY such q
has all its multiples 2,...,K outside its actual preceding semigroup.
The multiplier 1 is outside automatically because all earlier gaps are
strictly larger than q.

## 5. Joint validity with the local drift obstruction

The prior distinct-sampling lemma bounds failure of one high phase by

    r_M(7/8)^r_M+M^(-4).

For all high phases, r_M is between constants times A/ln A, there are at
most A phases, and M>=sqrt(N). Therefore the sum of these failure bounds
is

    O((A^2/ln A) exp(-c0 A/ln A)+A N^(-2))=o(1)

for an absolute c0>0. The low phases were already fixed valid. Thus the
whole word is valid with probability 1-o(1). Combining this event with
SC8 does not require independence: their two failure probabilities sum
to o(1). Conditioning on validity divides the capacity-failure probability
by a denominator tending to 1, so the conditional statement also follows.

## 6. Summing capacities over many actual gap labels

Use the high phases in the range

    sqrt(N)<=M<=N/(2K).

There are Theta(A) such phases: excluding the top O(log A) phases leaves
an interval of length A/2-O(log A). Each has r_M=Theta(A/ln A), so their
random gap sets contain Theta(A^2/ln A) DISTINCT numerical gaps. Bands
are disjoint; there is no copied full-N mass or duplicated pass here.

On the joint good event, for each of these q and every 1<=ell<=K,
ell q lies outside S_q. Also ell q<KM<=N/2. Hence

    U_q>=sum_(ell=1)^K (N-ell q)>=NK/2.             (SC9)

Summing SC9 over the distinct actual gap labels proves

    U_N>=Omega(NK A^2/ln A)=Omega(N A^3/ln A).

Together with SC1 this proves SC3. These are sums of POSITION-PAIR
CAPACITIES inside a universal upper, not swaps exhibited on one common
input. They need not be simultaneously realizable as actual stage costs.

## 7. What route this closes and what remains

For uniform random high-phase choices which meet the drift obstruction,
the plain additive prefix-semigroup-hole certificate does not satisfy
U_N=O(B_N); its ratio grows at least as log N. A proof of an asymptotic
comparison improvement on those choices therefore needs stronger actual
trajectory amortization, rank-span structure, or another upper method.
Specially engineered phase choices could still have different behavior.

The candidate retains the deterministic coprime-pair coarse bound
W=O(N^(3/2) log N/log log N), and fixed-Pratt-sorted source-class bounds.
Those genuine uppers do not conflict with SC3. The new statement is far
below that coarse capacity scale and is not an actual lower. The known
universal Poonen comparison lower continues to apply independently.

No finite trend, hillclimbing, independent-input maximization, or guessed
conductor asymptotic is used in this proof. The essential argument is a
uniform conditional bound for exact integer linear relations with distinct
random target gaps.
