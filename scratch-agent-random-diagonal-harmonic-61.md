# Random diagonal order has a harmonic actual-move bound for every fixed input

2026-10-11. Independent continuation; registered files and shared manuscript
unchanged. The probability space is a uniformly random ORDER of the
macroband diagonals. The original input is arbitrary but FIXED. This
is an actual successful-move expectation theorem, not a comparison
bound, uniform-input theorem, or deterministic worst-order claim.

## 1. Model and theorem

On N=2H positions write L_i=x_i and R_k=x_(H+k), 0<=i,k<H.
Diagonal d corresponds to the actual complete gap H+d insertion pass,
with disjoint two-vertex chains

    (L_i,R_(i+d)), 0<=i<H-d.

Choose the H diagonals d=0,...,H-1 in uniform random permutation order.
Let W(x,pi) be the number of actual successful comparisons. Put
mathsf H_0=0 and mathsf H_n=sum_(k=1)^n 1/k.

**Fixed-input harmonic theorem.** For EVERY fixed permutation x,

    E_pi W(x,pi)<=sum_(i=0)^(H-1) mathsf H_(D_i(0))
      <=sum_(k=1)^H mathsf H_k
       =(H+1)mathsf H_H-H=O(H log H).           (RH1)

Here D_i(0) counts its initially inverted incident partners. No
independence between different L-slot trajectories is assumed.

## 2. Uniform partner conditional on an actual success

Expose the random permutation one complete pass at a time. The
filtration contains the entire actual array and all processed diagonals.
Let C_t be the remaining diagonals and r_t=|C_t|. Define

    D_i(t)=#{d in C_t: i+d<H and L_i(t)>R_(i+d)(t)}.

Every successful comparison decreases the value of its fixed L-slot
and increases the value of its fixed R-slot. Therefore D_i cannot
increase after any pass. An already ordered incident pair cannot become
inverted; processed partners are removed from the count.

Conditioned on the complete history, the next diagonal is uniform on
C_t. The probability that L_i makes a successful comparison is exactly

    p_i=D_i(t)/r_t.

Conditional on THAT success, its partner is uniform among its D_i(t)
CURRENT inverted unprocessed partners: each partner has one distinct
diagonal. This is a statement at the global next-pass time, so no
additional independence or random-time conditioning is needed.

Order those D partners by their current right values. If the selected
partner has rank s=1,...,D in this ordering, the new L_i value equals
that partner's old value. Among the other current inverted partners,
only the s-1 smaller ones could remain inverted. Every other comparison
in the SAME pass is disjoint from i's selected chain, and can only
INCREASE its own R value. Partners already noninverted have R>=old L_i
and therefore R>=new L_i. Thus the pointwise bound is

    D_i(t+1)<=s-1 on success,
    D_i(t+1)<=D_i(t) otherwise.                 (RH2)

This is where right-value feedback is controlled. It does not freeze
right values or claim ordinary static random-record behavior.

## 3. Harmonic drift and actual payment

For D>=1,

    (1/D)sum_(s=1)^D mathsf H_(s-1)=mathsf H_D-1.

Let S_i(t) be the number of successes already paid at L_i. Using RH2
and conditional uniformity,

    E[mathsf H_(D_i(t+1)) | history]
       <=mathsf H_(D_i(t))-p_i,
    E[S_i(t+1)-S_i(t) | history]=p_i.

Therefore S_i(t)+mathsf H_(D_i(t)) is a supermartingale on GLOBAL
pass steps. At the end D_i=0, and there are only H bounded steps, so
ordinary finite summation of conditional drift gives

    E S_i(H)<=mathsf H_(D_i(0)).

Each actual successful event has exactly one L endpoint, hence
W=sum_i S_i(H), with no overcount. Summing proves RH1. Synchronization
and coupling between distinct i are harmless for this expectation;
linearity does not require independence.

The same proof applies to any bipartite compare-exchange graph whose
edges are partitioned into matchings, choosing those matching colors
in uniform random order. By the symmetric right-slot argument it gives

    E W<=min(sum_left mathsf H_(initial inverted degree),
             sum_right mathsf H_(initial inverted degree)).

For a right slot, a conditional successful partner is uniform among
current inverted left partners; its new right value equals the selected
left value, and only larger left partners can remain inverted. Other
left values can only decrease, giving the same harmonic drift.
The macroband is exactly this situation, not an approximation to it.

The lemma requires fixed bipartite roles (every L always receives min,
every R always receives max) and each color round to be a matching.
It does not automatically apply to smaller Shellsort gaps with chains
of three or more vertices: a middle slot can serve both roles, and a
complete insertion pass is not one matching of fixed-role edges.

## 4. A valid fixed-input tail without an independence claim

For z>=1 define

    f_D(z)=product_(k=1)^D [1+(z-1)/k], f_0=1.

It is nondecreasing in D and satisfies

    f_D(z)=(z/D)*sum_(s=0)^(D-1) f_s(z).

RH2 gives that z^(S_i(t))*f_(D_i(t))(z) is a supermartingale. Thus

    E z^(S_i(H))<=f_(D_i(0))(z)
                    <=exp((z-1)mathsf H_(D_i(0))).

For B=sum_i mathsf H_(D_i(0)), Holder with exponent H gives

    E z^(W/H)<=product_i (E z^(S_i))^(1/H)
                  <=exp((z-1)B/H).              (RH3)

Put mu=B/H. If mu=0, W=0. For t>=mu>0 choose z=t/mu, yielding

    P{W>=H*t}<=exp[-t ln(t/mu)+t-mu].           (RH4)

This bound allows complete coupling between L slots. For thresholds
W=C*H*ln H its exponent is only of order ln H; it does not justify a
union bound over (2H)! different inputs at that cost scale. A stronger
concentration or another deterministic argument would be required.
No claim is made that such a stronger argument is impossible.

## 5. Quantifiers and relation to deterministic schedules

RH1 means

    for every fixed x, E_random_order W(x,pi)<=B_H,
    B_H=(H+1)mathsf H_H-H.

It implies that for every input there exists some order with cost at
most B_H, and for any fixed distribution of inputs there exists an
order whose AVERAGE cost under that distribution is at most B_H.
It does NOT imply that one fixed order has worst-input cost at most
B_H. The input used by an adversary after seeing a realized order may
be different for each order.

This is a uniform randomized-strategy bound on expected actual moves.
Every order still performs H(H+1)/2 macroband comparisons, including
failed ones. The macroband alone does not sort the entire permutation;
any lower-gap suffix is outside RH1. The earlier bit-reversal
H^(log_2 3) bound is a deterministic all-input bound for the macroband;
RH1 has a smaller expectation but different quantifiers.

## 6. Audit

The verifier checks the conditional drift at arbitrary distinct-rank
states and arbitrary remaining-color subsets by enumerating every next
color. It checks the pointwise RH2 bound despite simultaneous matching
comparisons, the exact rational harmonic and generating-function
identities, and complete-word expectations for fixed inputs. It never
assumes independence of right values or left success counts.
