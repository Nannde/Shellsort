# The exact universal band-closure basis is a moving Apéry-window hole set

2026-10-14. Root alone. All-size specialization of Report03's exact
additive image theorem to arbitrary retained supports, refining419.
Not a new numerical-semigroup principle, not Lean-verified. This is
an exact semantic/support obligation with paid scan bounds, not the
matching complexity of arbitrary Shellsort.

## Fixed retained constraints, without adding divisor obligations separately

Let N>=2H and let S be the positive additive closure of the actually
retained gap orders, truncated below N. Suppose its smallest positive
element is q<=H. Consider input-independent words using ONLY gaps
in the full band[H,2H). Their ordering, repetitions and length are
arbitrary. Entry states range over ALL ordinary permutations holding S;
one may additionally require all gaps>=2H held.

Define the moving window hole set

    B_S(H)={d:H<=d<H+q, d notin S}.

Then a macro-only word guarantees ALL band orders at its output for
EVERY such entry IFF its support contains B_S(H).

This statement uses the SAME retained constraint class throughout.
The retained set is not a source cost certificate, and the theorem
does not count its acquisition as free in the final algorithm.

## Sufficiency, necessity and simultaneous retained-order interaction

For every target d in[H,2H), subtract q repeatedly until its first
representative e lies in[H,H+q). If e is held by S, so is d. Otherwise
e is in B_S(H) and completing e plus the held q-order makes d ordered.
Report01 preservation retains all these orders through subsequent
complete passes. Thus executing each basis hole once in ANY order
is sufficient, even for long insertion chains; fees are separate below.

For necessity fix b in B_S(H) which the chosen word omits. Because
b<H+q<=2H, it cannot be a sum of two selected band gaps. A sum of
retained increments alone would place it in S, contrary to the choice.
A representation using one selected gap e>=H and retained positive
increments needs b−e in S, but0<b−e<q, impossible by q's minimality.
The only remaining case is e=b itself, which was omitted. Held older
gaps>=2H cannot generate this smaller gap either.

Report03's position-order linear-extension argument therefore supplies
an ordinary input holding ALL retained orders, ALL other selected band
orders and ALL older orders but with x_0>x_b. All selected passes
are true no-ops on this same fixed input. Their repetitions and order
do not repair the omitted basis constraint. The lower is a universal
closure obligation, not an assertion that every input needs every pass.

This also explains why separately summing419's q−1 counts over many
retained divisors is invalid. Their joint additive closure S may hold
some or every first-window representative already. Its SMALLEST
positive retained order gives the window width; the other retained
orders determine precisely which positions in that window are holes.

## Apéry thresholds and a sharp consecutive-retained example

For each residue r modulo q, let w_r be the smallest nonnegative
element of S union{0} with that residue; put w_r=infinity if the
residue is unreachable (nontrivial gcd is allowed). Let e_r be the
unique representative of that residue in[H,H+q). Then

    b_S(H)=|B_S(H)|=#{r:e_r<w_r}.

Membership in S along a reachable residue is exactly e>=w_r by adding
q. This moving Apéry threshold formula is equivalent to the exact
basis, and holds for noncofinite semigroups using the infinite values.
There is no assumption that gcd1 implies an early small conductor.

For retained generators q,q+1, w_r=r(q+1),0<=r<q. At H=tq,
the first-window representatives are H+r. They are held iff r<=t,
so the exact compulsory basis is

    B_S(tq)={tq+r:t+1<=r<=q−1},
    b_S(tq)=max(q−1−t,0).

For t>=q−1 the entire band is already held, despite q>1 and the
absence of gap1. Smaller inversions may remain; this does not mean
the complete input is sorted. The conductor q(q−1) is a familiar
semigroup fact recovered here only to quantify actual band obligations.

## Actual mandatory scan budget and a deterministic closure upper

Every standard insertion pass of gap d<N makes at least N−d key
comparisons on EVERY input: each outer insertion compares at least
once. Hence every universal band-closure word in this model pays

    C>=sum_(b in B_S(H))(N−b),

regardless of input, ordering or repetitions. This is the EXACT
minimum mandatory-scan component of the cost: execute each required
basis once and no other band gaps to attain that scan count. Actual
successful exchanges or extra failed comparisons may add cost; the
scan lower is not claimed to be the exact worst total comparisons.

When N=2H all band chains have length at most2. Every selected basis
pass makes EXACTLY N−b comparisons, including successful ones. Thus
the same basis word has exact total C=sum_b(2H−b), independent of
the q-sorted/retained entry input, while moves are at most C. Under
these assumptions this is also the comparison-optimal universal
band-closure word, with arbitrary order of the compulsory basis.

For N>2H with all oldg>=2H held,387's span barrier makes every basis
pass successful edges a matching. Therefore

    W<=floor(N/2)b_S(H),
    C<=floor(N/2)b_S(H)+sum_(b in B_S(H))(N−b)=O(N b_S(H)).

This is a PAID deterministic generic closure upper, refining419's
O(Nq) to the actual hole count b_S(H). It does not bound the real
prefix obtaining S, and it is not a lower on arbitrary schedules
which do not impose complete order at every band boundary.

An atom with additional rank/profile information may close the band
more cheaply than this universal image-class obligation, as418 did.
Conversely a generic retained support cannot replace omitted primitive
constraints by that source-specific behavior. Those are different
quantifiers and must not be mixed when stitching scales.

## Independent verification and remaining research

The verifier computes additive membership independently from position
reachability and constructs a literal no-op permutation for each
omitted window hole. Complete small retained-input enumeration checks
both sufficiency and exact two-element comparison counts; rectangular
long-chain examples test the paid upper. An independent residue
shortest-path Apéry calculation checks the moving-window formula,
including unreachable residues, and the consecutive-generator count.
All-size claims follow from the one-selected-gap argument and the
already proved image/preservation theorems, not finite extrapolation.

The basis is an explicit way to share generic divisor obligations
through one retained semigroup. The unresolved final research still
needs actual prefix acquisition prices, rank×residue traffic and
cross-scale compatibility, plus deterministic worst-case selection
and comparison transfer. Main matching and secondary uniform-INPUT
expected TOTAL NlogN remain OPEN/ACTIVE.

Completed independent audit:960 retained-support/band cases,6400
independent Apéry-window residue checks,4584 ordinary omitted-hole
witnesses and115849 actual zero-move held-pass checks. Complete
small enumeration covers2541 retained entry inputs and4576 minimal-
basis word histories with exact comparisons. Another3397 consecutive-
generator parameter identities check the explicit shared-obligation
count. All final checks passed; the all-size proof is the semantic
closure argument, not finite extrapolation.
