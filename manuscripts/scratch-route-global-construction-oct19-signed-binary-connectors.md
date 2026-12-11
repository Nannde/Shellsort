# A fully acquired positive/central/negative binary connector word

2026-10-19 constructive continuation. This is a new explicit legal
ordinary word and its exact shared acquisition proof, not a new worst
complexity estimate. No frozen registration or old verifier is involved.

For j descending from ceil(log_2 N) to1, put q=2^j and request

    q+q/2, q+q/4, ..., q+1;
    q/2;
    3q/4, 7q/8, ..., q-1.                       (SB1)

Requests >=N are vacuous. Repeated requests are not necessary. The
central q/2 is the first negative connector; it is not repeated in
the third row. The finishing j=1 central request is gap1, so the word
sorts every ordinary array. All previous held gap orders persist.

Every real complete insertion pass is matching, on its actual input.
For a positive connector g=q+2^a, its doubling is the corresponding
positive connector of the preceding 2q stage, and

    3g=(2q+2^a)+(q+2^(a+1)).                    (SB2)

The second term was acquired earlier in the present positive row;
when a=j-1 it is2q, held from the preceding stage's central gap or
vacuous above N. For the central q/2, twice it is q, held from the
preceding central request, and three times it is the first positive
connector3q/2. For a remaining negative connector g=q-2^a,

    2g=2q-2^(a+1),
    3g=(2q-2^a)+(q-2^(a+1)).                    (SB3)

Both terms of SB3 are genuinely held: the first belongs to the
preceding negative row, while the second appeared earlier in this
stage's central/negative row. At the top stage all terms beyond N
are vacuous as usual. Thus the actual old semigroup contains2g,3g
before each pass, excluding every inversion runner lag >=2. There is
no invented mask, free array permutation, or unperformed new order.

The negative family alone has gaps

    g_(a,b)=2^a(2^b-1),
    3g_(a,b)=g_(a,b+1)+g_(a+1,b-1),              (SB4)

where b=1 gives the zero second term. Ordering by a+b descending and
then a descending proves the negative part's own additive acquisition.
Its dependency differs from a pure2,3 parent lattice. Ordering entire
rows a descending instead completes a binary hierarchy; these are
different actual words.

The number of SB1 requests is O(log^2 N); its already paid ordinary
baseline is therefore O(Nlog^2 N). Its plus row precedes the current
central merger and changes the actual entry for that merger. Its
negative row changes the next stage entry too. None of these helper
moves may be discarded when studying cross-stage savings.

Exploratory direct insertion runs on power-of-two sizes show that
bit reversal remains expensive for this particular priority. For the
negative-only two priorities, the measured value through m=12 is
N m(m-1)/8, and the combined word also has growing W/(Nm). These are
diagnostics, not a proved all-size lower or upper. Consequently the
constructive next step is to change the shared scale geometry or its
interleaving, rather than treat SB1's legality or a local cheap merger
as the final objective.
