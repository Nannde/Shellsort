# Every legal word has a pointwise cheaper parent-ready matching representative

2026-10-19 root positive whole-word reduction for the ORIGINAL unrestricted
MOVE objective. This is an exact optimization-domain theorem, not a new
asymptotic move upper, and it does not preserve comparisons or scan cost.
No Lean verification, external priority, or completion claim is made.

All passes are ordinary complete insertion Shellsort on the original N
physical positions and distinct original numeric keys. Gap words may be
nonmonotone, repeated, and arbitrarily long. No input-dependent choice,
array padding, free prefix, or imaginary matching is used.

## 1. A complete g-pass may be refined without changing its output

Fix its actual entry x and gap g<N. On each g-runner, count the ordinary
inversions of its entry list; sum these counts to I_g(x). The direct
complete insertion g-pass has EXACT successful shift count I_g(x).

Instead execute any finite sequence of complete passes whose gaps are
positive multiples of g, ending with a complete g-pass. Every individual
successful exchange is then an inverted transposition WITHIN one fixed
g-runner. Its ordinary runner inversion count drops by1+2k>=1, where k
counts the intervening runner keys numerically between its two keys.
The final g-pass leaves those same runner key sets completely sorted.
Thus the refined block satisfies simultaneously

    F_refined(x)=F_g(x),
    W_refined(x)<=I_g(x)=W_g(x).                         (MR1)

This argument includes every actual parent exchange; none is frozen or
charged on a separate input. It is stronger than buying a separate O(N)
bound for each added pass. Intermediate parent checkpoints differ, but
the endpoint at the ORIGINAL pass boundary is EXACTLY the same.

## 2. An input-independent recursive compiler

Maintain the set of gaps EXPLICITLY EXECUTED before the current call.
For g>=N return immediately. Otherwise use

    acquire(g):
        if g>=N or g was explicitly executed: return
        acquire(2g)
        acquire(3g)
        execute the complete g-pass
        mark g explicitly executed

Replace each original gap request by acquire(g), preserving the order
of the original requests. Recursion strictly increases g until it is
vacuous, so the construction is finite. The compiler depends ONLY on N
and the original word. A seen gap is already held on every current
input, since complete passes preserve every previously held gap-order;
skipping that original request is therefore exactly correct.

Every actually executed pass has its true2g and3g orders held. On each
g-runner, these imply that all positions separated by at least two runner
steps are ordered: every integer>=2 is a positive sum of2 and3. The only
possible adjacent inversions are disjoint. Sorting the runner exchanges
precisely these disjoint pairs. Hence every compiled pass's ACTUAL
successful exchanges are a matching.

During acquire(g), all recursively executed gaps are multiples of g.
If g was unseen, MR1 applies to the whole call; if seen, both the direct
pass and the call are move-free identities on the current state. Induct
over original requests. At EVERY original pass boundary, the original
and compiled states coincide, and their costs satisfy pointwise

    W_compiled(prefix,x)<=W_original(prefix,x).           (MR2)

The compiler is thus a matching refinement of ANY fixed gap word, not
just of the directed-expander candidate. In particular all rank-threshold
binary orbits coincide at original pass boundaries. One must not infer
equality at new internal parent checkpoints.

## 3. Exact finite family for the unrestricted MOVE optimum

A universally sorting gap word must contain gap1. Otherwise identity
with one adjacent physical/numeric pair reversed is fixed by every gap
at least2 and cannot be sorted. Trim the word after its first gap1;
the removed suffix has zero moves on every input. Repeated gaps have
zero moves after their first complete use, by gap-order preservation.

Immediately before that final1-pass, insert every missing gap in
{2,...,N-1}, in a fixed arbitrary order. The entire inserted sequence
and final1-pass are a refinement of that one1-pass in the sense of MR1,
so this FULL-support modification cannot increase moves on ANY input.
This rederives the move-only saturation in Report13 with its cost paid.

Now apply the explicit compiler above, without silently skipping an
unexecuted gap merely because an additive relation already holds it.
Since the normalized requests include every gap1,...,N-1, the compiled
word executes EACH exactly once, with2g and3g explicitly before g whenever
those parents are below N. The last executed gap is1. Its actual successes
are matching, and its total moves still pointwise dominate the original
in the proved, CHEAPER direction.

Let A_N be the finite set of permutations of{1,...,N-1} ending in1 and
respecting the parent precedence2g,3g before g whenever applicable.
For N=1 take the empty word. The family is nonempty (numeric decreasing
order is one member). The unrestricted minimax MOVE value is EXACTLY

    min_(all legal fixed sorting words w) max_x W(w,x)
       = min_(w in A_N) max_x W(w,x).                   (MR3)

One inequality is containment. For the other, the construction sends
every legal word to a member of A_N with no larger cost at any input.
The same pointwise reduction applies to expected moves under ANY fixed
input distribution, and to any monotone objective of the inputwise move
vector. It does not interchange input and word randomness.

## 4. Scope for the final research

For the MOVE objective, parent-ready matching histories may now be
chosen without loss over ALL legal words. The parent-ready2,3-smooth
Pratt lower orbit does NOT become an all-word lower: A_N contains all
the other integer gaps, and they can change that orbit before its
expensive passes. Long-relation sparse support is likewise not inherited
by this full-support family. These are separate structural obligations.

For comparisons/scans, there is NO such unrestricted optimization
equivalence. A full-support representative has scan count
sum_(g=1)^(N-1)(N-g)=N(N-1)/2 on EVERY input, whereas the original
word may use far fewer passes. No conclusion about optimal comparisons,
average TOTAL, or §519 is obtained from MR3. A sparse compiled word may
be useful with separately proved scan bounds (as in MC), but adding all
missing gaps is solely a move-only reduction.

The next actual problem is to control cyclic moves in such histories,
or construct a sparse parent-ready subfamily with a genuinely improved
ordinary bound. The root coalescing theorem already pays O(NlogN) of
every matching history; it does not pay its internal old-component
moves. This reduction licenses studying that matching model for the
entire move optimum, without falsely asserting that arbitrary original
words were matching at their own intermediate states. The main goal
remains ACTIVE and research continues.

Related older live interface: scratch-route-global-positive-weighted-
expansion.md expands a g-acquisition by its EXACT missing-multiple
genus price, giving an equivalence of minimum numerical-semigroup
certificate prices and numbers of fundamental passes. MR1--3 instead
retain the actual ordinary input, exact original-pass endpoint, and
POINTWISE numeric shift dominance, without replacing real shifts by
a worst genus bound. Report13 already supplies full-support move-only
saturation; it is used, not claimed as new here.

Fresh independent companion completed41,384 ordinary word/input
histories (all permutations through N7, seven arbitrary repeated and
nonmonotone words per N). It checked318,252 exact original-boundary
blocks, true matching of every compiled pass, explicit parent order,
full support, and pointwise cost inequalities. Total costs over those
histories: original300,176, saturated247,952, compiled232,120.
These finite counts calibrate MR1's all-size inversion proof and
are not an asymptotic complexity certificate.

## 5. A boundary for every smooth-only word, not just ready orders

The same reduction works with saturation restricted to a support closed
under multiplication by2 and3. In particular take ALL2,3-smooth gaps
below N. Any universally sorting word supported there contains1. Insert
all missing smooth gaps before its final1 (pointwise no-more moves),
then compile by2g,3g. No nonsmooth gap is introduced. The result is the
FULL smooth word in a parent-respecting order.

The all-order actual Apéry orbit AW7--9 in
scratch-joint-history-oct19-apery-wholeword-obstruction.md supplies ONE
ordinary finite input with Omega(Nlog^2N) moves for EVERY such ready
order. Its higher-degree smooth passes are genuinely held/inert; all
lower-degree ones are the common expensive triangle. Pointwise dominance
therefore transfers its lower to the ORIGINAL arbitrary-order word.
Thus every legal sorting family using only2,3-smooth gaps has worst
MOVE Omega(Nlog^2N), even allowing unsafe early passes and repeats.

This strengthens the architecture boundary; it does not exclude rough
gaps or solve the unrestricted objective. It cannot be used to stop
the research, and no new verification of frozen sources is implied.
The positive consequence for construction is that an improved MOVE
upper must genuinely change the support, as the expander/core routes do.
