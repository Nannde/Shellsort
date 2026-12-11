# Sparse physical cuts give an actual global shallow-depth subfee

2026-10-18. All-size payment for a restricted class of ACTUAL successes,
continuing GD's single global prefix-rank matrix. No Gray hypothesis is
needed for this subfee. High-depth actions remain unpaid.

Start at ONE real checkpoint x of a finite ordinary permutation of n
ranks. Suppose every lag h>=C is genuinely held there. At later complete-pass checkpoints these orders survive. The stronger
microstate displacement assertion below follows from a SEPARATE
inversion-exchange invariant, not from micro-preservation of old orders:
if A>B exchange at i<j and both old endpoints have displacement<=C-1,
then B-i<A-i, i-B<j-B, A-j<A-i and j-A<j-B. Each new signed endpoint
displacement is bounded by an old one. Consequently every later actual
exchange state satisfies

    |position(A)-A|<=C-1 for each fixed numeric key A. (SC1)

The usual cofinite barrier proof is finite: all sites at least C to the
left of position(A) carry smaller ranks, and all sites at least C to
the right carry larger ranks. Counting them bounds A in both directions.

Fix a positive integer G. Select only cuts p=tG-1 inside [0,n-2]. Every
actual exchange i<j of length at least G crosses at least one selected
cut. Assign it to the FIRST such cut, a deterministic same-history rule.
There are fewer than n/G selected cuts. Nothing is paid at other cuts.

If a fixed key A ever crosses cut p after this checkpoint, SC1 implies

    p-C+2 <= A <= p+C-1.                           (SC2)

Thus at most 2C-2 numeric keys can ever participate at this cut, even
through arbitrarily many subsequent gaps and checkpoints. Further,
whenever A is in that window,

    h_A(p)=#{i<=p:x_i>A} <=2C-3,

with harmless zero/truncation at the finite array boundaries. The same
bound holds for the mirrored suffix-smaller depth c_A(p).

Use the exact same-key depth decrease GD2 at this cut, WITHOUT restarting
at a later phase. Each participating key can be a larger departing key
at depth d<k at most k times; each can be a smaller arriving key at
suffix-depth c<k at most k times. Therefore the total number of assigned
actual successes with length >=G and

    min(d_at_assigned_cut,c_at_assigned_cut)<k

is at most

    4(C-1) k floor((n-1)/G) <=4(C/G) n k.           (SC3)

It is permissible to restrict this count to any desired later set of
passes. The stronger statement counts all subsequent such exchanges
once, not an independently maximized cost for each pass.

The corresponding harmonic depth subfee has the bound

    sum_(assigned length>=G successes) 1/(d+1)
       <=2(C-1) H_(2C-2) floor((n-1)/G),            (SC4)

and likewise for c. It follows from the unique fixed-key departure
depths, with all keys outside SC2 omitted. This improves the naive
all-cuts n^2 bookkeeping to the TRUE ambient linear budget when C/G
is controlled. The exact potential-drop/terminal-reserve form GD3 can
also be summed over these sparse cuts if a later transfer needs it.

## Genuine two-bank and radix checkpoints

At a physical node of the true two-bank construction, the earlier proved
global cofinite entry has C<=6sR while both banks use g>=sR. Put G=sR.
SC3 gives an actual O(nk) price for all shallow-at-canonical-grid actions
of the entire node, and even for all later actions of length >=sR.
There is no factor equal to the number of gaps in the node.

At a true radix-B node, the entry conductor is at most C_B sR for a
finite computable arity coefficient C_B, so the same statement costs
O(C_B n k). Such a pure arity coefficient is permitted by the broad
bootstrap if the remaining high-depth recording term can be shared.

The cuts change as the physical stride decreases, so summing SC3 over
all nodes still pays once per genuine scale. In the binary hierarchy
this is O(nk log q); in a fixed radix-B hierarchy it is
O(C_B nk log_B q). This is a REAL subfee, not an upper for all moves:
the high-depth crossings left out of SC3 can be numerous, and no claim
is made that every small numeric-span action has small cut depth.
An earlier explicit first-Gray-gate example has unit rank span yet both
cut depths large. Gray constraints must pay its actual future core
changes, rather than erase this residual.

## Finite cofinite capacity and the forced-bulk obstruction

A real checkpoint holding every lag>=C has at most (2C-1)^n compatible
ordinary permutations: each fixed key has at most2C-1 possible physical
positions by SC1. This crude product upper deliberately counts many
non-bijections and is therefore safe. Its logarithm is O(n log C).
The same true retained geometry thus has enough INITIAL coordinate
capacity for an O(n log C) Gray fee without rank-block sparsity.

It does not prove that fee: actual success decorations are not themselves
independent choices of compatible inverse input. A forced equality
component of m actual swap bits offers only one real activate/deactivate
choice, while the success-decorated partition assigns activity2^m.
Identifying that partition with an ordinary preimage count would lose
exactly the forced bulk needing payment. A useful compression must place
that bulk into shared physical-coordinate or terminal reserves, then
bound the reserves through the whole Gray history. Merely counting all
checkpoint inputs is not such an injection.
