# Adaptive phase masks: arbitrary connector phases on the low-budget family

2026-10-11. New continuation of the actual phase-union/sumset transport
criterion. The phase mask is chosen once from the full scheduled word,
before the rank input is executed. There is one input and one threshold
throughout; the mask is not adapted to intermediate array states.

## An adaptive mask with quantified background tolerance

Let S be the finite reachable connector phase set in Z/dZ, including 0.
For near-half connectors this is C={0} union their residues. For general
connectors g>=G it can be C_k, the sums of at most
k=floor((N-1)/G) connector residues, allowing repetitions. Set

\[
 t=|S+S|,\qquad E=\{-D,...,D\},
 \qquad d\ge8t,\quad 16tD\le d.                         \tag{1}
\]

Here D is the actual word's background modular-drift bound
sum floor((N-1)/q) dist(q,dZ), over all background prefix passes. All
phase sums are modulo d. Choose

\[
 u=\lfloor d/(2t)\rfloor-4D,
 \quad U=\{0,...,u-1\},
 \quad A=U+S+E,
 \quad V=(\mathbb Z/d\mathbb Z)\setminus
              (U+S+S+\{-2D,...,2D\}).                    \tag{2}
\]

The expanded collision set is a union of t translates of an integer
interval of length u+4D=floor(d/(2t)), and therefore has cardinality at
most d/2. Thus |V|>=d/2. Moreover

\[
 u\ge d/(4t)-1\ge d/(8t)>0,
 \qquad |U|\,|V|\ge d^2/(16t).                           \tag{3}
\]

By construction U+S+E is contained in A. If v in V could satisfy
v-s+e in A, then v-s+e=u_0+s'+e' for some u_0 in U,
s,s' in S, e,e' in E, which would put
v=u_0+s+s'+e'-e in the excluded collision set. Hence

\[
 U+S+E\subseteq A,\qquad V-S+E\subseteq A^c.             \tag{4}
\]

The phase transport theorem now forces the actual prefix-exit color to
be high at every U phase and low at every V phase. This does not require
that A be a half-circle or have half the phases. Indeed the purpose of
(2) is to use an irregular mask that survives arbitrary connector phases.

The condition (1) uses t=|S+S|, rather than its rough cardinality bound.
For r=|S| one has t<=r(r+1)/2<=r^2. Thus when d>=8r^2 and
D<=d/(16r^2), the retained product is at least d^2/(16r^2), independently
of the positions of those r residues.

## One explicit rank input and physical phase counts

Use y_p=1 iff p mod d belongs to A. Replace lows by ranks
0,...,N_low-1 and highs by ranks N_low,...,N-1, in increasing physical
order within each class. This is a fixed distinct-rank refinement.

The actual transport proof attaches auxiliary tags to threshold colors:
same-color numerical exchanges leave these tags in their colored slots,
whereas cross-threshold exchanges swap them with the colors. High tags
only move right and low tags only move left. Each tag therefore takes
at most k connector steps in the whole prefix. Its background phase
change is in E, and its connector phase change is in S for highs and -S
for lows. This proves the actual retained colors (4), including every
background pass and every connector pass. It does not require monotone
motion of individual numerical rank tokens within a threshold class.

Let

\[
 H_U=|\{p<\lfloor N/2\rfloor:p\bmod d\in U\}|,
 \quad L_V=|\{p\ge\lfloor N/2\rfloor:p\bmod d\in V\}|.
\]

Each forced high in the first physical half precedes every forced low
in the second, so the actual reserve is at least H_U L_V. The exact
partial-period counts should be used when convenient; uniformly,
write Inv_A(x) for the ordinary inversion inventory of the actual binary
threshold projection 1[x_p>=N_low] associated with the preselected mask A.
Thus (5) and (6) concern binary threshold inventory, not an identity for
the full numerical-rank inversion count.

\[
 \boxed{\operatorname{Inv}_{A}(x_{\rm exit})\ge H_U L_V
       \ge\lfloor N/(2d)\rfloor^2 d^2/(16t).}            \tag{5}
\]

This allows odd d and N not divisible by d. If N is divisible by 2d,
the clean form is

\[
 \boxed{\operatorname{Inv}_{A}(x_{\rm exit})\ge N^2/(64t).}  \tag{6}
\]

If every later gap is less than beta and the sequence finishes sorted,
each actual high/low exchange removes exactly its gap q global binary
inversions. Consequently the entire actual tail costs at least the
reserve in (5), or (6), divided by beta. All later odd gaps participate.

## Arbitrary top connectors preserve the low-budget asymptotic lower

Take the previously registered family

\[
 A_0=2^s,\quad N=2^{A_0},\quad K=\lfloor A_0/s\rfloor,
 \quad Q_N=\{2^a3^b<N:0\le b\le K\}
       \cup\{2^a-1:2\le a<A_0\},
\]

with d the largest binary power satisfying d^2 3^K<=N. Augment this
strictly descending, deduplicated word by any h connectors in [N/2,N),
with completely arbitrary residues. Let S include 0 and those residues,
t=|S+S|, and assume d>=128t. Change only the accounting boundary to

\[
 \beta=64tN/d.                                         \tag{7}
\]

All connectors are in the actual prefix because beta<=N/2. Every prefix
Pratt gap is divisible by d: a nondivisible 2^a3^b has a<log2 d and is
strictly below d3^K<=N/d<beta. Every original prefix odd router satisfies
q=2^a-1 congruent to -1 modulo d, since q+1>beta>=64td.
Their exact background drift obeys the same geometric estimate as before,

\[
 D\le\sum_{2^a-1\ge\beta}\lfloor(N-1)/(2^a-1)\rfloor
   <4N/\beta=d/(16t).                                 \tag{8}
\]

Thus (1)--(6) apply to one mask constructed from this entire augmented
word. The actual all-gap tail lower is

\[
 \boxed{W\ge\frac{N^2}{64t\beta}
            =\frac{Nd}{4096t^2}
            \ge\frac{Nd}{4096(h+1)^4}.}                \tag{9}
\]

No favorable phase arc or fixed-half-mask survival is needed. The price
for arbitrary phases is a t factor in retained stock and a second t
factor in the boundary needed to control background drift.

For a uniform asymptotic statement, let h<=A_0^2/s and s>=7. Then
t<=(h+1)^2<=A_0^4. Also the old parameter estimate gives
d>=2^{floor(3A_0/10)}>=128A_0^4 for s>=7. The final inequality holds
at s=7 (floor(38.4)=38>=7+4*7=35) and continues under doubling A_0.
Hence d>=128t holds for every placement of those h connector phases.
Maximality of d now yields

\[
 \boxed{W>
  \frac{N^{3/2-(\log_2 3)/(2s)}}{8192A_0^8}
  =N^{3/2-o(1)}\quad\hbox{as a lower bound}.}            \tag{10}
\]

The additional mandatory comparison budget is at most hN/2=O(NA_0^2/s).
The original budget already is Theta(NA_0^2/s), so the augmented family
still has Theta(NA_0^2/s)=o(NA_0^2) mandatory budget. This is the connection
to the local low-budget problem: up to polynomially many arbitrary top
connector phases cannot erase all actual rank-threshold sources; one
preselected irregular periodic source retains a super-N log N lower.
Neither scalar drift nor the fixed-half-mask branch is required to
certify these arbitrary connector phases.

## Conditions and the additive-basis obstruction

The phase-modulus and background conditions cannot be omitted from a
universal adaptive-mask certificate. If S+S=Z/dZ, then for every nonempty
U, U+S+S=Z/dZ. With D=0, no nonempty V can satisfy the separation (4).
For example, d=m^2 and

\[
 S=\{0,...,m-1\}\cup\{0,m,2m,...,(m-1)m\}
\]

have |S|=2m-1 and S+S=Z/dZ: each residue is a+mb. This obstructs this
phase certificate when the connector count is comparable to sqrt(d).
It is not an actual-cost upper or a proof that every real source dies.
In (10), h is polynomial in A_0 while d is exponential in A_0, so the
proved adaptive construction is well within the required regime.

For general connectors g>=G, replace S by C_k and use its actual t.
Because repetition and the empty sum are allowed,
C_k+C_k=C_{2k}: concatenate two lists for one inclusion and split a list
of length at most 2k for the other. If there are h designated connector
residues, the number of multisets of at most 2k elements gives
t<=binom(h+2k,2k). For fixed k this is polynomial in h, while the growing
d remains exponentially large. The same boundary choice and proof apply
provided beta<=G, guaranteeing that all designated connectors really
lie in the chosen prefix. This last condition is additional; beta<=N/2
alone suffices only for k=1 top connectors.

Consequently, for each fixed gamma>0, the asymptotic conclusion extends
to any h<=A_0^2/s connectors with arbitrary phases and arbitrary physical
gaps g>=gamma N. Their k<=floor(1/gamma) is bounded, t is polynomial in
A_0, and beta/N=64t/d tends to zero, eventually below gamma. The actual
move bound Nd/(4096t^2) remains N^{3/2-o(1)}, with the same
Theta(NA_0^2/s) mandatory budget. The source mask is preselected from
the entire macroscopic connector set. This gives a local macroscopic-
connector extension of the low-budget family, without a phase-arc
assumption at any of those macroscopic scales. No assertion for arbitrary
growing k or arbitrarily small connector gaps is inferred.

## Independent verifier

`verify_agent_adaptive_phase_mask_many_connectors_61.py` constructs the
mask before running the input, verifies the disjoint phase separation,
and executes complete prefixes on distinct ranks and auxiliary binary
tags. It checks actual projection equality, crossing counts, global tag
step budgets, phase reachability, and exact physical partial-period
counts. Every smaller scheduled gap is executed and charged through the
exact global binary inventory identity. Cases include arbitrary phases
with an antipodal connector making the fixed half-mask certificate empty,
an odd nonaligned modulus, and a k=3 connector sumset. It separately
checks all 1953 sets S={0,c1,c2} at d=64, the additive-basis obstruction,
and four original-family parameter cases with exact huge integers.

Completed actual trajectory results:

| N | d | connectors | k | t | D | size U | size V | exact physical high/low counts | actual entry Inv | actual tail crossings |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 65536 | 256 | 1 | 1 | 2 | 0 | 64 | 128 | 8192 / 16384 | 537919488 | 1015306 |
| 65536 | 256 | 3 | 1 | 9 | 0 | 14 | 182 | 1792 / 23296 | 237571456 | 389359 |
| 262144 | 512 | 3 | 1 | 9 | 2 | 20 | 344 | 5120 / 88064 | 3379113216 | 2395829 |
| 262144 | 512 | 4 | 1 | 14 | 2 | 10 | 314 | 2560 / 80384 | 2580800000 | 1837051 |
| 262144 | 512 | 2 | 3 | 13 | 2 | 11 | 441 | 2816 / 112896 | 2286520814 | 2292039 |
| 4097 | 257 | 3 | 1 | 10 | 0 | 12 | 168 | 96 / 1337 | 872584 | 12944 |

In every row the fixed half-mask certificate is empty; the adaptive mask
retains the displayed actual stock. The k=3 case uses antipodal and
small connector residues whose sumset wraps around the circle, so the
earlier short-real-arc criterion also supplies no positive stock.

Exact original-family parameter checks:

| s | A_0 | h max | worst t bound | log2(d) |
|---:|---:|---:|---:|---:|
| 7 | 128 | 2340 | 5480281 | 49 |
| 8 | 256 | 8192 | 67125249 | 102 |
| 9 | 512 | 29127 | 848440384 | 211 |
| 10 | 1024 | 104857 | 10995200164 | 431 |

Each row verifies d>=128A_0^4, beta<=N/2, the strict background-drift
condition, and maximality of d with exact integers. These are parameter
checks, distinct from the manageable trajectory runs above.

```text
PASS: actual_adaptive_source_trajectories=6,
actual_rank_prefix_moves=86909, actual_rank_prefix_passes=31,
additive_basis_obstructions=3, all_gap_tail_passes=160,
arbitrary_phase_mask_cases=1953, connector_tag_steps=53828,
fixed_half_mask_failures=6, general_k_cases=1, nonaligned_cases=1,
original_family_parameter_cases=4, prefix_threshold_crossings=28450,
tail_threshold_crossings=7942528
```

The asymptotic conclusions come from (1)--(10) and the general fixed-k
argument, rather than finite-data extrapolation.
