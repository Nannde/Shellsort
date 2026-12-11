# One schedule-dependent semigroup source from cyclic random-subset heights

2026-10-27. An explicit exact-Apéry finite-length export of the existing
cyclic Cayley source mechanism, with exact finite boundaries. The
semigroup may be chosen from a prescribed fixed schedule;
the resulting ONE original input then follows the entire word. This is
not a universal common-law lower and does not by itself improve the
known unrestricted Shellsort complexity order.

PROVENANCE CORRECTION: after this derivation, root identified the existing
October 14 section 384,
scratch-root-cayley-density-grid-finite-source-approximation.md. Its
half-cover Cayley ball argument, Bernoulli density grid and polynomial
conditional-expectation selector are EXACTLY the mechanism reused in
AR2--3 and AR7 here, based on sections 379/382/383. Those mechanisms are
not new mathematical progress of this continuation. The present export
uses the EXACT Apéry costs a_r (rather than the common-cone floored gap
allowances), handles every finite ell through phase windows and the
min-gap reversal alternative, and records the explicit AR1/AR2 inversion
formula, always-numerical schedule window and finite counting gate.
These are consequences/refinements of the prior source route, with no
claim of a new basic random-subset theorem or final asymptotic lower.

## AR1. Statement

Let S be a numerical semigroup with multiplicity m>=2, Frobenius number
F, and Apéry representatives a_r=min{s in S:s congruent r mod m},
0<=r<m. Put Amax=max_r a_r=F+m and J=ceil(log_2 m)+1. For EVERY integer
ell>=2 there is an ordinary permutation x of length ell which is
s-sorted for every s in S and satisfies

    Inv(x) >= ell*min(ell,F+m)/(2048 J).             AR1

For every N>=ell, copying x into consecutive rank blocks of length ell,
with an increasing remainder block, gives ONE ordinary length-N input X
which holds every s in S AND every gap >=ell, with

    Inv(X) >= N*min(ell,F+m)/(4096 J).              AR2

No independent reversal is chosen for different holes or thresholds.
All raw ties are stably rank-refined once, preserving actual S-orders.

## AR2. Directed cyclic Apéry heights

The Apéry vector is nonnegative, a_0=0, and obeys

    a_(r+d mod m)<=a_r+a_d.

For t>=0 let B_t={r:a_r<=t}. If |B_t|>m/2 then B_t+B_t is the whole
cyclic group: B_t and z-B_t intersect for every z. Subadditivity then
gives Amax<=2t. Hence

    t<Amax/2 => 1<=|B_t|<=m/2.                    AR3

Fix integer 1<=R<=Amax/2. For a subset T of residues define

    f_T(r)=min(R,min_(s in T) a_(r-s mod m)),

where the empty inner minimum is infinity. In particular f_empty is the
constant R. Every such height is integer-valued in [0,R] and satisfies

    f_T(r+d)-f_T(r)<=a_d.                          AR4

The uncapped minimum obeys this by subadditivity; truncation at R
preserves the one-sided inequality because the cap is monotone and
1-Lipschitz. This is a directed inequality; no false symmetrization of
the Apéry quasimetric is used.

## AR3. A self-contained global-average spreading lemma

For each j=1,...,J independently include each residue in T with
probability p_j=2^(-j). We only use one such subset in the final source.
At a threshold 0<=t<R, write b=|B_t|. Choose
j=ceil(log_2 b)+1, so 1/(4b)<p_j<=1/(2b), and this j is in the range.
For uniform ordered residues u,v, the two translated balls have size b.
Let k be their intersection size. Their average intersection is b^2/m.
The exact random-subset probability is

    P(f_T(u)>t, f_T(v)<=t)
       =(1-p)^b [1-(1-p)^(b-k)].                  AR5

Bernoulli gives (1-p)^b>=1-pb>=1/2. Also, for d<=b,

    1-(1-p)^d >=pd(1-p)^(d-1)>=pd/2,

because pd<=1/2. Averaging AR5 over u,v and using b<=m/2 gives

    E_(T,u,v) 1{f_T(u)>t>=f_T(v)}
       >=(p/4)(b-b^2/m)>=pb/8>1/32.

For each t at least one j has this bound. Sum over all j and integrate
t from 0 to R. Swapping u,v supplies the other orientation. The finite
layer-cake identity therefore yields

    sum_(j=1)^J E_T [m^(-2) sum_(u,v)|f_T(u)-f_T(v)|]
       >= R/16.

Consequently there is ONE j and ONE T such that its height f satisfies

    H(f):=m^(-2)sum_(u,v)|f(u)-f(v)| >=R/(16J).     AR6

This is an existence proof on a finite family. It also has a direct
conditional-expectation realization, described at the end of this note;
it does not require enumerating all subsets or looping up to a large R.

## AR4. True S-orders and unit inversions of one periodic raw source

Define on the integer line the actual scalar raw sequence

    Y(i)=i-f(i mod m).

For any s in S, AR4 and a_(s mod m)<=s imply Y(i+s)>=Y(i).
Thus every finite consecutive restriction is weakly S-sorted. Refine its
keys by the lexicographic order (Y(i),i), then rank them once. This yields
an ordinary permutation preserving every S-order. It has exactly the
strict raw inversions, since equal raw keys at increasing physical sites
receive increasing refined ranks.

Let I be the number of raw inverted pairs per period, counting each
unordered residue pair with all its valid positive physical lags. For
r<s, write d=s-r and z=f(s)-f(r). If z>=0, the number of inverted pairs
from r to s+km (k>=0) is at least z/m-1. If z<0, count pairs from s to
r+km (k>=1), again at least |z|/m-1. All these inverted pairs have
physical span less than R. Summing once over r<s gives

    I/m >= H(f)/2-(m-1)/2.                        AR7

Choose a consecutive window of length ell, with starting phase averaged
uniformly over the m residues. If ell>=2R, its expected inversion count
is at least (ell-R) I/m>=ell I/(2m): each lag d<R keeps ell-d starting
sites and its true periodic inversion frequency. SOME window attains
that expectation. It is one actual finite raw array; stable rank
refinement preserves both these inversions and all S-orders.

## AR5. Removing the additive m term and all small-length exceptions

Put L0=min(ell,Amax). If L0>=8 choose R=floor(L0/4), so
L0/8<=R<=ell/4 and R<=Amax/2. If R>=32Jm, AR6--7 give I/m>=R/(64J),
and the selected finite window has at least

    ell R/(128J)>=ell L0/(1024J)

inversions, stronger than AR1.

If R<32Jm and ell>=m, reverse the keys in consecutive m-blocks, with
increasing rank ranges across blocks. This ONE ordinary input is
S-sorted because every positive s in S is at least m. Its inversion
count is at least ell(m-1)/4>=ell m/8, hence at least
ell R/(256J)>=ell L0/(2048J). If ell<m, the entirely reversed ell-block
has no nonvacuous S-order to satisfy and has at least ell^2/4 inversions.
If L0<8, the same m-block/whole-block alternatives give at least ell/8,
which again exceeds the right side of AR1. This proves every finite
case without an unstated asymptotic threshold.

Finally, the rank-block copies in AR2 retain all S-orders within each
copy and have increasing values across copies; a gap >=ell always
connects different copies. There are floor(N/ell)>=N/(2ell) complete
copies, proving AR2 with the displayed constant.

## AR6. Schedule use, scope and next obligation

Given a fixed word, integers 2<=beta<=ell<=N, form

    S=< all scheduled gaps in [beta,ell), ell,ell+1 >.

The two additional generators ell,ell+1 make S numerical for EVERY word
and cutoff, with multiplicity m>=beta. They are not unpaid executed
passes: AR2's ORIGINAL rank-block input already holds every gap >=ell.
AR2's input holds the selected actual gaps AND all gaps >=ell.
All scheduled gaps >=beta are therefore initially sorted and stay sorted
through the actual complete history; their successful moves are zero.
Every remaining actual move has distance below beta and decreases
ordinary inversions by less than 2beta. The SAME original input thus
forces

    W_word(X) >= N*min(ell,F(S)+m)/(8192 J beta).     AR8

with the always-defined numerical S above. No finite Apéry set is
silently assigned to a nonnumerical cutoff subset. If that subset was
already numerical, adjoining ell,ell+1 can reduce F and weaken this
particular certificate, so either valid numerical semigroup may be
used. The adjoined generators remove a scope exception; they do not
make the resulting optimized lower asymptotically stronger by themselves.

This is a concrete schedule-dependent all-history lower certificate.
It replaces the binary-pattern r^(-2) inversion-density factor by a
1/log(m) factor for windows below the Apéry height. The optimized
unrestricted comparison order has NOT been improved by this note:
the relation between that height, the number and location of selected
gaps, and jointly useful windows still needs a stronger global argument.
Independent per-window lower maxima must not be summed.

## AR7. Exact constructive selection with large encoded heights

The expectation of H(f_T) for a fixed p is a finite sum over translated
balls B_t and their unions, by AR5 and layer cake. Balls change only at
the at most m distinct Apéry values below R. Thus integrate on those
O(m) intervals, using their exact integer lengths. Numeric R may have
arbitrarily many bits; no loop of R iterations is needed.

After some subset memberships have been fixed, let U be the unassigned
roots and I the roots already included. For any residue-root set C,

    P(T intersects C is empty | current memberships)
      =0,                       if I intersects C;
      =(1-p)^(|C intersects U|), otherwise.

Replace the unconditional ball/union probabilities by this formula.
The conditional expected H is therefore computable by rational arithmetic
in polynomially many operations in m and the encoded heights. Choose j
with maximum initial expected H, then decide each root's membership by
whichever option has larger conditional expected H. The current expected
value is the p-weighted average of those two options, so it never falls.
After m steps there is one concrete subset T whose H satisfies AR6.

For p=1/d with integer d=2^j, all terms at one conditional stage have
common denominator d^(|U|). A probability with k unassigned roots in C
has numerator (d-1)^k d^(|U|-k), or zero when I intersects C. Ball-union
terms can be grouped by their bit masks. This gives an exact finite
construction of the height, even when R is much too large to materialize
the resulting ordinary array. It does not declare a literal execution
on such an unmaterialized array to have occurred.

Fresh independent constructive check:
scratch-agent-oct27b-lower-apery-conditional-source.py and its separate
audit select all 129 conditional bits across 21 semigroups, through m=15
and 61-digit heights. Every conditional expectation is checked exactly
to be nondecreasing and the final spread equals the deterministic height's
direct pair spread. Smaller cases also compare with ALL subset heights.
The numeric height is handled through at most m+2 breakpoints, not by
enumerating its magnitude.

## AR8. A finite sparse-window gate without a large-generator hypothesis

For the fixed-word/cut construction of AR6, let r be the number of
DISTINCT scheduled gaps in [beta,ell), and put k=floor((ell-1)/beta).
The adjoined ell and ell+1 cannot occur in a representation of a value
below ell. Every such representation using the actual r gaps has total
coefficient sum at most k. Therefore there are at most binom(k+r,r)
expressible values below ell, including zero. If

    binom(k+r,r)<beta,                             AR9

then fewer than beta<=m such values exist. All m Apéry representatives
cannot lie below ell, so Amax=F+m>=ell. The whole-history source bound
in AR6 now gives

    max_x W_word(x)
      >=N ell/[8192 beta(ceil(log_2 ell)+1)].        AR10

The original input here is constructed from THIS prescribed gap set;
it is unchanged through the actual full word. All scheduled high gaps
remain genuinely inert, arbitrary order and repetitions included. The
word's actual scans and comparisons remain in place, with C>=W.

This finite applicability condition uses elementary coefficient counting
and the exact-Apéry source export; it needs no assertion such as
a_1>=r^(9r).
Conventional optimization of such sparse windows still has the known
unrestricted logarithmic-denominator order. AR10 is not advertised as
a new final asymptotic Shellsort lower or a refinement of the classical
exponent constant without a separate comparison to the primary papers.

The separate literal audit
scratch-agent-oct27b-lower-apery-random-subset-source.py checks 32 numerical
semigroups, 6,696 feasible subset heights, 19,915 exact ball-overlap and
expectation identities, 1,358 finite phase windows and 254 selected
ordinary rank sources. A nontrivial large-spread branch at S=<3,1000>,
ell=2048,N=4113 constructs a true original input with 399,434 inversions.
The nonmonotone repeated word (2049,1000,3,1000,2,3,1) has every gap>=3
actually inert for the ENTIRE history, and its real complete insertion
execution pays 200,566 moves, 225,297 comparisons and 24,733 scans before
sorting. These fresh tests calibrate the all-size proof; they do not
substitute for it or rerun old registered audits.
