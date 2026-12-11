# Minimum-first Gray banks and actual narrow-tube trajectories

2026-10-19. Continuing the growing-parameter ordinary MOVE construction.
These are proved priority tools for the raised RB word, not a final
whole-word fee. All previous semigroup acquisition and actual passes
remain in the execution.

## MP1. A common small-period prelude before Gray

Use RB seed-first four-class raised banks. Their support is fixed at
bank entry, all its pair/triple sums genuinely held there. Pick the
smallest numerical gap first, then execute the other gaps in restricted
reflected Gray order. Omit duplicates and semigroup-inert requests.
This is a fixed word chosen independently of the input.

More generally choose an analysis-independent integer p>=1 beforehand.
For every support residue modulo p, first execute its smallest numerical
gap, in numerical order. Then execute restricted Gray on all remaining
requests. There are at most p prelude passes; they are genuine matching
passes, so their total fee is <=Np/2. Every request's RB parent
certificates are retained. This is not an uncharged extra acquisition.

Suppose BOTH adjacent actual binary threshold arrays of a key hold p
at the BANK ENTRY. After the prelude, for every support residue a they
hold the smallest requested gap g_a in that residue. Every later h in
the same residue equals g_a+kp for k>=0, hence is held in both actual
binary arrays. Threshold commutation says this key's final physical
position is unchanged by the complete h-pass. Matching means it could
move at most once, so it has ZERO successful endpoint participations
in that later pass. The same conclusion holds if its common certified
period r divides p: all gaps congruent modulo p are also congruent
modulo r, and g_a<=h makes the positive addition legitimate.

Thus the post-prelude Gray part serves only keys whose two adjacent
actual cuts lack the specified small-period certificate at bank entry.
There is no requirement that the whole ordinary array hold p. This is
the local-rank-period theorem LP-R applied to a finite common prelude,
and not a claim that one threshold's periodicity suffices.

For the ordinary whole2-held fine-wall family, p2 is already enough.
All odd members of one raised class share their parity, so its single
minimum gap establishes every larger odd requested gap as held. There
is at most one effective matching pass per class. Seed plus four banks
therefore has W<=5N/2 on EVERY such phase input. This is an exact bound,
not a continuum approximation in b or an assertion about just one cut.

## MP2. An actual label in an ascending fixed-role bank

For comparison, take a complete RB bank ordered in increasing numerical
gap, supported on [G,G+Delta]. Its true ordinary inverse graph only
loses edges, so every physical site has one original source or sink
role. Follow one real key, or one original symbolic ancestor along
ONE causal path through successful gates. A path that crosses gates
must alternate source and sink: every crossing changes its physical
role and every success joins the two opposite fixed roles.

Let its crossed gaps be a_1<a_2<...<a_k. If it starts at a source,
its displacement after an even number 2s of crossings is

    a_1-a_2+a_3-a_4+...+a_(2s-1)-a_(2s).

Each new pair decreases its position. Since the disjoint differences
sum to at most a_(2s)-a_1<=Delta, all SOURCE returns lie in the ONE
interval [i-Delta,i]. Its SINK visits have positions

    i+a_1+sum_(h<s)(a_(2h+1)-a_(2h)),

which increase and lie in [i+G,i+G+Delta]. These are TWO tubes for the
ENTIRE actual path, rather than a fresh Delta allowance per return.
Starting from a sink reverses the two signs: sink returns increase by
at most Delta, source visits decrease in the opposite tube.

The algebra uses the actual chronological gaps, fixed roles, and the
actual selected original label. It remains valid if a symbolic origin
branches: each individual causal path has these two tubes. It does
not assert disjoint branches, independently distributed supports, or
that near-identical supports carry no cost. It also does not apply to
an entire Gray suffix, whose numerical gaps are not increasing.

The total physical dependency radius of arbitrary matching words only
gives the much wider O(sum gaps) bound. MP2 is stronger within an
ascending fixed-role bank, but its tubes can still hold many active
keys. Dense-wall examples warn against converting this confinement
alone to O(N) service. A true common packing or rank-path stock remains
needed for whole-word admission.

## MP3. The actual constructed variants and present scope

`scratch_joint_history_oct19b_raised_cluster_priority.py` implements
RB's genuine raised representative word with gray, ascending,
minimum-first-Gray, and period-first-Gray priorities. It does not
modify the old least-representative NC constructor. The latter two
priorities implement the paid common prelude of MP1. Every call can
independently recompute the exact semigroup after every acquisition;
fresh runs covered112 parameter/priority choices with d2..128 and
b1/3/16/257. All literal parent and cluster checks passed.

A bounded actual-input calibration used the parent's dense-wall source
x_(kd+r)=2t(d-1-r)+k at t256. It genuinely holds d and R=3td+1; all
even child passes are vacuous. For d32/128/512 the new raised word's
minimum-first-Gray root fees per N were .5278/.4435/.5166, whereas
ascending gave .5586/.8357/2.1354. These are three SAME-input diagnostics,
not a lower bound on ASC or an ALL-input upper on the mixed priority.

MP1 repairs the known whole2-held fine-wall debt without replacing
the entire Gray order by ASC. The remaining concrete constructive
obligation is to pay the truly rough adjacent-cut ranks in these
physical-width6q banks through the SAME full input and all recursion
depths. Neither a per-bank expected fee nor independently chosen worst
states would establish the required deterministic whole-word result.

## MP4. Ordinary numerical bit reversal gives all dyadic first minima

There is a third priority worth keeping distinct from ASC and reflected
Gray. For the COMPLETE raised class support, sort its gaps numerically
and write g_n=g_0+8*scale*n, 0<=n<m=d/8. Process these indices in
ordinary bit-reversal order on log2(m) bits. If the seed was already
performed at one such point, omit that point; if a requested order is
already held, omit that pass too. Both omissions remove genuinely
already-held orders rather than allowing an unbought first minimum.

For every a, the FIRST point of each residue class n modulo2^a is its
smallest numerical index in the complete support. Indeed bit reversal
puts every fixed low-a-bit class in one consecutive block, and inside
that block all the remaining bits are initially zero. All gaps in the
same physical residue modulo a dyadic period p therefore have their
numerical minimum first. This holds SIMULTANEOUSLY for all powers p,
with no extra passes and no need to choose p from the input.

Consequently the LP-R per-rank endpoint bound applies for every actual
adjacent-cut dyadic period at once. This assertion concerns first
minima only; it does not bound the distribution of those certified
periods or pay rough ranks. The bit-reversal network's existing
three-copy upper and closed HlogH lower remain relevant cautions;
this note does not claim a new linear bound for a generic macroband.

The raised compiler supports priority='bitreverse'. One bounded
SAME-input dense-wall calibration at t128 gave W/N=.5547/.4492/.5307/
.5610 for d32/128/512/2048; reflected Gray gave .5244/.4417/.5137/
.5530 and ASC .5547/.8276/2.1068/7.2704. These numbers merely preserve
a promising priority that avoids both previously identified extreme
behaviors on these sources. The all-input service obligation is still
the rough-rank/common-origin admission, not the choice of a favorable
sampled schedule.
