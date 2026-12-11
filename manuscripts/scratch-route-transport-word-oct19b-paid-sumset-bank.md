# A paid two-/three-sum stencil gives a genuine fixed-role whole bank

2026-10-19. Generalizes the cofinite387 sufficient entry package to an
explicit finite support stencil. This is not free acquisition and not
an asymptotic whole-word improvement. The theorem does give a literal
legal complete-gap bank to which CF/ES may be applied without assuming
that all longer distances have been acquired.

## SB1. Exact statement

Let G be any finite set of positive integer target gaps. At ONE actual
array checkpoint suppose EVERY distance in

    2G={a+b:a,b inG},  3G={a+b+c:a,b,c inG}

is held; distances>=N are vacuous. Target gaps may then be executed in
ANY order, with repeats, as COMPLETE standard insertion gap sorts.
Through the ENTIRE bank there is one fixed bipartition of original
physical sites S,T, such that every actual success exchanges a key at
S with a larger-position key at T, decreasing its S key and increasing
its T key. Every inverse target edge belongs to the ENTRY inverse graph,
and no new inverse target edge is created. Every target pass's actual
successes form a matching, so it is exactly its matching compare phase.

The required orders must be genuinely retained at entry, or proved in
the true positive closure of already completed gaps. SB1 does NOT
execute a helper for free and does not identify G with an independently
sampled graph after its entry changes.

## SB2. Define the real physical roles and their numeric envelopes

Use ONLY the actual entry array x. Let S contain each left endpoint u
of an entry inverse pair(u,u+g),g inG; let T contain each right endpoint.
They are disjoint: if v had an entry incoming inverse at gap a and an
outgoing inverse at gap b, x_(v-a)>x_v>x_(v+b) would violate held a+b.
All remaining physical sites are isolated role I.

For s inS let

    ell_s=min{x_t: t=s+g, g inG, x_s>x_t}.

For t inT let

    U_t=max{x_s: s=t-g, g inG, x_s>x_t}.

All these minima/maxima are over nonempty ENTRY partner sets. Any
history that swaps only original S-to-T inverse edges obeys

    ell_s <= current x_s <= entry x_s,
    entry x_t <= current x_t <= U_t.

Indeed source values decrease and receive current sink values, bounded
below by the entry value at the selected sink>=ell_s. Sink values rise
and receive current source values<=its entry value<=U_t. Isolated sites
retain their entry key. This is an actual numeric envelope, not a frozen
partner or an independent threshold model.

## SB3. Every non-S-to-T target edge stays numerically ordered

Consider any physical target edge u<v=u+g. If u is notT and v is notS,
then either its source key only decreases, its sink key only increases,
or both endpoints are unchanged. If such an entry edge were inverted,
its definitions would put u inS and v inT. Thus any non-S-to-T edge
of this type stays ordered.

The remaining cases are controlled by the paid sum stencil:

* If u inT but v notS, each entry source s=u-a feeding u has
  v-s=a+g in2G. Hence x_s<x_v and U_u<x_v. If v inT it can only
  rise; if v is isolated it is unchanged. So current x_u<x_v.
* If v inS but u notT, each entry sink t=v+b fed by v has
  t-u=g+b in2G. Hence x_u<x_t and x_u<ell_v. If u inS it can only
  fall; if isolated it is unchanged. So current x_u<x_v.
* If u inT and v inS, EVERY original source s=u-a feeding u and
  original sink t=v+b fed by v satisfy t-s=a+g+b in3G. Thus
  x_s<x_t for every such pair, giving U_u<ell_v. Consequently
  current x_u<current x_v.

The finite endpoints are all distinct and ordinary ranks are distinct,
so held inequalities at these positive distances are strict. The
argument retains the exact original source/sink endpoint populations.

## SB4. Induction proves the legal full-pass claim

Starting from entry, suppose all earlier successes used original
S-to-T inverse edges. SB2's envelopes hold; SB3 rules out a success
on any other oriented target edge. On S-to-T edges the source can only
decrease and sink only increase, so a pair ordered at ENTRY cannot
become inverted. The next success therefore is another original
S-to-T inverse edge, extending the induction.

Within a single gap g, two distinct edges of the same orientation
cannot share a source or share a sink. Consecutive runner edges would
share a site in both S andT, which is impossible. Thus all success
edges of a complete g insertion are pairwise disjoint. After its one
matching phase all runner neighbors are ordered; no extra insertion
exchange is hidden. This proves SB1 for any target order or repeats.

## SB5. Why three sums cannot be silently omitted

Holding only2g does not suffice. On the g-runner entry(3,1,4,2), both
distance2g pairs are ordered and the original inverse adjacent pairs
are disjoint. Swapping those two pairs produces(1,3,2,4), with a NEW
middle inverse. A complete insertion pass consequently uses more than
the original matching and violates the proposed fixed-role history.
Held3g forbids this exact mechanism; SB3 is its mixed-gap version.

## SB6. Acquisition scope for a constructive word

For one actual arithmetic progression

    G={A+jh:0<=j<d},

the paid two-/three-sum helpers are respectively

    {2A+jh:0<=j<=2d-2},
    {3A+jh:0<=j<=3d-3},

so their distinct counts are O(d), even if A is a new rough gap and
h need not divide A. These actual larger helpers can be scheduled
before the target bank. Their own full insertion cost and any recursive
helpers remain part of the SAME whole-word construction.

For an arbitrary d-point rough support, |2G| and|3G| may instead be
Theta(d^2),Theta(d^3). Neither spectral quality nor low pair codegree
makes this acquisition cheap. Conversely an arithmetic progression
can have congruence obstructions and poor physical mixing. SB1 only
exposes the genuine tradeoff between paid small-doubling acquisition
and the regular selection host needed by ES; it does not resolve it.

Fresh actual-insertion check in
scratch_route_transport_oct19b_sumset_bank_check.py genuinely executes
all2G/3G helpers before each randomized target bank, including repeated
target gaps, for1,320 banks and11,558 real successes; terminal0. It
checks disjoint original roles, membership of every actual success in
the ENTRY target inverse graph, and matching support of every complete
target pass. No frozen verifier or registration is imported or run.
