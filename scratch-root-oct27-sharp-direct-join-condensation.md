# Sharp all-input condensation of a matching (2d,d) module

2026-10-27 solo continuation of CD/RD/SR. Unregistered, not Lean verified.
This is a pointwise positive compiler rule with exact finite worst fee
differences. It does not claim an improved optimal asymptotic order.

## DJ1. Reduce to one actual parent chain

At an actual ordinary entry holding4d and6d, compare the consecutive
module (2d,d) with the single d-pass. Both end at exactly the d-sort of
that SAME entry. Therefore any common prefix and arbitrary common suffix
can be retained with identical endpoint arrays. Within a physical d-chain
of length m the comparison is (2,1) versus1, with true4/6-order.

Let w be the complete2-pass move count, and let T count its successful
exchanges whose single intervening physical key lies strictly between
the swapped numeric endpoints AT THAT MICROEVENT. Ordinary inversion
deletion gives Inv(x)-Inv(F_2x)=w+2T, hence

    Delta W=2T.

The2-pass is matching. In the increasing-source order of its swaps,
two bonus events cannot start at consecutive sites: after a bonus
swap A>c>B at sites i,i+1,i+2, the key at i+2 is A>c, so a swap
starting at i+1 cannot have its middle key between its endpoints.
Bonus starts differing by2 would share an endpoint, forbidden by
matching. Thus bonus triples have disjoint physical supports, giving

    T<=floor(m/3).                                 DJ1

This argument uses actual microevent values, not the original middle
keys after another swap has changed them.

## DJ2. Actual record correction is at most one

Write R_2(x) for nonroot prefix-minimum records along the2-chains, and
R_1(x),R_1(y) for ordinary insertion records, y=F_2x. The entry's true
4/6-order makes all2-chain inversions disjoint adjacent pairs. Therefore
only the first nonroot position in each2-chain can be a record:
R_2<=2. The output y is2-sorted, so only physical position1 can be a
new global prefix minimum: R_1(y)<=1. In fact

    S:=R_2(x)+R_1(y)-R_1(x)<=1.                    DJ2

For R_2=0 this is immediate. For R_2=1 and R_1(y)=1, the smaller odd
chain minimum must already give at least one global record in x: if
the even root pair swaps, the old odd root is below both even root
values; if the odd root pair swaps, its new minimum is below the even
root and all preceding keys. For R_2=2, let the first even pair have
values A>B and the first odd pair C>D. If D<B, the original first four
sites A,C,B,D have at least two global records; if B<D, they have at
least one. These give DJ2 in both cases.

If m=3r and T=r, the packing DJ1 forces bonus starts0,3,...,m-3.
The first three original keys are strictly descending. The odd root
pair cannot swap (for r>=2 its endpoint3 belongs to the next bonus;
for r1 it does not exist). Thus R_2=1,R_1(y)=0,R_1(x)>=2, and

    S<=-1 when m=0 mod3 and T=m/3.                 DJ2b

## DJ3. Exact simultaneous worst differences, including scans

For m>=2 the removed2-pass has s=m-2 scans. The exact comparison
formula C=W+scans-records gives

    Delta W=2T,
    Delta C=2T-(m-2)+S,
    Delta scans=-(m-2),
    Delta TOTAL=4T-2(m-2)+S.                       DJ3a

Combine DJ1,DJ2,DJ2b. For m>=3 the maxima over the genuine4/6-sorted
entry class are

    max Delta W =2floor(m/3),
    max Delta C =2floor(m/3)-m+3-2*1_(3 divides m),
    max Delta TOTAL =1-2floor((m-2)/3).             DJ3b

For m<=2 all differences are0. These maxima are SIMULTANEOUSLY attained:
if m=0 mod3, use successive disjoint reversed triples, with their numeric
blocks increasing. Otherwise prepend one smallest key0, follow by as
many reversed triples as fit, and append a largest singleton if needed.
Every inversion in these arrays has physical span at most2, so all gaps
at least3 are truly held, including4and6. The stated T and record counts
attain every formula. No incompatible maxima have been added.

Consequently for m>=5 condensation strictly decreases TOTAL and never
increases actual comparisons, uniformly over every allowed input. For
m>=8 it strictly decreases comparisons as well. Moves can increase and
their exact worst increase is separately retained. For m3and4 the worst
TOTAL increase is1, so these short boundaries cannot be silently ignored.

## DJ4. Arbitrary N, unequal parents, fixed-word compilation

Let m_r be the actual lengths of the d-chains. Sum DJ3b over these real
chains. The resulting maximum differences are again jointly attainable
by assigning disjoint ordered numeric rank sets to the parents and
using the above attainer inside each. Thus the formulas give the EXACT
conditional all-N maximum, not only an upper or a divisible-N limit.

If N>=5d, every parent length is at least5: removing2d from (2d,d)
saves at least d in TOTAL on EVERY input, and does not increase C.
One can use the exact sums to accept other N,d combinations as well.

The pure compiler scratch_root_oct27_total_safe_condense.py first proves
each candidate's original4d/6d entry via positive additive closure of
the already executed gaps (out-of-range gaps are vacuously held). It
then uses RD's reverse-time rule, accepting only consecutive retained
(2d,d) pairs whose exact comparison bound is<=0 and TOTAL bound<0.
All choices depend on N and the fixed word, not input keys. Every
accepted rewrite preserves its parent endpoint, so any remaining suffix
is legitimate; actual longer insertion after deletion is fully paid.

For example the final(2,1) in descending Pratt can be condensed for
every N>=5. At N256 the certified saving is at least167TOTAL and83
comparisons for EVERY original input, with at most170additional moves.
The actual output is unchanged. This is a linear saving, not removal
of the quadratic logarithm or an escape from the smooth-support lower.

## Fresh independent finite checks

scratch_root_oct27_direct_join_condensation.py enumerates the COMPLETE
4/6-sorted class for m2..11: choose the two chain rank sets, then each
chain's disjoint adjacent transpositions. It checks71763ordinary states,
actual microevent bonus packing, records, exact W/C/scans differences,
and sharp bounds. Explicit common attainers were checked through m1000,
plus100larger genuine entries through m256.

The fixed-word compiler was additionally replayed on120original inputs
through N256 against complete baseline words. All saved audits use new
oct27 filenames. No registered sources or validators were changed.
The infinite statement is DJ1--4's argument. Final goal remains active.
