# Exact divisor risk closure, completed barriers, and the first nondivisor failure

2026-10-11. Independent continuation of the common-word risk interface. All
registered and frozen sources, including §270, remain unchanged. This note
proves an exact cumulative-risk compression on a restricted class and a
coefficient-level failure boundary. It does not improve the optimal Shellsort
asymptotic bounds.

Existing local sources were checked before writing: Report 29 already defines
second-pass weighted fibers and the increasing-value chain-counter DP; the
rank-grid quadratic note already proves the exact two-chain merge maximum;
Report 76 already supplies strong nested-divisor lower obstructions. The new
focus here is constant **cumulative** risk density, its completed-barrier
extension, and the resulting conditional cost/output independence. The DP and
the local quadratic maximum are reused mechanisms, not novelty claims.

## 1. Formal risk mass and costs

For a complete pass F_q, let w_q(x) be successful insertion shifts. For a word
h=(q_1,...,q_j), write T_h for its actual map and C_h(x) for the sum of its
pass costs. The primary formal polynomial is

$$
R_h(y;t)=\sum_{x\in S_N:T_hx=y}t^{C_h(x)}.
\tag{1}
$$

At t=exp(θ), this is the unnormalized risk mass ρ_h(y). At t=1 it is the
original-input fiber size. Its normalized version is

$$
μ_{h,t}(y)=R_h(y;t)/\sum_z R_h(z;t).
\tag{2}
$$

The raw push-forward is μ_{h,1}; it must not be confused with μ_{h,t}.
All polynomial equalities below hold coefficientwise, before selecting θ.
There is also a multivariate version with a separate variable for each pass.

The same closure statements hold for actual key comparisons, because complete
insertion comparisons depend only on relative ranks. They also hold for the
proxy w_q+(N-q)_+, which adds a deterministic monomial factor to (1).
Actual comparisons are not exactly this proxy: their failed-comparison count
can depend on the input. The verifier separately handles their exact record
correction.

All ranks are distinct. Gaps may be repeated, in either order, and may be
vacuous on a local chain. All chain lengths below use the actual finite
array; no divisibility assumption on N is made.

## 2. First-pass closure and the divisor transition

Let ℓ_r(N,q) be the number of physical sites r,r+q,... below N. Define the
ordinary inversion polynomial

$$
M_m(t)=\prod_{a=1}^m(1+t+\cdots+t^{a-1}),\qquad M_0(t)=1.
\tag{3}
$$

A first complete q-pass has

$$
R_{(q)}(y;t)=\prod_{r<q}M_{ℓ_r(N,q)}(t)
\quad\text{for every }y\in\mathrm{Fix}(q).
\tag{4}
$$

Every preimage of y independently permutes the exact label set of each
q-chain. Its move count is that local permutation's inversions. Standardizing
the labels preserves every comparison, so the polynomial is independent of
y. Thus the first-pass risk mass, not just the unweighted mass, is constant.
This is a strengthened finite-fiber observation; unweighted first-pass
uniformity was already recorded in Report 29, with attribution to Yao.

For a local length m and positive stride s, define

$$
E_{m,s}(t)=\sum_{π\in S_m:\,π_i<π_{i+s}}t^{\mathrm{Inv}(π)}.
\tag{5}
$$

Suppose the incoming density is A(t) on every q-sorted permutation and zero
elsewhere, and p divides q. Set s=q/p. Then a complete p-pass gives

$$
\boxed{R_{hp}(y;t)=A(t)\prod_{r<p}E_{ℓ_r(N,p),s}(t)
\quad\text{for every }y\in\mathrm{Fix}(p).}
\tag{6}
$$

Proof: each physical p-chain contains its q-subchains at local stride s.
Its fixed output y specifies one rank set. A preimage chooses a permutation
of that set whose subsequences at stride s are increasing. Those choices are
independent between p-chains; increasing relabeling identifies their weighted
enumerator with (5). Every p-sorted y has such a preimage, namely y itself.
All incoming q-order constraints lie inside one p-chain because p divides q.
Consequently no cross-p-chain rank allocation enters the polynomial.

For comparisons replace Inv(π) in (5) by the actual complete gap-1 comparison
cost of π. This replacement is exact; no overhead-as-equality assertion is
needed.

Therefore every descending divisor word has an exact scalar cumulative-risk
closure. Repetitions are harmless: s=1 gives E_{m,1}=1 for moves, or t^(m-1)
for comparisons when m>0. The closure supports unequal finite chain lengths.

## 3. The interleaved polynomial is not a Gaussian multinomial

The q-subchains occupy interleaved physical sites, rather than contiguous
blocks. In particular,

$$
E_{4,2}(t)=1+3t+t^2+t^3,
\tag{7}
$$

whereas the Gaussian binomial [4 choose 2]_t is
1+t+2t²+t³+t⁴. Substituting a usual contiguous shuffle polynomial into (6)
would give an incorrect risk partition and incorrect maximum degree.

There is a finite, oracle-free recurrence. Let
m_a=|{a,a+s,...}<m| for 0≤a<min(s,m). Assign relative ranks 0,...,m-1 from
small to large. State u=(u_a) records how many ranks have been assigned to
each residue chain; the next slot in chain a is v=a+s u_a. The already
occupied sites are entirely determined by u.

The new, currently largest rank creates exactly

$$
d_a(u)=\sum_{b<a}(u_b-u_a-1)_+
       +\sum_{b>a}(u_b-u_a)_+
\tag{8}
$$

inversions, because those previously assigned smaller ranks lie to the
right of v. Starting P(0;t)=1, propagate

$$
P(u+e_a;t)\mathrel{+}=t^{d_a(u)}P(u;t),\qquad u_a<m_a.
\tag{9}
$$

The endpoint gives E_{m,s}. The state count is exactly ∏_a(m_a+1), and each
state has at most min(s,m) outgoing transitions. Coefficient arithmetic has
an additional polynomial-degree factor. For fixed s this is polynomial in
m, but growing s can still give an exponential state space. This is the
Report 29 value-growth counter mechanism specialized to the divisor fiber;
it is not a newly invented DP, nor a generally efficient asymptotic oracle.
It involves no exact future-cost or suffix Bellman oracle.

For exact comparisons, add one to d_a(u) iff a previously assigned smaller
rank occupies a site to the left of v. This is the failed insertion
comparison. If there is no smaller preceding rank, the inserted element
shifts to its chain's beginning and contributes no failed comparison.
Equivalently this is the established Inv+m-records identity. The occupied
site set is determined by u, so the same DP computes this polynomial too.

At t=1, (5) reduces to m!/∏_a m_a!, matching the unweighted fiber count.
When s≥m, all residue chains are singletons and E_{m,s}=M_m.

## 4. Joint stage-cost independence and simultaneous extrema

Use a separate variable t_j for each pass of a divisor word. Induction in
(6) gives a product of one factor per stage, independent of the final output:

$$
R_h(y;t_1,...,t_j)=\prod_{a=1}^j Q_a(t_a).
\tag{10}
$$

For a uniform original permutation, the stage-cost vector is independent of
the current output. Dividing each Q_a by Q_a(1) also shows that stage costs
are mutually independent. This is about the uniform-original-input law;
it does not assert independence for adversarial inputs or nondivisor words.

All coefficients are nonnegative. Hence every combination of stage costs
having positive individual coefficients has a positive joint coefficient.
In particular there is one actual original input attaining all stage maxima
simultaneously; its cumulative maximum is the sum of the factor degrees.
This supplies a genuine compatibility mechanism in this restricted family,
not a sum of maxima evaluated on freshly initialized arrays.

The normalized risk distribution on the current output remains uniform for
every t>0, even though the original inputs within a fiber are cost-biased.
The scalar multiplier carries that bias and can be extremely large. Uniform
state density is not a small-free-energy theorem.

## 5. Completed gcd barriers give a stronger exact closure

Let g be positive. Suppose every gap in a prefix h is a multiple of g, and
h sorts every g-residue chain completely for every original input. Ending
with a complete g-pass is sufficient. Let the scaled local word be h/g and
let

$$
K_{m,h/g}(t)=\sum_{π\in S_m}t^{C_{h/g}(π)}.
\tag{11}
$$

Then, even if the scaled word has nondivisor transitions,

$$
\boxed{R_h(y;t)=\prod_{r<g}K_{ℓ_r(N,g),h/g}(t)
\quad\text{for every }y\in\mathrm{Fix}(g).}
\tag{12}
$$

Proof: no operation crosses a g-residue class. The desired output y fixes
one label set in each class. Its preimages are all independent permutations
of those label sets, because h fully sorts each class. Within one class the
algorithm is the same scaled complete-pass word, and increasing relabeling
preserves its entire cost vector. Thus each class has (11), independent of
its actual labels. Multiply the class polynomials. This also proves (12)
with one variable per prefix pass and with exact comparisons.

For example (6,4,2) and (4,6,4,2) both satisfy this barrier theorem with g=2.
Their scaled local words contain the nondivisor transition (3,2), which can
have nonuniform intermediate risk density. Completing the final g-sort
restores uniform output density coefficientwise. Divisor transitions are
therefore sufficient, but not necessary, for a constant-risk checkpoint.

An arbitrary earlier prefix containing a nonmultiple of g is outside this
theorem. It can constrain cross-component rank allocations and invalidate
the free relabeling argument. In particular (12) cannot replace the general
shared-allocation/old-deficiency interface of main §158.

## 6. Barrier independence solves a restricted same-input compatibility problem

Let U=T_h(X) for a uniform original X and a completed barrier as above.
Equation (12), coefficient by coefficient, says that C_h(X) and U are
independent, and that U is uniform on Fix(g). More strongly, the entire
prefix cost vector is independent of U.

Every future fixed suffix τ has cost D_τ(U), a deterministic function of U.
Therefore its cost is independent of the prefix cost under this law. This
is not just an expectation statement: the degree of R_h(y;t) is the same
for every y. If P=max_x C_h(x), then every y in Fix(g) has a preimage x
attaining C_h(x)=P. Consequently

$$
\boxed{\max_{x\in S_N}[C_h(x)+D_τ(T_hx)]
=P+\max_{y\in\mathrm{Fix}(g)}D_τ(y).}
\tag{13}
$$

Choose a suffix-maximizing y and then its prefix-maximizing preimage. This
is an actual same-input attainer, with no assumption about the suffix's gap
order or correctness. The result is special to this unrestricted completed
barrier, not a generic license to add prefix-image maxima.

Equation (13) is also valid for exact comparison costs, since the barrier
polynomial is constant for that cost as well. For arbitrary joint objectives
one should first verify that their local costs remain invariant under
increasing relabeling; this note only uses moves and key comparisons.

## 7. The smallest nondivisor failure and a raw-equal/risk-unequal refinement

Among descending two-pass words 1≤p<q<N, the first possible p not dividing q
is N=4, (q,p)=(3,2). The actual cumulative move-risk polynomials are:

| actual output y | R_(3,2)(y;t) | raw fiber size | risk mass at t=2 |
|---|---|---:|---:|
| (0,1,2,3) | 1+3t+2t² | 6 | 15 |
| (0,1,3,2) | 1+2t+t² | 4 | 9 |
| (0,2,1,3) | 1+3t+3t²+t³ | 8 | 27 |
| (1,0,2,3) | 1+2t+t² | 4 | 9 |
| (1,0,3,2) | 1+t | 2 | 3 |

All five outputs are actual reachable images. Their total risk polynomial
is 5+11t+7t²+t³; its value at 2 is 63. Thus normalized risk probabilities
are respectively 5/21, 1/7, 3/7, 1/7, 1/21, while raw probabilities are
1/4, 1/6, 1/3, 1/6, 1/12. Both are nonuniform and they are different.
This displays actual density values, not just the fact that images coalesce.

A sharper five-element example separates the cost weighting from raw mass.
For the same prefix (3,2), let

$$
a=(0,1,2,3,4),\qquad b=(0,1,2,4,3).
$$

Exact actual cumulative polynomials are

$$
R(a;t)=1+5t+7t^2+3t^3=(1+t)^2(1+3t),
$$

$$
R(b;t)=1+4t+6t^2+4t^3+t^4=(1+t)^4.
\tag{14}
$$

Both raw fiber sizes are 16, so both raw probabilities are 2/15. At t=2
the risk masses are 63 and 81. The total risk mass is 630, giving normalized
risk probabilities 1/10 and 9/70. Thus equal raw mass does not imply equal
risk mass, even for two genuine outputs of one actual short prefix.

The first pass has constant factor (1+t)^2. Its second-pass restricted
polynomials are respectively 1+3t and (1+t)^2, each with value 4 at t=1.
The coefficient-level difference begins at the nondivisor pass. Divisor
closure is not necessary for every possible accidental constant-density
example, but it supplies a uniform theorem; this counterexample gives its
first descending two-pass failure boundary.

## 8. A direct exact halving corollary, with prior local maximum acknowledged

The exact local merge maximum on 2-sorted length 2k is k(k+1)/2, already
proved in `scratch-agent-rank-grid-quadratic-61.md`, equation Q7, and used
in the existing rank-grid/halving work. A short independent verification is:
write the two increasing chains as A_i at position 2i and B_i at 2i+1.
Each diagonal pair (A_i,B_i) contributes at most one inversion. For i<j,
the two cross pairs (A_i,B_j) and (B_i,A_j) cannot both be inverted, since
A_i<A_j and B_i<B_j would then give a cycle of strict inequalities.
Hence the total is at most k+binom(k,2)=k(k+1)/2. Taking all A ranks above
all B ranks attains it.

Let N=2^m and let M_N be worst successful moves of the complete ordinary
halving word (N/2,N/4,...,1). Before the last gap 1, the even and odd chains
have independently undergone the length-N/2 halving word and have been
fully sorted. The g=2 barrier gives actual compatibility with the last-pass
maximum, so

$$
M_N=2M_{N/2}+\frac{(N/2)(N/2+1)}2,\qquad M_1=0.
$$

Solving yields the direct complete-word corollary

$$
\boxed{M_N=\frac{N^2}{4}+\frac{N(m-1)}4.}
\tag{15}
$$

There is one explicit recursively compatible attainer:
x_i=N-1-bitreverse_m(i). Its even-position component is the high-half
copy of the same smaller attainer, and its odd-position component the
low-half copy. After the prior even gaps, the final 2-sorted output has
all even ranks high and odd ranks low. This proves the recurrence on one
actual input at every scale. The exact complete-word formula is recorded
as a corollary of the barrier theorem and the already known local oracle;
it is not presented as a new quadratic obstruction to all schedules.
Report 76 already supplies stronger structural warnings for divisor bridges.

The compression is compatible with a large risk value. Under uniform input,
the final 2-sorted state is uniform on binom(N,N/2) allocations. The all-even-
high allocation has final cost (N/2)(N/2+1)/2. Thus, at t=e^θ,

$$
\frac{E_{N,2}(e^θ)}{E_{N,2}(1)}
\ge \frac{\exp[θ(N/2)(N/2+1)/2]}{\binom{N}{N/2}}.
\tag{16}
$$

Even θ of order 1/log N makes the quadratic exponent dominate the linear
allocation entropy. Constant normalized state density and an exact analytic
partition are useful compression; they do not make the free-energy capacity
small enough for a matching upper bound.

## 9. Independent audit and remaining scope

`verify_agent_divisor_risk_closure_61.py` uses only the standard library and
imports no existing implementation. Its polynomial DP uses (8)–(9); its
independent cross-check actually runs complete insertion passes on the
corresponding permutations. It does not call a suffix-value oracle.

The audit passes 74 move/comparison polynomial cases, including E_4,2 and
the incorrect Gaussian comparison; 82 first/divisor cumulative-risk cases;
1,510 constant output fibers in 10 completed-barrier tests, with actual
prefix/suffix independence and maximum addition; all original inputs of the
four- and five-element nondivisor examples; 17,576 two-chain rank allocations;
and explicit halving sources through N=1024. The halving maximum is also
exhausted over all original permutations for N≤8. Joint stage-cost fibers
are checked directly on (2,1), (3,1), and (4,2,1).

This supplies an analytic compression mechanism for the common-word ensemble
in a genuine restricted family and pins down how it fails at a nondivisor
pass. The broad completed-barrier theorem is stronger than the divisor-step
closure, but neither includes an arbitrary prior nonmultiple history.
The important positive next problem is to retain a manageable coefficient-
level density after nondivisor mixing, or find a new barrier that restores
closure while avoiding the large risk capacity demonstrated in (16).
No matching comparison or move-only asymptotic bound is claimed.