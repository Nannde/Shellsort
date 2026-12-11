# Every actual marked rank path has one exact genuine q-periodic completion

2026-10-17. Unregistered positive wholeword realization. This is a POINTWISE
named-key reduction; it does not replace a worst ordinary average by a
periodic average. Unlike averaging/near-periodic rounding, the marked-key
path and fees here have ZERO error for the entire fixed word.

## One legal adjacent rank edge

Let X be the genuine rank-separated extension of an ordinary permutation
of length N holding q and a collection G of positive gap orders. Fix one
actual numerical rank u. Let B={i:X(i)<u}; its first-HIGH q-frontier has
one physical site p_s congruent to s modulo q. The actual rank-u key is
at one of these sites, say p_r. Both B and B+{p_r} hold G and q because
they are the two true adjacent threshold ideals of X.

Build a finite directed graph on the q frontier runners. For every s and
g in G write, uniquely,

    p_s+g=p_t+ell q.

Since B holds g, ell>=0. When ell=0 add the edge s->t. Every such edge
strictly increases the genuine physical frontier site, so the graph is a
DAG. Moreover r has no incoming edge: an edge s->r would say
p_r-g=p_s is HIGH, contradicting the g-order of B+{p_r}.

Choose ONE topological ordering sigma_s in{0,...,q-1}, with sigma_r=0.
Define the entire integer affine array by

    Y(p_s+kq)=sigma_s+kq,      k in Z.                     (SCY1)

Physical runner residues are distinct and the sigma_s are distinct rank
residues; hence Y is a genuine integer bijection, with
Y(i+q)=Y(i)+q. Its threshold0 lower set is EXACTLY B, and its named key0
is at the SAME physical site p_r.

## Every held entry gap is inherited

At any site p_s+kq, the value after adding g is
sigma_t+(k+ell)q. If ell>=1 it is automatically greater than sigma_s+kq.
If ell=0, the topological order gives sigma_s<sigma_t. Thus Y holds all
G and q on the entire physical line. There is no ell<0 case, by the
actual lower ideal. Translation by q proves every lifted inequality.

For the main entry G={q+1}, this gives a genuine q,q+1-sorted integer
periodic source at the exact original physical frontier sites. One can
include any finite set of additional genuinely held entry orders in G;
the same proof and source construction apply simultaneously.

The source charge need not initially be zero. Writing p_s=s+qa_s gives
sum_(s<q)Y(s)=q(q-1)/2-q sum_s a_s. Adding the integer sum_s a_s to ALL
values makes the source zero-charge, with unchanged comparisons and
motions. Its distinguished key then has that shifted integer value.
For a pointwise maximum-key theorem this normalization has no cost.

## The SAME wholeword key trajectory is exact

Take ANY fixed finite word of complete ordinary gap insertion passes,
with arbitrary order, repeats, vacuous ordinary gaps, and pass count.
Thresholding commutes with each complete pass. Therefore the threshold0
binary orbit from Y is the SAME orbit as the threshold-u binary orbit
from X at EVERY checkpoint.

The destination of the named rank-u key under one complete g-pass is
the first HIGH site on its actual g-chain after sorting that binary lower
set. The number of its smaller-endpoint successful insertion shifts is
exactly the number of HIGH keys preceding its source site in that same
g-chain, counted BEFORE the pass. Both quantities depend only on the
common binary lower set and the current genuine named-key site; they do
not depend on the internal ordering of other HIGH keys.

The two named keys start at the same site. Induction consequently gives
at EVERY pass

    position_Y(key0)=position_X(key u),
    m_g^Y(key0)=m_g^X(key u).                              (SCY2)

No matching-parent assumption is required for SCY2: complete insertion
and threshold commutation suffice. If the original actual word has the
genuine2g,3g matching parents, its named successful count is0 or1, and
so is the shadow key's count. The shadow's OTHER threshold states need
not inherit accidental parent orders that first appear later in X;
SCY2 never assumes that they do.

Ordinary finite boundary effects are exact. The extension of X has no
cross-block inversions; its complete passes restrict to the ordinary
finite passes. A gap vacuous at N can move other shadow keys but cannot
move the distinguished key or charge it, because the common true
adjacent threshold orbit has no such event.

## Exact scope of the resulting reduction

For every genuinely held entry collection G and every fixed word w,

    max_(ordinary x holding q,G) max_key m_w(x,key)
       <= sup_(genuine q-periodic Y holding q,G) max_key m_w(Y,key).
                                                                  (SCY3)

The shadow Y depends on the chosen actual rank cut and key. Different
keys of the SAME ordinary input can require different topological
rankings sigma and different periodic shadows. Therefore it is INVALID
to replace the right side by a periodic per-period AVERAGE cost, or to
sum favorable periodic windows as if they were disjoint real sources.
This distinction is necessary: registered439, in
`scratch-root-rank-cycles-spatial-period-completeness.md`, exhibits entry
<4,5>, word(3,2,1) with genuine primitive-period5 density7/5 while all
4-period loops give at most5/4. Its word(7,6,3,1) has primitive-period9
price13/9, beyond the entire period-divides420 class. SCY3 does not
decompose rank cycles or preserve periodic AVERAGE prices; its shadows
represent one distinguished key at a time.

A uniform pointwise periodic marker bound Clogq for one paid compression
word would, however, immediately imply the actual ordinary wholeword
bound W<=CNlogq for all N, with no averaging defect or stitching term.
This makes the direct marked affine smoothing route sufficient for the
true ordinary moves objective. Such a bound is not yet proved; general
all-hole matching words already have large pointwise marker costs, so
the chosen smooth or Gray word geometry remains essential.

## Independent actual checks and continuing phase problem

single-cut-shadow.py constructs the frontier DAG, its topological integer
shadow, and then independently executes literal finite insertion versus
complete affine chain sorting. On33124 genuine ordinary marked histories
through N7 it checks165620 complete passes of arbitrary words including
repeats and gap1. Named-key sites and every actual successful count agree
exactly. Nonmatching passes are deliberately included. These tests check
the implementation; SCY1--3 are analytic all-size statements.

The pure-phase dissociation theorem now applies directly inside this ONE
actual periodic completion. Dynamic background events correspond to real
fold changes on q runners, while pure zero-flow phase can cost only2log2q
over an entire quiet trajectory. The unresolved positive task is to pay
phase regeneration on the selected smooth/Gray word, retaining its true
rank-phase and parent lattice. This completion reduces the source class
without supplying that missing wholeword fee bound.
