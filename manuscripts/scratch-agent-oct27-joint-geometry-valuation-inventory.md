# Actual Gray valuation banks have fixed roles across all residues

2026-10-27. Positive all-size geometric reduction on the actual compiled
ordinary history. New scratch theorem, unregistered and not Lean verified.
This is stronger than a single quotient-record block and removes the
cross-residue role/regeneration issue WITHIN one nonexceptional valuation
bank. It does not establish the final ordinary complexity bound.

## JG1. The actual bank, and a true positive-order certificate

Use the real TG5 compiled word and the arithmetically pruned retained
requests from scratch_root_oct27_gray_residue_record_compiler.py. At band
[H,C), H and C are powers of two. Fix v with 2^v <= H/4. Take the WHOLE
contiguous block of original retained gaps g having v2(g)=v. This includes
all its nonzero residues modulo H, in their actual Gray order. Helpers and
zero-residue acquisitions outside the bank remain in the history.

Every gap of this bank is >=H, is not a power of two, and is not 3*2^v.
TG's already proved arithmetic supplies d=2^k<=g, k>v, for which g+d is
a true earlier Gray gap or old-tail gap. The pruned actual word retains
its order even if it omits that move-inert literal pass. For ANY same-
valuation h>=H, not necessarily in the same residue or the immediately
next request,

    2g+h = (g+d) + (g+h-d).

The second positive summand is >=h>=H and has valuation >v; it too is
truly held before g. Thus BEFORE g the actual array holds BOTH

    g+h, 2g+h.                                          JG1

This is a positive sum of held orders, never subtraction of orders.
Finite vacuous gaps are included. In particular no assertion that
3(H+r) held at the entry of an entire record block is needed.

The excluded largest nonzero valuation v=log2(H)-1 has only residue H/2;
its only retained original request is 3H/2, already fully covered by the
TG6 exceptional-compilation bill. H<=2 has no JG1 banks. Power-of-two and
zero-residue original passes also remain in their existing paid account.

## JG2. Every future inverse physical edge only shrinks, never moves

Let x be the state immediately before one bank g-pass and y its literal
output. Fix any future bank gap h and an actual inverse edge (i,i+h) in y.
Because the g-pass is a genuine matching, each endpoint increases,
decreases, or stays unchanged. The g+h order excludes a left increase
with a right unchanged endpoint, a right decrease with a left unchanged
endpoint, and both same-direction changes. If the left increases and
right decreases, their imported keys came from i-g and i+h+g. Entry
2g+h-order excludes this case too. Therefore only

    y_i <= x_i,  x_(i+h) <= y_(i+h)

can occur for a surviving inverse edge. Consequently

    x_(i+h) <= y_(i+h) < y_i <= x_i.                    JG2

The edge has the SAME two physical sites, and its numerical inversion
interval has shrunk. No remote inward transport occurs anywhere across
this entire bank, including between distinct residues. This is the
same-site branch of the old physical-inversion inventory lemma, applied
with JG1's actual added order; it is not a same-key genealogy.

Iterating JG2 shows that every actual future success belongs to the
entry inverse graph of the WHOLE valuation bank. Every such physical
edge is consumed at most once; all retained gaps occur at most once.

## JG3. One immutable bipartition for all these residues

At bank entry form E0 from ALL inverted physical edges whose lengths
belong to this bank's actual retained support. The graph has no directed
two-edge path i -> j -> k: its two gap lengths g,h have a genuinely held
sum g+h (valuation >v and >=H), whereas both inversions would force
x_i>x_j>x_k. Thus sources S and sinks T of E0 are disjoint.

By JG2 every actual successful bank edge lies in E0 and is directed from
S to T. Throughout the whole bank, every S-site value decreases and every
T-site value increases. One can therefore use ALL fixed-role monotone
bank interfaces with a SINGLE entry state, S,T and edge pool. There is
no per-residue restart. The numerical multisets are transported by the
real swaps; no independent component/rank population is chosen.

One may equivalently execute each bank gap as its fixed-role comparator
matching on this support. This assertion concerns the actual successful
swaps and endpoint arrays. Original insertion comparisons and root
continuations must still be billed by their literal positions; they are
not replaced by a network comparator count.

## JG4. A shared all-rank occupation budget, including sparse paths

For each global rank cut k, define the ENTRY threshold graph

    G_k = {(i,j) in E0 : x_i > k >= x_j}.

Projecting the genuine ordinary min/max execution at cut k is EXACTLY
greedy matching on G_k in the same fixed chronological color order.
Once a high source or low sink is used at that threshold it permanently
exits. Therefore all ACTUAL bank events whose numerical interval crosses
k have disjoint physical endpoints and form one matching M_k. In
particular, simultaneously for every cut,

    #{events e: B_e <= k < A_e} = |M_k| <= nu(G_k)
      <= min(#{i in S:x_i>k}, #{j in T:x_j<=k}).        JG4a

There is ONE input x in every G_k and one actual original word for all
M_k. Neither maximum-matchings for independent inputs nor independent
word samples are being summed. nu is a deterministic analysis bound;
actual greedy M_k need not be maximum.

The exact coarea identity and paid thick consequence are

    sum_actual_bank delta(e) = sum_k |M_k|
                             <= sum_k nu(G_k),
    #{actual_bank e: delta(e)>=K} <= (sum_k nu(G_k))/K. JG4b

JG4a also applies jointly to all BT sparse low-key successor paths in
all residue-record blocks of this valuation bank. Their rank intervals
are adjacent along each path; after taking their union, the resulting
path intervals have cut congestion at most nu(G_k). The old statement
that distinct sparse paths may overlap is thus complemented by a REAL
common cut-capacity bound. Their intervals are not asserted disjoint.

For a fixed source physical site i, ALL its event intervals, across all
residues, are pairwise interior-disjoint and concatenate along its
strictly decreasing numeric values. Each cut can occur at that source
at most once. Sinks give the symmetric increasing concatenation. This
also pays any path restart with the same finite source/sink strand;
there is no fresh rank stock for a new residue.

These joint capacities can still be quadratic when summed over ranks.
They do not alone pay unweighted thin event multiplicity: unit intervals
can occupy distinct source/cut slots. An additional Gray service/ancestor
packing argument is needed to prove the desired O(N log H) thin bill.
JG4 is an exact common-population interface, not that missing bound.

## Reproducibility and next constructive obligation

Fresh scratch-agent-oct27-joint-geometry-valuation-inventory.py imports
only the pure requests constructor, then replays complete ordinary
inputs with literal insertion swaps. It checks JG1 before EVERY source
pass for every future bank gap, entry role disjointness, original edge
and rank-interval inclusion for every bank success, JG2 after each pass,
and the shared source/sink cut stock throughout the bank. It retains all
original moves, comparisons and scans, including exceptionals and tails.

144 complete original-input histories through N512 passed. They contain
510 valuation banks (all with multiple residues), 69760 actual all-future
order checks, 47297 bank-entry inverse edges, 25618 consumed bank edges,
197578 future-edge interval inclusions, and total bank rank span225136.
All whole histories have92165 moves,1408848 comparisons,1335123 scans.
These are attained finite counts, not maxima or asymptotic estimates.
The audit is scratch-agent-oct27-joint-geometry-valuation-inventory-audit.json.

Earlier fresh single-residue development is preserved separately in
scratch-agent-oct27-joint-geometry-dynamic-role.py and its own audit; it
is not needed as a proof premise for JG1--4 and its driver is not rerun.
No frozen audit, registration, Lean source, shared handoff/index or goal
file was edited. The final main goal remains active. Next work is actual
Gray service of these common fixed-role/cut strands, including the
physical binary ancestry of shared successors, rather than a renewed
per-residue inventory estimate.
