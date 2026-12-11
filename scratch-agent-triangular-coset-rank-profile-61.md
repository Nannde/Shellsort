# Explicit coset rank heights give an actual stage lower of order Nd

This note replaces topological existence by an explicit numerical rank assignment. For the constrained-coset AL3/quasiuniform family, it gives simultaneously reversed prefixes in exactly (q-1)/4 target chains, hence an actual complete target-pass lower \(W_q=\Omega(Nd)\). With \(d\asymp r_M\), a universal per-pass O(N) bound cannot follow from AL3 and quasiuniformity alone.

The asymptotic parameter is \(q=\Theta(N/d)\), not q=Theta(N/8) with unbounded d. The latter ratio occurs only in the finite d=16 instance. Generic chain capacity already gives \(W_q=O(N^2/q)\), so q=Theta(N) cannot produce a lower growing as Nd. The new result neither disproves a full-word O(B) upper nor assumes the additional spectral selection.

## 1. The explicit distinct-rank source

Let d>=8 be a power of two, let \(q=dL+1>d\), and put

\[
c=L+1,\qquad
h(r)=\min(r,d-1-r)\quad(0\le r<d).
\]

Assign numerical ranks 0,...,N-1 to positions i in the lexicographic order of

\[
\boxed{A(i)=\left(\lfloor i/d\rfloor+c\,h(i\bmod d),\ i\right).}
\tag{TR1}
\]

Write S(i) for the first coordinate. The second coordinate makes every rank distinct and resolves all score ties by increasing position. No independently chosen threshold ideals or ranks are used.

The cyclic height h has \(h(0)=h(d-1)=0\), adjacent difference at most one, a flat top at d/2-1,d/2, and strict slope -1 on residues d/2,...,d-2. The source is initially d-sorted: advancing position by d increases its score by one.

## 2. Every prescribed earlier pass is an actual no-op

Suppose every earlier gap g>q is congruent to 0,1 or -1 modulo d. Fix a fitting comparison from i=ds+r to i+g. The following carry calculation proves its rank order directly.

**g=dt.** Since g>q=dL+1, t>=L+1=c. The residue is unchanged and \(S(i+g)-S(i)=t>0\).

**g=dt+1.** Now t>=c. The residue advances to \(r'=(r+1)\bmod d\), and the quotient carries one exactly when r=d-1. Thus

\[
S(i+g)-S(i)=t+\mathbf1_{r=d-1}+c(h(r')-h(r))\ge t-c\ge0.
\tag{TR2}
\]

At wrap, both heights are zero, so the difference is positive. Off wrap, equality can occur at a descending height step when t=c. It remains a strictly ordered numerical-rank comparison because i+g>i is the lexicographic tie breaker.

**g=dt+(d-1).** Since g>q and d>=4, t>=L=c-1. If r=0 there is no quotient carry; the residue becomes d-1, the height difference is zero, and the score increase is t>=0. If r>=1, the residue becomes r-1 and the quotient carries one. Hence

\[
S(i+g)-S(i)=t+1+c(h(r-1)-h(r))\ge t+1-c\ge0.
\tag{TR3}
\]

Every equality is again resolved by the increasing-position tie breaker. These cases cover all fitting old comparisons, including mandatory gaps rather than only regular phase points. Therefore every earlier gap pass is an actual no-op on one fixed numerical permutation.

For the coset family, all older regular gaps are 1 mod d. The dyadic and three-quarter anchors are 0 mod d, and every M'-1 record is -1 mod d. Choose the base M large enough that d divides M/4; all larger anchors then have the required residues. Smaller-band records are below q and occur later. This covers the whole prescribed prefix.

## 3. Exactly a quarter of the target chains carry simultaneous reversed prefixes

Let \(\ell=d/4\), and suppose \(N\ge\ell q\). The q-chain with root R, 0<=R<q, starts at positions R,R+q,...; all its first ell positions exist. Select roots with

\[
d/2\le R\bmod d<3d/4.
\tag{TR4}
\]

Write R=da+r. For 0<=k<ell, the residue r+k lies between d/2 and d-2, with no wrap, and

\[
\begin{aligned}
\left\lfloor\frac{R+kq}{d}\right\rfloor&=a+kL,\\
h((R+kq)\bmod d)&=d-1-r-k,\\
S(R+kq)&=a+c(d-1-r)+k(L-c)=S(R)-k.
\end{aligned}
\tag{TR5}
\]

Their actual numerical ranks therefore strictly decrease. Score ties play no role in these target inversions.

The roots 0,...,q-1 consist of L complete residue periods and the extra residue 0, because q=dL+1. The extra residue is outside (TR4). Exactly d/4 residues in each complete period satisfy (TR4), so there are exactly

\[
L(d/4)=(q-1)/4
\tag{TR6}
\]

selected chains. They are disjoint physical q-chains and share the same global rank assignment. Each contributes at least \(\binom\ell2\) input chain inversions. Complete chain insertion exchanges every input inverted rank pair once, so

\[
\boxed{W_q\ge\frac{q-1}{4}\binom{d/4}{2}.}
\tag{TR7}
\]

In every selected chain, the insertion at endpoint R+(ell-1)q makes exactly ell-1 exchanges: its original rank is smaller than all preceding ell-1 entries of that chain. Later insertions can add cost but do not undo this count. Thus (TR7) is a simultaneous actual traffic lower, not a sum of incompatible chain maxima.

## 4. Valid family and asymptotic parameter range

Use the already proved central-coset existence lemma: for every sufficiently large dyadic M and every power of two d with 8d<=r_M, an exact-r_M quasiuniform phase with all points 1 mod d can satisfy every AL3 inequality.

Choose the largest power of two with d<=r_M/8, so r_M/16<d<=r_M/8. Select a dyadic N with

\[
(d/4+1)M\le N<2(d/4+1)M.
\tag{TR8}
\]

Choose all phases from M through N with this same d; the phase sizes r_(M') are nondecreasing at these large scales, so the existence lemma applies to every band. At every lower band above the fixed existence cutoff choose a valid quasiuniform coset phase with d=4; finitely many smaller bands may use original valid phases. This retains global quasiuniformity above a fixed cutoff, every original AL3 obstruction, the baseline/triples and the unchanged budget order.

Take any regular q in the base phase, so M/2<=q<M and q=1 mod d. Then N>=ell q, all prior gaps have the residues required by section 2, and

\[
N<4(d/4+1)q=(d+4)q\le(3d/2)q.
\]

For d>=8, \(\binom{d/4}{2}\ge d^2/64\), and q-1>=q/2. Equations (TR7)--(TR8) therefore give the explicit constant

\[
\boxed{W_q\ge Nd/768.}
\tag{TR9}
\]

The generic q-chain capacity also gives \(W_q=O(N^2/q)=O(Nd)\) in this parameter range. Thus this chosen actual target stage has matching order \(\Theta(Nd)\), although only its lower is needed to obstruct a uniform O(N) stage bound.

Here q=Theta(N/d). Since \(\ln N=\ln M+O(\ln r_M)\),

\[
d=\Theta(\ln N/\ln\ln N),\qquad
W_q=\Omega(N\ln N/\ln\ln N).
\tag{TR10}
\]

Consequently the true immutable-prefix stage functional on these valid AL3/quasiuniform words is not O(N) uniformly. This is not a lower on every stage of one orbit; only the actual chosen target stage is counted.

The complete prescribed budget remains \(B=\Theta(N\ln^2N/\ln\ln N)\). The order Nd in (TR9) is smaller than B by a factor of order ln N. Thus this proof does not contradict full-word O(B), does not improve the already established closed-atom full-orbit lower, and does not apply the coset lower to the more restrictive spectral selections. Initially d-sorted source uppers with constants depending on d are also consistent with it, because d grows here.

## 5. Exact binary threshold profile and finite full orbits

This input has an explicit coupled threshold description. If all positions with raw score S(i)<=z are selected, residue r has initial-segment height

\[
\ell_r(z)=\min\!\left(N_r,\max(0,z-c h(r)+1)\right),
\tag{TR11}
\]

where N_r is its finite residue-chain capacity. A numerical-rank cut through a tied score adds the relevant entries in increasing-position order, at most one entry per residue. Thus every threshold arises from one clipped triangular height field and one common tie order. This gives a concrete quantile profile for subsequent circulation analysis; it is not a proof of a cross-stage traffic bound.

At N=524288, d=16, q=65393, use the same explicit source on the old and nested words. Its source hash is 8236633372356008515. The whole prescribed earlier prefix is inert on both words. The actual target cost is 574196, independently equal to the direct count of input q-chain inversions. The selected-quarter bound is 98088.

| smaller phases | full W | W/B | full normalized far traffic | far/B |
|---|---:|---:|---:|---:|
| prior unconstrained jitter | 172,272,724 | 0.219269 | 28,954,974.187581 | 0.036854 |
| nested cosets | 543,483,960 | 0.691746 | 137,921,917.384314 | 0.175547 |

The first target band is identical on the two actual orbits, with W=85099179 and normalized far=28717604.278. Nested lower phases continue far traffic through bands M=32768,16384,8192,4096,2048,1024, with respective normalized totals 18771524.779,35426639.046,32566464.405,13046205.535,3276293.507,5931252.736. The old unconstrained lower phases instead leave only 237369.910 in the next band and zero far traffic afterward in this source.

This is a finite same-input phase comparison. It does not supply an asymptotic multi-band lower.

## 6. Independent verifier

Run `C:\Python313\python.exe verify_agent_triangular_coset_rank_profile_61.py`. It:

- constructs 28 explicit small numerical profiles for d=4,8,16 and q=1 mod d with q>d;
- executes 1026 actual fitting old-gap passes, all inert;
- checks 1968 old score ties against the global lexicographic rank order;
- verifies 248 simultaneously reversed selected-quarter chains and the actual target cost lower;
- independently counts all target input chain inversions in the large profile;
- executes two full numerical orbits, ending at identity, and verifies every paid endpoint birth ledger and its exact rational global sum.

The generated independent C++ runner replaces only the source constructor in the separate full-orbit runner; the frozen source constructor and all old phase data are read-only. Its source definition is exactly (TR1), and its watched insertion is the chain rooted at d/2. Data are saved in `scratch-agent-triangular-coset-rank-profile-audit-61.json`. Analytic conclusions come from sections 2--4, not finite rate fitting.
