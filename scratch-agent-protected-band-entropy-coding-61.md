# Protected sparse histories admit reversible insertion codes and finite entropy lower bounds

2026-10-10. Independent note for MB3/MB7; shared manuscript unchanged.
All logarithms are natural. Costs count unit insertion displacements, equivalently
input inversions on the pass's chains. This note proves finite inequalities and a
necessary condition for a linear move budget. It does not prove a universal super-B-log-B
lower for descending O(log B)-pass schedules.

The insertion-displacement encoding and incompressibility method are established
Shellsort tools. See Paul M. B. Vitanyi, *On the Average-Case Complexity of
Shellsort*, Random Structures & Algorithms 52(2), 354-363, 2018 (online 2017), DOI
10.1002/rsa.20737, already indexed in references/README.md. The contribution
of this note is the use of the protected birth-band interface, an explicit
restricted output-image bound, finite displacement capacities, and simultaneous
addition to Green on one input distribution. It makes no priority claim for
the coding idea or for a new general Shellsort lower-bound method.

## 1. Sparse word, output image, and insertion coordinates

Let K={k_1<...<k_m} be any finite physical set and Q=(q_1,...,q_tau) any
positive gap word. A restricted q-pass completely sorts each subsequence
K intersect (r+q Z), in increasing physical order. Missing physical positions
are omitted from this subsequence. Let F_Q:Sym(m)->Sym(m) be the deterministic
restricted-word map and let

    R=|Im F_Q|, I=log(m!/R).

The final sparse state is a mathematical simulation. For a birth band this
state need not agree with the actual mixed post-birth state.

Write ell_(j,r)=|{k in K:k=r mod q_j}|. A length-ell chain has insertion
coordinates d_1,...,d_(ell-1), with 0<=d_i<=i. Use every nonconstant
coordinate in every pass, in a fixed pass/chain/index order. Define

    A=sum_(j,r) (ell_(j,r)-1)_+,
    U=sum_(j,r) binom(ell_(j,r),2),
    Z(s)=product_(j,r) product_(i=1)^(ell_(j,r)-1) (1+s+...+s^i).

Here A is the number of coordinates and U their total capacity. Empty
chains and singleton chains contribute nothing. Empty K and empty words
have R=m!, I=A=U=0 and Z=1.

**Lemma PE1 (exact reconstruction).** The map

    input -> (F_Q(input), complete displacement vector)

is injective, and W_Q(input)=sum d_i.

Proof. A chain insertion at index i removes the next input value and inserts
it into the already sorted prefix at index i-d_i. Given the resulting
sorted chain and all d_i, reverse the insertions for i=ell-1,...,1: remove
the value currently at index i-d_i, shift the intervening values left, and
place that value at index i. The first i entries then recover the preceding
sorted prefix and the last ell-i entries the corresponding original input
suffix. This reconstructs the chain input. Apply this inverse to all chains
of the last pass, then reverse the earlier passes. Chains may overlap
between passes; reversing temporal order supplies each earlier pass's
actual output before its inverse is used. No preservation of older chain
orders is required. Each insertion displacement counts precisely its
inversions against earlier entries, so their sum is the cost. QED.

The Cartesian product of coordinate ranges generally contains vectors
that cannot occur with a specified output, or cannot occur in the word at
all. Only the injection is asserted.

## 2. Finite counting, Gibbs, and geometric entropy inequalities

Let X be uniform on all m! internal rank assignments, W=W_Q(X), and
mu=E W. Write

    C(s)=sum_(v=0)^s [z^v] Z(z),   0<=s<=U.

**Theorem PE2 (finite displacement-code bounds).** For every integer s>=0,

    P(W<=s) <= min(1, R*C(s)/m!).                         (PE2a)

Consequently,

    mu >= sum_(s=0)^(U-1) max(0,1-R*C(s)/m!).             (PE2b)

For every lambda>0,

    E exp(-lambda W) <= (R/m!)*Z(exp(-lambda)),

and hence

    mu >= sup_(lambda>0)
          [I-log Z(exp(-lambda))]/lambda.                (PE2c)

Finally, if A>0,

    mu >= A*g^(-1)(I/A),
    g(x)=(1+x)log(1+x)-x log x.                          (PE2d)

At x=0 use g(0)=0. With A=0 the lower is zero, necessarily I=0.

Proof. There are at most R*C(s) output/code pairs whose code sum is at most
s, and PE1 injects the corresponding inputs into them. Summing integer
tail probabilities proves PE2b. For the exponential bound, sum exp(-lambda
sum d_i) over the realized output/code pairs and enlarge to all R outputs
and all bounded code vectors. Jensen gives exp(-lambda mu)<=E exp(-lambda
W), yielding PE2c.

For PE2d let D be the code vector and Y the final output. Reconstruction
implies H(Y,D)=log(m!), and H(Y)<=log R, so

    I <= H(D) <= sum_a H(D_a).

A nonnegative integer variable of mean z has entropy at most g(z): compare
its distribution with the geometric distribution

    P(G=k)=1/(1+z) * (z/(1+z))^k

and use nonnegativity of relative entropy. Thus
I<=sum_a g(E D_a)<=A*g(mu/A), since g is increasing and concave. QED.

The capacity version PE2c dominates PE2d. One can replace each bounded
factor by the unbounded geometric partition factor and optimize, or use
the bounded Gibbs maximum-entropy inequality directly. Finite counting
PE2b and Gibbs PE2c are both valid; neither is claimed uniformly stronger
than the other. Their maximum can be used.

For calculation, evaluating log Z(exp(-lambda)) requires only the static
chain lengths. Optimize one scalar lambda. PE2b uses polynomial coefficients
and can be evaluated exactly with integer arithmetic on small instances.
Computing the exact image R may be difficult. Any certified upper bound
Rhat>=R can replace R, weakening the lower. No image enumeration is needed
for the chain-count choice in Section 5.

**Single-pass check.** If one pass sorts a single m-chain, R=1 and
Z(1)=m!. As lambda tends to zero,

    [log(m!)-log Z(exp(-lambda))]/lambda
       -> sum_(i=1)^(m-1) i/2 = m(m-1)/4.

This equals the exact uniform inversion expectation. PE2b is exact too:
every valid inversion code occurs once.

## 3. First-touch can be added through a uniform checkpoint

Let e be the first pass containing any nontrivial chain. All earlier
passes are identity maps. Set

    J_e=sum_r log(ell_(e,r)!),
    N_e=m!/product_r ell_(e,r)!,
    c_e=(1/2)*sum_r binom(ell_(e,r),2).

Let Z_tail contain only coordinates of passes e+1,...,tau, with capacity
U_tail and cumulative coefficients C_tail(s). The actual final image R
satisfies R<=N_e.

**Theorem PE3 (first-touch plus remaining-history lower).**

    mu >= c_e + sup_(lambda>0)
       [log(N_e/R)-log Z_tail(exp(-lambda))]/lambda,      (PE3a)

and

    mu >= c_e + sum_(s=0)^(U_tail-1)
       max(0,1-R*C_tail(s)/N_e).                         (PE3b)

The geometric version is

    mu >= c_e + A_tail*g^(-1)(log(N_e/R)/A_tail),         (PE3c)

with zero tail contribution when A_tail=0.

Proof. The first nontrivial pass has constant fibre size product_r ell_r!:
for a prescribed sorted output, each chain's ranks can independently be
permuted in ell_r! ways. Uniform input therefore produces uniform output
on exactly N_e states. Its expected cost is c_e, because every unordered
pair in each input chain is inverted with probability 1/2. The remaining
word is injectively encoded by its final output and its own displacement
coordinates. Apply the proof of PE2 to this uniform N_e-element input
set, whose actual final image is still R. Add expected costs over time.
No independence between first-touch cost and its output is needed. QED.

PE3a always dominates PE2c. Indeed, for the first pass,

    log Z_e(exp(-lambda)) + lambda*c_e >= log Z_e(1)=J_e,

by Jensen on its uniform inversion-code distribution. Subtracting the
PE2c integrand from the PE3a integrand gives precisely the nonnegative
left side minus J_e, divided by lambda. Taking suprema proves the claim.

This is a legitimate addition of first-touch and future cost. Simply
adding first-touch to the whole-word PE2 lower would count some costs
twice. All empty/no-touch cases have zero cost.

**A more general checkpoint.** If the exact state X_s after a prefix has
entropy H(X_s), then the remaining mean cost is at least

    sup_(lambda>0)
      [H(X_s)-log R-log Z_tail(exp(-lambda))]/lambda.

This follows by entropy and the Gibbs variational inequality even if X_s
is nonuniform. The finite counting formula requires a uniform checkpoint
(or another proved point-mass bound); image cardinality alone does not
make an arbitrary intermediate state uniform.

## 4. A birth band where the new bound is strictly beyond first-touch

Take B=7 and the descending word Q=(6,4,1). Reflected semigroup births give

    K_0={6}, K_1={0}, K_2={2}, K_3={1,3,4,5}.

Only K_3 has protected internal cost. On this four-point set, gap 6 is
identity, gap 4 sorts the pair {1,5}, and gap 1 completely sorts the band.
Thus R=1, the complete capacities are (1,1,2,3), and first-touch has
N_e=12 and c_e=1/2.

The complete bounded-code polynomial has cumulative counts

    C(0)=1, C(1)=5, C(2)=13, C(3)=24.

PE2b gives

    mu >= (23+19+11)/24 = 53/24.

The remaining gap-1 polynomial is

    Z_tail(z)=(1+z)(1+z+z^2)(1+z+z^2+z^3),

with cumulative counts 1,4,9,15 at budgets 0,1,2,3. PE3b improves to

    mu >= 1/2 + (11+8+3)/12 = 7/3.

This is exact. At the checkpoint, the compressed four-rank permutation
satisfies first entry < last entry. The inversions of its 12 equally likely
states have histogram (1,3,5,3) at costs (0,1,2,3), giving tail mean 11/6
and total mean 7/3.

For comparison, whole-word geometric PE2d gives 1.46582753; capacity
PE2c gives 1.72538873; checkpoint capacity PE3a gives 1.83039586. The
first-touch lower by itself is 1/2. These numerical values supplement,
rather than replace, the exact rational counting certificate.

The Green total is 7. All 24 birth-compatible inputs satisfy the protected
packing identity. Their average actual total cost is 28/3=7+7/3. Hence this
example is a genuine simultaneous physical history, including the actual
mixing at birth, with no addition of witnesses from incompatible inputs.

## 5. Apply the inequalities to MB3 using semigroup birth data

Keep the MB3 setting S_0={0}, S_j=<q_1,...,q_j>, and reflected birth
bands K_t, together with K_infinity. Let tau_t=t for finite births and
p for infinity, and omit K_0's singleton cost. For each band compute R_t,
Z_t, A_t, and any PE2/PE3 lower b_t for its restricted word through tau_t.
Choose the internal rank permutation of every band independently and
uniformly. MB1/MB2 then give on this one physical input distribution

    E M >= sum_j Gamma_j + sum_t E W_t
        >= sum_j Gamma_j + sum_t b_t.                    (PE4)

Consequently the worst input is at least the same right side. Exact
first-touch means and valid remainder bounds can be combined by PE3
within each band. Independent per-band optimization from MB3 remains
valid and is at least as large as these expectation bounds.

All numbers except exact R_t can be calculated directly from birth labels.
Let beta(u)=min{j:u in S_j}, with infinity for never-born endpoints, and
let

    ell_(t,j,r)=#{0<=u<B: beta(u)=t, u=r mod q_j}.

Reflection permutes residues, leaving the multiset of lengths unchanged.
Then

    A_t=sum_(j<=tau_t,r) (ell_(t,j,r)-1)_+,
    Z_t(z)=product_(j<=tau_t,r) product_(i=1)^(ell_(t,j,r)-1)
                    (1+z+...+z^i).

A safe output count is available without proving old-order preservation:
for every prefix checkpoint j, its output is sorted on that pass's chains,
so it has at most m_t!/product_r ell_(t,j,r)! possible states. Later maps
cannot increase the cardinality of this set. Therefore

    R_t <= Rhat_t := min_(j<=tau_t)
                  m_t!/product_r ell_(t,j,r)!,
    I_t >= J_t := max_(j<=tau_t) sum_r log(ell_(t,j,r)!).  (PE5)

For an empty word put Rhat_t=m_t! and J_t=0. A final-pass-only version is
always safe as well. For PE3, the minimum includes first-touch, so Rhat_t
is automatically at most N_e. If a poset P_t is proved to contain the
actual final image, R_t<=e(P_t) is another valid upper bound. One must not
intersect earlier chain orders without a preservation proof.

For last birth at gap 1, R_p=1 exactly. Its ranks are sorted by the simulated
birth pass irrespective of its earlier sparse history; the simulated
poststate need not coincide with the physical mixed poststate. Let

    m=|K_p|=#{0<=u<B:u notin S_(p-1)}.

Then I_p=J_p=log(m!). This relates a concrete truncated semigroup hole
inventory to the coding lower.

## 6. Effective code budget and a linear-move necessary condition

Let A_total=sum_t A_t, I_total=sum_t log(m_t!/R_t), and
mu_total=sum_t E W_t. Independence is not needed for the following
entropy summation: all code coordinates jointly encode the independent
band inputs together with their final outputs, so

    I_total <= A_total*g(mu_total/A_total),
    A_total <= sum_t tau_t*m_t <= pB.                   (PE6)

The direct chain information J_total=sum_t J_t from PE5 is at most
I_total. Suppose every actual input has cost at most L. The random
birth-compatible distribution is included, and PE4 implies

    mu_total <= L-G,   G=sum_j Gamma_j.

Since A*g(x/A) increases in A for fixed x>=0, necessarily

    J_total <= I_total
       <= A_total*g((L-G)/A_total)
       <= pB*g((L-G)/(pB)).                              (PE7)

The obvious zero-budget conventions apply; if G>L the premise is already
impossible. The exact capacity necessary condition is

    I_total <= inf_(lambda>0)
       [lambda*(L-G)+sum_t log Z_t(exp(-lambda))].       (PE8)

If a worst-case bound L is assumed, injection additionally gives the
finite counting necessary condition

    product_t m_t! <= (product_t R_t)
                     C_total(floor(L-G)),              (PE9)

where C_total is the cumulative coefficient count of product_t Z_t.
Indeed every realized protected code sum is at most L-G.

For fixed constants C,c, a putative worst bound L<=CB with p<=c log B
therefore forces

    J_total=O_(C,c)(B log log B).                         (PE10)

For example, use g(x)=log(1+x)+x log(1+1/x); for p growing,
p*g(C/p)<=C+C*log(1+p/C). This proves PE10 uniformly for bounded p as well.
If the word ends in 1, its last-birth hole count satisfies

    log(m!) <= J_total, and hence
    m=O_(C,c)(B log log B / log B)=o(B).                 (PE11)

To derive the displayed bound use log(m!)>=m log m-m; for m>=sqrt(B),
log m>=log B/2, and smaller m already satisfies the bound eventually.

At the intended target L=O(B log B), with p=O(log B), PE7 instead has
right side O(B log B). It does not force m=o(B). PE10 and PE11 concern
only a linear move budget L=O(B); they do not exclude the intended
B-log-B target.

Two concrete arithmetic consequences follow.

* If gcd(S_(p-1))=d>1, then all nonmultiples of d are holes, so
  m>=B-ceil(B/d)>=B/2-O(1). With p=O(log B), the final-band entropy bound
  alone gives an Omega(B log B) protected expectation. Such a prefix is
  incompatible with a constant-times-B worst bound. This is the classical
  encoding scale, not a new universal lower bound.
* If the final prefix is a numerical semigroup with finite ordinary
  conductor 2<=C_1<=B, all its gaps occur inside the block. Its genus m
  is at least ceil(C_1/2): no pair u,C_1-1-u can consist of two semigroup
  elements, as their sum is the largest gap. Thus PE11 forces
  C_1=O(B log log B/log B) under the same linear-move premise.

These are conditional consequences of the actual birth geometry. The
conductor product in manuscript Section 148 does not, by itself, supply
a lower for J_total, a bound forcing small A_total, or the exact images.
That remaining arithmetic-to-geometry implication is still open. The generic
coding lemma can also be applied to a proved protected band from another
chronological ideal flag. Such a flag must supply its own occupation and
physical charge identity. Allowing a flag that creates one full band only at
the last pass simply recovers the original whole-word sorting problem; this
note supplies a computable lower certificate, not an exact optimizer of that
problem.

Finally,

    I_total <= sum_t log(m_t!) <= log(B!) <= B log B.    (PE12)

These codes extract no more than the total information in a permutation.
A small coordinate budget can turn such information into a quadratic
cost, as the single-pass example shows. A universal super-B-log-B lower
would nevertheless require an additional schedule-dependent geometric
argument. When A_total=Theta(B log B), the unbounded geometric lower
PE2d fed only I_total=O(B log B) is itself O(B log B).

## 7. Audit, output-image cautions, and reproducibility

Run:

    python verify_agent_protected_band_entropy_61.py

The exact small audit checks 1,278 sparse instances and 14,094 internal
permutations (plus the explicitly reported descending counterexample),
with no growth-rate scan. It verifies every input's reconstruction,
coordinate capacities, injection, cumulative counting bounds, exponential
partition bounds, geometric/Gibbs lower bounds, constant first-touch
fibres, and checkpoint refinements. Three real birth schedules use all
34 birth-compatible assignments and verify protected occupation before
birth, stagewise Green accounting, and simultaneous expectation packing.

A descending sparse counterexample is

    K={0,2,5}, Q=(3,2), input=(2,0,1).

The gap-3 chain {2,5} is already increasing, so the first pass does nothing.
The gap-2 pass gives (0,2,1), breaking the previous order at positions 2,5.
This is why the generic entropy proof uses the image, rather than assuming
all previously sorted chains remain sorted.

The output image need not itself be characterized by pairwise orders.
For K={0,1,2,5} and Q=(2,3), the exact image has four states, but the poset
of all pairwise relations true in every image state has six linear
extensions. An e(P) upper bound is still valid; it can lose real history
information. No equality |Im|=e(P) is used.

The audit JSON is scratch-agent-protected-band-entropy-audit-61.json.
The proofs establish the general statements; the small audit detects
coding, orientation, capacity, and shared-input implementation errors.
