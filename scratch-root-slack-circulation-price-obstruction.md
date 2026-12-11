# Conserved slack does not pay its own actual rank circulation

2026-10-14. This note gives a parameter-uniform state representation and
an exact real cycle whose average cost defeats two proposed local budget
coefficients. The slack/particle model, stars-and-bars count, and cycle
potential argument are classical. The Shellsort marked-rank fees and
prefix-padding invariance reuse earlier registered interfaces. No claim
of priority or Lean verification. This is not a matching complexity bound
over all input-independent fixed gap words.

## Exact two-anchor geometry, for every coprime k,p

Let k>=2,p>=1 and gcd(k,p)=1. At an increasing rank cut of a genuine
k-sorted array, the low keys occupy prefixes in the k physical residue
chains. Write their counts a_r. Requiring p-sortedness is equivalent to

    a_((r+p) modulo k) <= a_r+floor((r+p)/k).

Remove a common minimum from the counts. Define the nonnegative slack

    sigma_r=floor((r+p)/k)+a_r-a_((r+p) modulo k).

The residues r+p permute0,...,k-1, so sum_r floor((r+p)/k)=p and
sum sigma=p. Conversely, any weak composition of p into k parts reconstructs
one count vector up to common translation: set a0=0, follow the single
p-step residue cycle, and use

    a_((r+p) modulo k)=a_r+floor((r+p)/k)-sigma_r.

The final cycle closes because the differences sum to zero. Normalize the
minimum to0. This is a bijection, not a relaxation or a statement about
expected counts. A normalized state has a finite lower-rank ideal; reading
that ideal's physical sites in increasing order gives a legal rank prefix
realizing the state. For a particular small finite N, additional capacity
bounds still restrict which states occur.

Thus the unrestricted normalized state count is

    binom(p+k-1,k-1).

Adding a rank of color r increments a_r and moves **one** slack unit from
site r-p modulo k to site r. The edge is legal precisely when that donor
has positive slack. In the p-step order this is a directed nearest-neighbor
particle hop on a circle with conserved total p. The graph is strongly
connected: particles can be routed around the directed circle from any
composition to any other. Its total number of edges is

    k binom(p+k-2,k-1).

At each state the in-degree and out-degree both equal the number of its
positive slack coordinates. This Eulerian geometry does not identify the
actual fee: the fee still comes from executing the full chosen gap word
on the same marked threshold pair.

If a nonempty legal rank cycle returns to the normalized state, its
unnormalized count increment is equal in every coordinate. Say that
increment is h. Then its length is kh and each original color occurs
h times. Repeating the cycle is a legal continuation of **one** original
rank path. Common translation adds a full lower-key physical prefix and
translates the tail, preserving its larger-endpoint inversion fees.

This uniform representation makes the missing quantitative question
precise: a conserved population is not automatically a bound on its
fee-bearing circulation. The representation itself is not an efficient
optimizer or a final Shellsort theorem.

## The actual fixed-word fee

For a count state a and next original color r, the smaller-rank set is
B={s+kj:0<=s<k,0<=j<a_s}, and the marked rank occupies z=r+k a_r.
At each q-pass charge the smaller keys of B to the right of z on its
q-chain. Sort both B and B union{z} as binary sets; their one-position
difference is the actual marked output site. Continue this same pair
through the entire word. This gives G(a,r), the larger-endpoint inversion
fee of that rank over all complete passes. It is not §306's per-rank
smaller-endpoint convention, though both totals equal actual moves.

For a normalized-state potential H and a proposed constant rank budget
lambda, inequalities

    G(a,r) <= lambda+H(next)-H(a)

imply that every closed rank cycle has mean fee<=lambda. The argument
holds for any real-valued H, irrespective of polynomial degree or formula
complexity. Adding a finite cyclic rank phase does not help: repeat the
cycle enough times to return to that phase as well. A potential with
unbounded absolute-count drift is outside this statement; its finite
endpoint difference would have to be paid in the resulting input bound.

## A real circulation exceeds both k and the conserved mass p

Fix k=256,p=257 and the input-independent suffix

    Q=(255,254,...,2,1).

The accompanying witness lists one exact normalized count vector a of
length256, minimum0, maximum33, sum3506. Its slack is nonnegative, sums
to257, and has positive coordinate255. Increment original colors in
order0,1,...,255. The first hop is enabled by that final positive slack;
each next hop can use the unit just delivered by the previous hop. The
cycle is legal and ends at a+(1,...,1), hence at the same normalized state.

The whole actual rank-cycle fee is exactly

    sum_(r=0)^255 G(a+e0+...+e_(r-1),r)=74576,
    mean fee=74576/256=4661/16=291.3125.

The witness's affine source for the same rank cycle is

    X_i=i+v_(i modulo256), v_r=3506-256a_r.

The mean of v is0, its maximum absolute value is4942, and its residue
map is a common translation, so the keys are distinct. All256/257 old
orders hold. The complete Q orbit ends at v=0.

An independent direct affine pair-floor count checks all255 passes,
including noncoprime gaps, without importing the fast runner. Separately,
literal insertion on finite actual sources assigns every successful
exchange to its larger original rank. The first256 cycle ranks match
all256 saved rank fees and all255 direct periodic stage sums. This is
one actual source and one actual word, not independently chosen pass
maxima or a marginal-law mixture.

Since74576>256² and74576>256*257, no normalized-state potential can
satisfy the displayed edge inequality with lambda256 or lambda257 on
all legal states for this Q. This is a cycle-mean obstruction, stronger
than a single expensive edge which might have been absorbed by a potential
increment. It does not exclude larger linear-in-k constants or a different
gap word, and does not say that any O(Nk) conditional budget is impossible.

## Exact finite boundary, without a periodic-to-finite upper assumption

To build the original finite permutation, first assign the3506 lower
ranks to B(a) in increasing physical-site order. Repeat the legal colors
0,...,255 exactly t times, putting each new rank in its color's next slot.
Finally fill every remaining physical hole in increasing order with larger
ranks. The maximum occupied physical site gives, for every t>=1,

    N_t=256t+8438,
    W_Q(x_t)=74576t+1038322.

The source is genuinely256/257-sorted. The prefix rank fees are fixed.
Every repeated cycle gains256 ranks and74576 actual fees by common-prefix
translation. The final holes and their rank-fee configuration are shifted
by256t, so their fee is also independent of t. Therefore the exact affine
formula follows for **all** positive t, not just the replayed cases.

Literal complete insertion histories were independently replayed at
t=1,2,4,125, with all rank-cycle and stage credits checked. At t125:

    N=40438, W=10360322>256N=10352128.

More generally W_Q/N tends4661/16, so neither256N+O(1) nor257N+O(1)
is a valid uniform bound over this anchored domain. The earlier finite
boundary deficits are kept explicit; no protected-interior estimate is
substituted for the exact complete-array fee.

For standard comparisons, C=W+sum_(q=1)^255(N-q)-R. The original
256-sortedness is preserved at every complete pass. Each q-chain is a
merge of at most256 increasing old-residue subsequences, so it has at
most255 nonroot minimum records. Hence R is bounded by a constant
depending only on k, and this source family has comparison density
4661/16+255=8741/16 as t grows. This is a witness leading coefficient,
not an exact comparison optimum over the anchored class.

## Verification and relevance to the full goal

Standalone integer/Fraction verifier imports no optimizer, discovery
script, old map, or fast affine kernel. It verifies255 direct periodic
passes,256 legal cycle edges, four actual finite complete histories,
1024 actual cycle-rank credits,1020 literal complete passes, and all
displayed exact finite boundary values. A separate small-parameter audit
of the uniform slack bijection checks24 coprime(k,p) pairs,2556 states,
7975 edges, donor conditions, and degree balance. General geometry follows
from the analytic difference reconstruction, not those finite checks.

The current burst candidate has other retained constraints and actual
nonsemigroup connectors. This source is not claimed to survive that
candidate's full prefix, so it is not a candidate counterexample or a
lower bound over all fixed schedules. The result prevents paying an
all-scale local budget merely by counting conserved slack units and adding
a state potential. A positive proof must price their actual circulation
with the full retained constraints or prove that the scheduled connectors
exclude the expensive orbits on the same original history.
