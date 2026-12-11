# Exact cut reserves at completed divisor barriers retain the paid prefix

2026-10-14. Root continues after section362, alone. This supplies an all-N
exact maximum of the real cut reserve in a completed residue-class image,
and an honest paid-prefix-plus-reserve equality using the existing271
barrier independence. Chain scheduling/ratio order and barrier symmetry
are classical; no priority or Lean claim. This is not an unrestricted
word upper or the balanced candidate's full-prefix budget.

## The actual cut reserve is an ordinary cross-cut inversion count

For any permutation y and physical cut1<=h<N,

    Psi_h(y)=sum_(i<h)y_i-h(h-1)/2
            =#{i<h<=j:y_i>y_j}.

Each prefix key has y_i smaller numerical ranks globally and a certain
number of them inside the prefix; summing that internal count gives
h(h-1)/2. Thus362's rank-excess reserve is exactly this one-input cross-cut
inverse count, not an expectation or independently selected token positions.
Its decrement under a cross-cut exchange is the numerical rank span.

Fix a gap d>=1. In each actual physical d-chain r, let

    n_r=number of its sites in[0,N),
    l_r=number of its sites in[0,h), b_r=n_r-l_r.

Ignore empty chains when d>N. Every d-sorted input is one interleaving
of increasing chain rank lists. In the global rank order each chain has
its l_r LEFT-prefix tokens first, then its b_r RIGHT-suffix tokens. Its
within-chain cross-cut inversions are zero.

For a pair of chains r,s, cross-cut inversion rewards occur when a suffix
token of one chain receives a smaller rank than a prefix token of the other.
The two directions cannot both give a positive reward: r-suffix before
s-prefix would put completion of r's prefix before completion of s's prefix;
s-suffix before r-prefix requires the strict opposite. Therefore the total
pair reward is at most

    max(b_r l_s,b_s l_r).

These are not generally interchangeable independent maxima. Here they ARE
simultaneously attained: order whole chain blocks by decreasing b_r/l_r,
treat l_r=0 as infinity and use a fixed tie order. Assign consecutive
numerical ranks to each complete chain in that order. Every chosen earlier
block supplies all its suffix tokens before every later prefix token, so
for EVERY pair its reward is exactly the larger product. Thus

    max_(y d-sorted) Psi_h(y)=sum_(r<s) max(b_r l_s,b_s l_r)=:M_(N,d,h).

This proves all-N maximum and constructs ONE actual attainer, including
unequal chain lengths, h not divisible by d, chains entirely on one side,
d=1, and d>=N. It is an exact finite value, not a continuous matching
relaxation. It does not prove simultaneous maxima across different h.

## Nontrivial completed class images still have a quadratic middle reserve

For EVERY d>=2 and N>=2,

    M_(N,d,h)>=h(N-h)/4.

Indeed max of the two pair products is at least half their sum, so
M>=one half[h(N-h)-sum_r l_r b_r]. The actual strided chain counts satisfy
sum_r l_r b_r<=h(N-h)/2. For d>=3 and h>=2, each l_r<=ceil(h/d)<=h/2;
for h=1 its sole chain has b_r=floor((N-1)/d)<= (N-1)/2. For d=2 and
even h the same maximum-count argument holds. If h is odd, l_0-l_1=1
while the suffix starts in residue1, so b_1>=b_0; hence the dot product
is h(N-h)/2+(b_0-b_1)/2<=h(N-h)/2. These cases prove all endpoints,
including d>=N. Taking h=floor(N/2) gives a uniform quadratic reserve.

Thus a proposed small residual gate which dominates Psi_h uniformly over
the completed d-class image cannot be near-linear for any d>=2. This is
a limit of the WEIGHTED cut-reserve proof route, not a unit-move lower:
a large numerical-rank-span flux can still be supplied by few long swaps.

## The paid prefix is genuinely compatible at this barrier

Let P be ANY fixed word whose gaps are all multiples of d and whose
complete output fully sorts every d-class on EVERY input; ending in d
is sufficient. Let C_P denote either actual standard moves or comparisons.
Existing271's completed-barrier theorem says every d-sorted output y
has a preimage attaining the SAME prefix maximum: choose the internal
relative permutation in each d-class that maximizes its fixed scaled
local word, keeping that output's original class rank sets.

Consequently, for the SAME original input and the REAL completed checkpoint,

    max_x [C_P(x)+Psi_h(Px)]=max_x C_P(x)+M_(N,d,h).

This is an equality of a paid prefix plus genuine remaining reserve, not
a substitution of different stage inputs. It is valid for nondivisor
transitions, repeats and arbitrary orders INSIDE the multiple-d prefix,
provided the completed class barrier is actually reached. It cannot be
asserted for an arbitrary prefix just because its image is constrained;
the active cost-weighted fibers of270 remain essential there.

For the single first pass P=(d), prefix maximum moves AND comparisons are

    A_(N,d)=sum_r binom(n_r,2).

Reverse each chain of the constructed maximum-reserve output to obtain
one original input with BOTH prefix fees exactly A_(N,d) and postreserve
exactly M_(N,d,h). This is a concrete simultaneous attainer with original
rank labels, finite boundaries and true standard comparison records.

If a fixed suffix Q sorts every output, its successful cross-cut exchanges
have numerical rank-span sum exactly Psi_h(Px). Therefore the displayed
maximum is also an exact paid prefix plus REAL suffix weighted-flux
maximum, for any such SAME fixed sorting suffix. It does not say the
suffix unit-move count attains that reserve: large-rank-span exchanges can
be much cheaper, as the earlier counterexamples explicitly show.

The result gives a precise calibration for any potential relying on
completed divisor barriers. A positive all-input proof still must pay the
between-barrier nondivisor routing and couple the cut/gap budgets, rather
than independently summing M over cuts or calling weighted flux unit cost.
The unrestricted Shellsort matching complexity problem remains open.
