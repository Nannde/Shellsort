# Adjacent-rank inversion births in one actual complete history

2026-10-27 solo continuation. Unregistered, not Lean verified.
This is an exact causal accounting and a tested scope boundary, not
a new final Shellsort upper. It keeps fixed numeric key identities,
which are different from MT's fixed-physical-site inversion tokens.

For adjacent ranks k+1,k define an inversion episode as a maximal
time interval with pos(k+1)<pos(k), at actual microexchange boundaries.
An episode either exists at the original input or is born by one
later exchange. It ends once, whether by directly exchanging that
pair or by an exchange with other keys that orders the pair.

Consider a real inverted exchange A>b at physical i<j, g=j-i.
Only adjacent-rank pairs touching A or b can change inversion status.
A previously ORDERED pair can become inverted only in these cases:

* Pair(b,b-1), when the site of rankb-1 is strictly between i andj.
  Rankb moves fromj toi; its new inversion distance is pos(b-1)-i<g.
* Pair(A+1,A), when the site of rankA+1 is strictly between i andj.
  RankA moves fromi toj; its new inversion distance is j-pos(A+1)<g.

No other pair is born. The swapped pair itself becomes ordered;
numeric neighbors inside[b,A] can only lose their inversions under
this exchange. Neighbors outside the physical interval are not crossed.
Thus EVERY microexchange creates at most two adjacent-rank episodes,
and their BIRTH distances are strictly less than its physical gap.

If A=b+1, the exchange consumes its own adjacent-rank episode and
cannot destroy another adjacent-rank inversion; all other changed
pairs are births at the two neighboring numeric indices. For a
nonunit exchange other episodes can die without ever being directly
exchanged. At a fully sorted endpoint all episodes are dead, hence

    initial_adjacent_inversions + total_births = total_deaths.  UG1

Assign each successful unit exchange to its episode's original root
or unique birth event. An event can parent at most two such direct
consumptions, because each born episode is consumed at most once.
For a repeated unit pair, its current episode must have been born
after its preceding direct exchange; its ancestor is therefore a
real event, never the initial root. These are exact injection/load
facts on the one original history, not a replacement input model.

## The tempting stronger charges do not follow

The birth event can itself be a unit exchange. Therefore charging
every repeated unit exchange directly to a NONUNIT event is invalid.
A chain of unit parents can branch at most twice per event, but this
alone gives no useful total count. Bounding its terminal descendants
or cross-scale congestion remains a substantive missing theorem.

The unit pair's physical distance can change while its episode stays
inverted. Later endpoint moves may stretch it. Consequently its gap
when consumed need not be less than the gap of its birth event.
The strict birth-distance inequality cannot be iterated along a
consumption ancestry tree without paying these intervening changes.

For unit events this has an exact inverse-permutation interpretation:
list physical positions in increasing NUMERIC rank order. A unit
exchange sorts one adjacent inverted pair in that list. It may create
new descents at its two neighboring indices, or enlarge already
existing descents there. The ordinary fixed gap schedule chooses
which inverted adjacent values to exchange according to their physical
difference, not an arbitrary bubble-sort policy. General nonunit
events change nonadjacent entries of the same inverse permutation.

This interpretation is a possible route to use the actual Gray
difference priority, but does not transfer generic adjacent-sort
complexity as an upper bound: arbitrary adjacent sorting can be
quadratic. Historical bottleneck BRN's remaining unit events are
all direct repeats, but their episode parents can still be unit.

## Reproducible actual-history evidence

scratch_root_oct27_unit_pair_genealogy.py replays the16saved ordinary
inputs through the COMPLETE compiled Gray word. It checks each rank
position, every episode status, both possible birth identities and
the strict birth-distance inequality at each actual microexchange,
UG1, and every repeat's literal earlier birth/consumption. Allpassed.

AtN256,B4 there are462unit exchanges,234of which repeat a pair.
Of those repeats,140were most recently born by a unit exchange and
94by a nonunit one;6are eventually consumed at a physical gap at
least as large as their birth-parent's gap. These counts concern
ALLunit exchanges in the complete word, not just CT1's thin subset.
The maximum birth-to-consumption separation in this history is424
successful exchanges. No maximum over all inputs or asymptotic rate
is inferred. Saved scratch-root-oct27-unit-pair-genealogy-audit.json.

Next work must control the actual unit-parent cascade AND mixed-span
short historical paths, or alter the complete schedule. The data do
not justify adding yet another unproved linear fee for every birth.
