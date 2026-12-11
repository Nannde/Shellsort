# A fixed dyadic tail pays translated children, but a real residue atom stays quadratic

2026-10-16. Root alone, continuing452 toward an entire-tail replacement
with all residue atoms checked. New not Lean-verified. Dyadic valuation,
geometric sums and finite restriction embeddings are classical; no
priority claim. Uses399's ACTUAL D_K child embeddings,390 shared-word
rank blocks and452's paid-prefix law. Gives a positive deterministic
class bound AND a literal quadratic obstruction on another ordinary
input. Does not exclude all schedules or change the final matching goal.

## One fixed word, chosen without knowing the remaining child

For offsets0<=d<H, process larger v2(d+1) first; within one valuation
process d in numeric ascending order. Call this full permutation P_H.
Its priority comparison is defined independently of H; its finite
words are consistent under restriction to smaller offset sets.
For example

    P_8=(7,3,1,5,0,2,4,6).

These are offsets: actual standard insertion gaps are H+d. The full
word has H passes and pays comparisonsH(H+1)/2 on EVERY N=2H input.
The positive results below concern moves, not cheap total time.

An isolated translated D_K child has consecutive actual color interval
I=[a,a+K),0<=a<=H-K. Its rank and position embeddings may be those
actually left by399's earlier history; every edge outside the child
is genuinely ordered forever. On local pivot d-a it pays K-(d-a),
and leaves the literal child from399. The next color interval is a
subinterval of I excluding the pivot, with width strictly less than K.

This includes real ordinary inputs with active left slots0,...,K-1,
active right offsets a,...,a+K-1 and relative valuesD_K. Give all dummy
left slots ranks below all participants and all dummy right slots
ranks above all participants. Additional available local pairs with
left local index>right local index are already ordered inD_K. Thus
ALL true active edges are exactly the translated triangular child;
no background gate is frozen or deleted from actual execution.

## Dyadic geometry gives a uniform 3K-2 actual moves upper

Use 1-indexed colors p=d+1. For the current interval, its first color
has the greatest power h=2^v2(p). This maximum is UNIQUE: if two
points of valuation h lay in the interval, an intervening multiple
of2h would have higher priority. Also the interval cannot contain
p-h or p+h, both of which have higher priority. Its distances left
and right from p are therefore each<h. In particular the actual
pivot fee, the distance to the interval's right end plus1, is<=h.

After that pivot the child stays on one side of p and is contained
in the previous interval. Its next pivot p' has |p'-p|<h, so

    2^v2(p')=2^v2(|p'-p|)<=|p'-p|<=K_initial-1.

Its valuation is strictly lower than h. This repeats along the
SAME actual nested child intervals. The first fee is<=K_initial;
subsequent distinct powers decrease by at least a factor2, starting
at mostK_initial-1. Consequently, for K>=1,

    W_(P_H)(translated D_K)
      <=K+2(K-1)=3K-2.                                  (1)

For K=0 the fee is0. This is an ALL-H/all-location deterministic
bound, not a finite conjecture about the sharper observed constant.
It does not require knowing a or K when choosing the word. Any colors
already processed in a real prefix are outside the remaining active
interval and are inert; omitting them from the same fixed tail changes
no moves. For vertex-disjoint isolated children whose cross-component
gates are ordered, linearity of actual fees gives sum(3K_b-2); there
is no independently attained maximum or component-word independence.

390's ordered-rank blocks give an explicit simultaneous class. All
blocks share ONE actual restricted word; cross-block gates are truly
inert. Their total active width is at mostH, so this class hasO(H)
deterministic moves under P_H. No such decomposition is asserted for
arbitrary numeric inputs.

## The changed tail really avoids452's second-moment debt on D_H

Choose k first colors uniformly without replacement as in452 and then
use the remaining P_H order. On D_H the paid prefix mean isH-E R_k,
where E R_k=(H-k)/(k+1). Its ACTUAL remaining component has widthR_k
and a consecutive, possibly translated, color interval. Applying(1)
to that SAME state proves

    E W_(random k-prefix, P_H tail)
       <= H+2 E R_k
       = H+2(H-k)/(k+1).                                (2)

The prefix's acquisition moves are included. The subtraction2 on a
nonempty child can improve this bound but is unnecessary here.
Unlike the ascending tail in452, this specified replacement is linear
on D_H for EVERY k, even k=0. This is a valid positive tail-regeneration
example on a proved closed class, not a general derandomization.

Even this restricted translated-D class cannot eliminate its H macro
passes when demanding universal band closure: for each color c there
is a real isolated D1 input whose only inversion edge has that color.
Every other band pass is a true no-op. Omitting c fails on that same
input. Thus all H colors are compulsory for closure of this class,
and quadratic comparison scans remain. This is consistent with420's
semantic basis lower, not a new unrestricted comparison lower.

## Every residue-pair atom inherits the actual restricted word

There is a simple exact all-input transfer, useful beyond the D_K
class. Fix integers q>=1,0<=r<q and m>=1 with q(m-1)+r<H. Take ANY
distinct-rank base macro input z on2m sites. In the H macro array put

    left participant u at position q*u,
    right participant v at right offset q*v+r,
    participant numeric rank = H-m + base rank.

Fill all remaining left positions with the H-m lower dummy ranks,
all remaining right positions with the H-m higher dummy ranks. This
is one ordinary permutation of0,...,2H-1. Every participant-dummy
gate is ordered forever, and keys remain in the participant slots.
Two participants have a real macro edge exactly when u<=v, because

    global offset = r+q(v-u),

and0<=r<q makes this nonnegative iff v>=u. The actual local color
d=v-u is therefore carried to real color r+q*d. For ANY parent band
word pi, arbitrary order and repetitions, literal complete passes give

    W_H(embed_(q,r)(z),pi)
      =W_m(z, restriction_(r+q*d)(pi)).                  (3)

The whole numeric output has the same participant projection at EVERY
pass. All non-atom passes still pay their real scans. No assumption
that input z is sorted inside either half is needed for(3).

This implies that every claimed all-input parent-word upper must also
hold on each legal restricted atom, at its actual scale. It is NOT
a free sum of worst inputs over atoms. Nor does it say the embedded
input holds q-order: arbitrary z can violate that retained constraint.
For a stronger retained entrance class, those real constraints must
be pulled back and the acquisition prefix paid. The transfer applies
to macro fixed-role words; smaller gaps in a full sorting schedule can
move keys into dummy slots and require a new whole-history argument.

## The same dyadic P_H contains a quadratic ASCENDING atom

Take ANY even q>=2, r=0 and m=floor((H-1)/q)+1. Apply(3) toD_m.
Every participant-participant active offset is q*d; since q is even,
v2(q*d+1)=0. They ALL lie in P_H's final valuation-zero level, which
is processed ASCENDING. Every other gate is genuinely inert.
Thus399's deterministic ascending D_m trajectory gives EXACTLY

    W_H(embed_(q,0)(D_m),P_H)=m(m+1)/2.                 (4)

For q=2, m=ceil(H/2), so this isH²/8+O(H), a TRUE quadratic worst
move family for this candidate word. The participant values are

    L_(q*u)=H+m-1-2u,
    R_(q*u)=H+m-2-2u, 0<=u<m,

with the low-left/high-right dummy fill specified above. All odd
offsets and all other off-atom passes make zero moves on the SAME
input at EVERY history point. Numerical global dyadic balance did
not imply dyadic balance of every divisor/residue atom.

More generally this family applies to any parent word whose restriction
to these q-multiple colors is ascending; the intervening colors may
be ordered or randomized arbitrarily. Repeated completed passes are
inert by preservation. It is a specified order-class lower, not an
all-schedules lower. In particular it does NOT refute general uniform
random full words, whose atom restriction is itself uniformly random.

Append larger ascending keys to reach ANY N>=2H. All inversions stay
inside the first2H sites and span<2H. Every genuinely completed old
gap>=2H is a zero-move pass and pays its comparisons. The H-band
complete insertion chains reproduce the same core swaps: later keys
are larger and never shift. Each band pass has comparisonsN-(H+d),
including its extra insertion positions. Thus(4) survives as a real
lower-band history with the long-span barrier, not an abstract
truncation of long insertion chains. No unpaid small retained q-order
is claimed: this source is generally NOT q-sorted.

## Random prefixes do not repair this atom at logarithmic length

On this SAME atom source, take a uniform ordered k GLOBAL-color prefix
then the remaining P_H tail. Its initial active width is m, with
H total colors. The active child widthR evolves under the same full
exposure kernel as452 but starts at m, not H. It has the law

    R_k = min(m, M_k) in distribution,
    P(R_k>=s)=binom(H-s,k)/binom(H,k), 1<=s<=m,          (5)

where M_k is the minimum of k sampled labels0,...,H-1, emptyminH.
Again this is distributional, not the minimum of physical colors on
the same run. The uniform prefix pays m-E R_k. Its remaining component
colors are still multiples ofq, so the P_H tail restricts to ascending
LOCAL colors on that actual child, giving feeR_k(R_k+1)/2. Hence

    E W_total
      =m+E binom(R_k,2)
      =m+sum_(s=2)^m (s-1) binom(H-s,k)/binom(H,k).      (6)

All acquisition moves and the actual changed tail are included. For
q=2 the sharp linear WORD-mean threshold is still k+1=Omega(sqrtH).
For the upper bound, truncate the minimum in452, giving excess at
mostH²/[(k+1)(k+2)]. For necessity choose
t=floor(H/[2(k+1)])<=m: by a union bound on the k sampled labels,
P(M_k>=s)>=1-k*s/H>=1/2 for s<=t. Thus the excess is at least
t(t-1)/4. If k=o(sqrtH) this is superlinear; for k=Theta(logH) it
isTheta(H²/log²H). If k/sqrtH->c>0, truncation at m affects the
untruncated moment by at mostO(H² exp(-k/2)), and

    E W_total/H -> 1/2+1/c².                            (7)

This does not impose a random-prefix lower on other tails. It shows
why the positive source guarantee(2) is insufficient as a parent
schedule theorem: the same tail must be tested after actual residue
restriction, on a compatible source, with the prefix fully paid.

## Implementation, verification and next proof boundary

`scratch_root_dyadic_interval_tail.py` has no writes. It returns the
fixed word, exact one-child trajectory/certified class bound, explicit
ordinary atom embeddings and the exact prefix/atom formula(6). Entry,
word and finite-sum limits return UNKNOWN without the corresponding
numeric answer. The word implementation is independent of the verifier's
sorting by v2; the verifier uses literal ordinary insertion histories,
not the one-child transition to calculate the actual costs.

Final independent audit:4060 ALL translated interval ordinary inputs/
86275 actual complete-pass checkpoints/8096 effective pivot geometry
checks;300 omitted-color literal fixed points;16071 complete ordered
random-prefix+same-tail histories/35 exact mean checks;32 growing
residue witnesses/2120 all-pass checkpoints/1560 true inert off-atom
passes/560 active atom transfers, plus32 larger-N embeddings with
actually paid old gaps;21 shared-GLOBAL-word ordered-rank block cases;
13110 ALL small ordinary base inputs/local orders on9 atom geometries,
with135002 literal generic atom pass checkpoints;560 independent
truncated-minimum chain moment checks;80 repeated/omitted-color generic
atom words and31 checks that the bad source does not hold stride order;
3 UNKNOWN-without-answer and
3 invalid-model rejections. All passed. No old frozen verifier/audit
was mutated or rerun. New not Lean-verified.

UNREGISTERED diagnostics additionally enumerated exact fixed-word
rank-path maxima atH2..10, with separate literal witness replay; those
finite maxima are not used as global upper evidence. The sharper
observed translated-child ratio<=3/2 atH<=256 is NOT a theorem here;
the proved bound is(1). The all-H quadratic counter(4) replaces any
hope of a general linear upper for this word; no finite extrapolation
is used to reject that candidate.

The main new requirement is explicit: a global scheduling geometry
must remain effective on its ACTUAL induced residue orders, or pay
the prior retained constraints that prohibit the bad atom. Merely
balancing the global numeric interval repairs399/452's one-child
family but leaves this real atom quadratic. Possible next structures
include recursive residue-compatible orders (earlier bit-reversal
bounds/lower families must be respected), or paid retained-semigroup
constraints with433's ENTIRE-tail dual; neither is proved optimal here.

The all-schedules worst moves/comparisons matching goal, joint full
uniform static/innovation budget, all-divisor/rank-residue occupation,
all-N construction and comparison transfer remain OPEN. Poonen's
audited comparison lower and Pratt upper are unchanged; move optimum
remains independent. Secondary uniform-original-INPUT expected TOTAL
NlogN is separate and OPEN. Goal ACTIVE, no completion claim.
