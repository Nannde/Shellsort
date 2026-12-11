# A complete all-N coarse-grid Shellsort word from one certified (5,11) macro

2026-10-16. Independent positive route, unregistered. The earlier lifetime
files are now frozen through542 and are not changed. No registered file,
index, ledger, old verifier or old audit is changed or rerun here.

The theorem below is an unconditional complete fixed-word construction,
with growing N, actual prefix acquisition, successful moves, comparisons
and original scans all paid. It improves a worst-comparison leading upper
constant relative to the registered binary pure-odd-radix family. It does
not improve the O(N log^2 N) order, prove optimality among all words, or
claim a literature record. The fixed macro bound is computer-assisted by
a COMPLETE finite rational dual, not inferred from finite input sampling.

## 1. Explicit complete word and finite costs

For every integer N>=1, list the distinct numbers

    H=5^a 11^b < N,  a,b>=0,

in decreasing numerical order. At each H execute actual gaps4H,H, deleting
4H only when4H>=N. Call this fixed input-independent word W_N. For N1
it is empty. All actual gaps are positive and strictly less than N.
The whole word need not decrease: for example at N64 its word is

    (55,25,44,11,20,5,4,1).

Let K(N) be the number of listed H, and let

    B(N)=sum_(H<N) [(N-H)+max(0,N-4H)].

For EVERY ordinary N-key input, standard insertion Shellsort on this word
finishes sorted, and its costs satisfy

    W <= (31/11) N K(N),
    C <= (31/11) N K(N)+B(N),
    TOTAL=W+C+Bscan <= (62/11) N K(N)+2B(N).             (CT1)

Bscan=B(N) is the actual scan count on the original input, not padded
length. The module returns these exact rational finite bounds and the
entire actual word, or UNKNOWN without a partial word when the explicit
cell budget is exceeded.

Proof of entry and sorting: before cell H, its5H and11H orders are truly
held. If a parent is <N, that larger coarse cell has already executed its
final actual parent gap; otherwise the order is vacuous on the original
finite array. Actual gap-sorts preserve all previous orders. Thus every
physical H-chain is a genuine local Fix(5,11) input, with its real unequal
finite length. The local macro(4,1) sorts it. Summing the all-length macro
bound from sections3–4 over the actual H-chains gives W_cell<=31N/11.
Every gap and scan acquiring these entry orders is already part of an
earlier cell of this SAME word. The final H1 cell sorts the full input.
There is no conditional-entry prefix whose acquisition is left unpaid.

The supports H and4H are disjoint (prime2 exponent is0 versus2), and
5^a11^b has a unique exponent representation. So the stated scan count
contains exactly the actual passes, not a deduplicated optimistic word.

## 2. A genuine global asymptotic consequence

Use natural logarithms. Standard lattice counting, with an elementary
unit-rectangle proof, gives

    K(N)=ln^2 N/(2 ln5 ln11)+O(ln N).

In detail for L=lnN>0, the union of unit squares based at admissible lattice
points contains the open triangle ln5*x+ln11*y<L and is contained in the
triangle with right side L+ln5+ln11. Consequently

    L^2/(2 ln5 ln11) <= K(N)
      <= (L+ln5+ln11)^2/(2 ln5 ln11).

Also sum_(H<N)H=O(N lnN): for each fixed a the geometric sum in11 is
less than11N/10, and there are O(lnN) values of a. The same estimate
controls omitted4H passes in the fixed-width top band. Hence

    B(N)=2N K(N)+O(N lnN).

CT1 therefore proves, uniformly over every original input,

    W <= [31/(22 ln5 ln11)] N ln^2N + O(N lnN),
    C <= [53/(22 ln5 ln11)] N ln^2N + O(N lnN),
    Bscan = [1/(ln5 ln11)] N ln^2N + O(N lnN),
    TOTAL <= [53/(11 ln5 ln11)] N ln^2N + O(N lnN).      (CT2)

The comparison coefficient is approximately0.624235912. The registered
binary pure5 worst-comparison leading coefficient is1/(ln2 ln5),
approximately0.896396829. Thus this is an explicit whole-word upper
coefficient improvement of approximately30.36% relative to THAT family.
It is not a comparison to an established best constant over all known
Shellsort constructions. The moves coefficient is not claimed to improve
the best registered moves-family coefficient. All logs and cost definitions
must remain fixed when comparing constants.

The all-N theorem has no missing growing-parameter or moment premise.
The only computer-assisted object below has fixed1365 states independently
of N, H, word length and the number of coarse cells.

## 3. Complete fixed rank graph for the macro

The entry class is ALL ordinary Fix(5,11) inputs. Reveal keys in increasing
numeric rank. LOW sites on each residue r mod5 are a prefix of length a_r.
Subtract the common minimum to normalize min a=0. Let b_r=r+5a_r, with
indices mod5, and set

    z_0=3+a_4-a_0,
    z_j=2+a_(j-1)-a_j, j1..4.

Held11 order is exactly z_j>=0. Sum_j z_j=11. Conversely EVERY nonnegative
integer composition z_0+...+z_4=11 gives exactly one normalized a by

    a_0=0, a_j=2j-sum_(i=1..j)z_i,

followed by subtracting the common minimum. Thus all states, with no
height truncation or sampled subgraph, are exactly

    binom(15,4)=1365.

The next numeric rank may be placed in physical residue r iff z_r>=1.
This decreases z_r by1 and increases z_(r+1) by1. There are exactly

    5 binom(14,4)=5005

legal edges. This is the complete real normalized rank graph.

For one edge, B={r+5j:0<=j<a_r} is its actual finite set of lower keys,
and the marker is p=r+5a_r. At each of the ACTUAL gaps g=4,1 its exact
smaller-endpoint move fee is

    floor(p/g)-#{u in B:u<p, u=p mod g}.

After that complete pass, B becomes the initial segment of each g-chain
with the same LOW counts; the marker goes to row equal to the number of
LOW keys in its chain. Iterate this SAME B and marker through both gaps.
This gives one whole-macro edge weight w, not separately maximized stage
fees. Adding a common row of5 LOW keys translates the marker and all
remaining positions by5 and preserves these fees, even though4 does not
divide5. Ordered initial LOW sites stay LOW in every complete chain sort.

## 4. Fixed rational certificate and all-length ordinary bound

The new certificate JSON lists all1365 normalized states, all5005 edges,
and one integer potential h in[0,95]. Its COMPLETE all-edge inequality is

    11 w(u,v) <= 31+h(v)-h(u).                         (CT3)

It also lists a55-edge real tight cycle of total fee155. The certificate
is produced using fixed claimed price31/11 by monotone reduced-fee path
relaxation, then every edge is checked exactly; no approximation to a
cycle mean is accepted. The independent verifier does not invoke the
registered graph builders, Karp solver or539 marker implementation.

To see why CT3 gives W_(4,1)(x)<=31n/11 for EVERY finite retained x of
length n, take5 real rank-separated copies of x, with higher entire rank
ranges in successive blocks. These copies still hold5/11 orders. No
successful exchange at gaps4 or1 crosses a block boundary, so their total
actual moves equal5 times those of x. Revealing the5n ranks gives a true
closed normalized5-chain rank walk: every physical residue has n sites
at its end. Its edge fees are the actual whole-macro moves just described.
Sum CT3 on that ONE closed walk. The potential cancels, giving

    11*5W <=31*5n.

No endpoint oscillation, asymptotic n limit, padding assumption, or prefix
acquisition is needed for this macro bound. Comparisons across blocks
are NOT assumed additive; ordinary C<=W+B is used separately in CT1.

The tight cycle can be connected to and from the zero state and pumped.
The resulting closed real rank paths define ordinary retained sources.
Their bridge length is fixed and the55-edge cycle repeats at density31/11,
so the macro intrinsic moves price is exact. Exact macro attainment is
not needed for the complete-word upper and does not say different coarse
cells have one common worst-case attainer.

## 5. Reproduction and remaining goal

New files use the prefix scratch-route-coarse-tile-. The pure sorter
imports no registered implementations and writes no files. A fixed JSON
certificate is independently checked against ALL finite normalized states
and literal ordinary named-key insertion traces; ordinary whole-word
histories check parent acquisition, actual scans and complete sorting.

This closes a global positive obligation that the earlier interfaces did
not close: a concrete growing complete fixed word with an unconditional
all-input paid asymptotic comparison improvement. It still leaves the
Poonen-to-Pratt order gap and moves optimum unresolved. Growing tiles,
different macro families or a joint budget across coarse cells would be
needed for a new asymptotic order; no such consequence is asserted here.

The new independent verifier terminalexit0. It checked all1365 states by
independent physical ideal enumeration inside the proved0..9 height box,
all5005 edges by literal64-key ordinary marked insertion histories, and
every exact integer dual inequality. The55-edge tight cycle was pumped
into4 ordinary retained inputs of lengths80/135/575/5525, whose actual
macro moves195/350/1590/15540 have the SAME fixed price gap335/11.
It checked46233 ALL original permutation histories through N8 plus120
varied ordinary original inputs up to1499 keys:93391 actual coarse cells
and140359 actual passes, checking held parents before each cell, actual
original scans, moves/comparisons/TOTAL bounds, and final sorting.
Fourteen scalar words include N=10^20 and2^100 without input expansion;
one explicit resource exhaustion returns UNKNOWN with no partial word.

At N=10^6 the actual fixed word has33 coarse cells and60 legal passes;
the finite certificate gives W<=93000000, Bscan=52051065,
C<=145051065 and project TOTAL<=290102130. These are conservative
ALL-input upper bounds, not measured worst-case equalities.

Final route files:

* scratch-route-coarse-tile-sorter.md
* scratch-route-coarse-tile-sorter.py
* scratch-route-coarse-tile-certificate.json
* scratch-route-coarse-tile-verify.py
* scratch-route-coarse-tile-audit.json

All newly stated results are not Lean-verified or externally reviewed.
