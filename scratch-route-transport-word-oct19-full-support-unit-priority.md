# Full-support word priority and exact global-unit feasibility

2026-10-19. This is a positive design interface for a different complete
word architecture: all integer gaps occur once, with arbitrary fixed
priority. It is not a new whole-input asymptotic bound, and it does not
delete nonunit events from a mixed history. The ongoing aim is a dense,
many-scan word with low ordinary moves. No frozen verifier or result
registration is used.

## UP1. Fixed physical comparison indicators

Fix N distinct ranks and a permutation p of the gaps 1,...,N-1. Execute
the complete standard insertion passes in this fixed order. Write p(g)
for the execution priority of gap g. A swap is global-unit if its two
numeric values are consecutive global ranks.

For a unit exchange at fixed sites u<v, the comparison indicator at
EVERY other pair of physical sites is unchanged. In particular a pair
sharing one endpoint keeps its indicator, because every third numeric
value is either below both exchanged values or above both. This is a
statement about FIXED PHYSICAL SITES, not about three original keys.
Original keys may leave those sites; their comparison indicators still
have the asserted invariance.

Consequently, in an entirely global-unit history every initially
inverted physical pair flips once, at its own gap's pass, and no other
indicator flips. A unit swap reduces the ordinary inversion count by
exactly one. Since the word contains gap 1, its final array is sorted,
and its complete move count is exactly Inv(initial).

## UP2. Three patterns and priority inequalities

For fixed sites i<j<k put a=j-i, b=k-j, c=a+b. Rank-standardize the
three INITIAL site values to a permutation of 123. The necessary
conditions for an all-unit history are:

    pattern 231:   p(c)<p(b),
    pattern 312:   p(c)<p(a),
    pattern 321:   min(p(a),p(b))<p(c)<max(p(a),p(b)).   (UP2)

Patterns 123,132,213 impose no extra condition. Equal a=b makes the
321 condition impossible. These are strict execution priorities;
distinct physical pairs with the same gap are not assigned artificial
separate priorities.

For 231 the only initially inverted physical pairs are (i,k),(j,k).
Only removing the long pair first keeps the three remaining comparison
indicators transitive. Removing the right-short pair first creates a
directed triangle. Pattern 312 is its reflection. In pattern 321 all
three are inverted; the two transitive ways to remove them are
left-short,long,right-short and right-short,long,left-short. This gives
the middle-priority rule. The one-inversion patterns need only remove
their unique inversion. This proof never assumes the three values
are consecutive global numeric ranks.

## UP3. The criterion is also sufficient

An initial permutation has an all-global-unit history for this full-
support gap word IF AND ONLY IF UP2 holds at EVERY triple of physical
sites. Its exact fee is then Inv(initial).

For sufficiency, consider each execution cut and form the tournament
whose inversion indicators are the initial indicators with all pairs
at earlier gaps erased. UP2 says that its restriction to every triple
is transitive at every cut. A tournament with no directed triangle is
transitive, so the entire comparison matrix is the order matrix of a
unique permutation of the global ranks.

It remains to check that a complete gap insertion pass realizes the
transition, including multiple pairs of that gap. The initially
inverted pairs at one fixed gap are disjoint physical pairs. Otherwise
two share a middle site, forming i,i+g,i+2g with both short indicators
inverted; transitivity of the initial array forces pattern321, which
UP2 forbids when a=b. Thus the pass's proposed flips form a matching.

The before and after cut matrices differ only by reversing those
disjoint inverted pairs and are both transitive. Each such pair must
have consecutive global numeric ranks in the before state. If a third
rank lay strictly between them, its site would make the after triple
cyclic unless another indicator involving one of these endpoints also
changed; the matching has no such indicator. Every proposed flip is
therefore an actual global-unit swap. Their disjoint swaps commute and
are exactly the inversions of each gap runner. Literal insertion sorts
the runners by precisely those swaps, with no additional exchanges.
Induction over the fixed gap word proves sufficiency.

The result holds even if the arbitrary priority is not parent-ready.
In a parent-ready word the matching premise is already known, but the
argument above derives the matching property directly from UP2 for
the all-unit subclass.

## UP4. Two design calibrations

Numeric DESC priority puts p(a+b) before both p(a),p(b), so it forbids
initial321 at every triple, while allowing 231 and312. This does not
bound inversions linearly: ascending HIGH and ascending LOW halves
give the known quadratic all-unit full-word source.

Numeric ASC priority puts p(a+b) after both shorter priorities, so all
231,312,321 are forbidden. Here gap1 occurs first and sorts the array;
the all-unit inputs have only disjoint adjacent descents and Inv<=N/2.
This is only a feasibility calibration: the same word has large moves
on other ordinary inputs, so minimizing the all-unit class alone is
insufficient.

A genuinely different candidate is descending dyadic full bands, with
anchor q first and then q+1,...,2q-1 in ASC order. Every gap executes
once, every pass is parent-ready, and before each band all gaps>=2q
are held. The UP2 inequalities give its exact global-unit class, and
allow extremal inversion analysis without treating different bands as
independent inputs. The root is pursuing that extremal problem. A
mixed extension must retain every nonunit change to the physical
comparison indicators; UP2 is not asserted after deleting nonunits.

A fresh literal check enumerated every gap priority and input for
N=2,...,5, then added 12,000 arbitrary input/priority samples at
N=6,...,17. All 15,038 histories matched UP2 exactly; the 634 all-unit
histories also had fee equal to initial inversion count. The proof is
the fixed-site tournament argument above, not a finite extrapolation.
