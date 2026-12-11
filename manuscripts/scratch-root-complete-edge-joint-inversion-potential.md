# An exact joint inversion potential for the complete random-edge process

2026-10-14. Root alone. All-size theorem for independent random EDGE
order on a complete bipartite min/max process. Legal sparse Shellsort
embeddings are supplied by393/394. This is not asserted for arbitrary
random-color macro processes. Not Lean-verified.

## One input, its rank-side path, and an exact curl

Take P left vertices and Q right vertices with distinct numeric keys.
Process all P Q edges once in a uniformly random order, moving the
smaller key left and the larger right on each edge. Left slot values
only decrease, right slot values only increase, so an edge which is
not currently inverted stays inert forever. All edge priorities share
one word for all ranks of the same numeric input.

Reveal the input's numeric keys in increasing order, writing L or R
according to their initial side. Before a revealed L key, let p be the
number of left keys not yet revealed and q the number of right keys
already revealed. Its expected larger-endpoint credit is393's A(p,q).
Before a revealed R key, the expected credit is B(p,q). This follows
from actual adjacent-threshold matching: eligible binary edges form a
complete graph on exactly those p sources and q sinks. Other binary
slots are inert. All positions within a side are exchangeable under
the uniform complete-edge law; numeric rank order, not physical input
order, determines this side path.

393 gave all B and the p<=q branch of A. The missing branch is

    A(p,q)=[h_(p-1)−h_(p-q)+(q+1)/p]/2,   1<=q<p.

Proof: when p>q, both adjacent threshold matchings have q edges at
completion, so alpha−beta=0. Reflect sides and complement values;
the marker becomes a right marker with q sources and p−1 ordinary
sinks, hence A(p,q)=B(q,p−1), to which393's s<=t formula applies.
When p<=q the cardinalities differ by1, so instead
A(p,q)=1+B(q,p−1), recovering the other branch. A(p,0)=B(0,q)=0.

At a side-path state(p,q), replacing two adjacent rank labels LR by
RL changes only two credits. Its exact difference is

    D(p,q)=B(p,q)+A(p,q+1)−A(p,q)−B(p−1,q)
          =1/max(p,q+1),                 p>=1,q>=0.

Substitute the harmonic closed forms in the three cases p<q+1,
p=q+1,p>q+1; h_k−h_(k−1)=1/k gives the identity. The boundary q=0
uses A(p,1)=1/p for p>1, and A(1,1)=1. All D are strictly positive.
No independent maxima are selected: these are exchanges of adjacent
numeric ranks in the side word of ONE input.

## Exact joint formula, maximizer and linear ceiling

Sort left input keys from largest to smallest as L_1,...,L_P, and
right keys from smallest to largest as R_1,...,R_Q. Define

    Phi(L,R)=sum_(p=1)^P sum_(j=1)^Q [L_p>R_j]/max(p,j).

Starting from the side word with all left keys smaller than all right
keys, the expected cost and Phi are both0. Bubble the side word to the
actual rank-side word. Each inverted pair crosses once, and its curl
is1/max(p,j). Thus for EVERY input, exactly

    E_EDGE W(L,R)=Phi(L,R).

Equivalently, sum393's A/B fees along the input's actual numeric-rank
path and integrate the curl. This retains dependence between ranks;
it is not a sum of their separately worst inputs.

Let r=min(P,Q)>0 and s=max(P,Q). The exact maximum is attained iff
every left key exceeds every right key, and is

    K(P,Q)=sum_(p=1)^P sum_(j=1)^Q 1/max(p,j)
          =2r−h_r+r(h_s−h_r)
          <=P+Q−h_r <P+Q.

For P=0 or Q=0, K=0. For P=Q=m, this recovers2m−h_m from393,
now as an exact maximum over ALL side-rank interleavings. The formula
for K counts2k−1 pairs at max(p,j)=k for1<=k<=r, then r pairs for
each r<k<=s. The ceiling uses h_s−h_r<= (s−r)/r.

## A genuine current-state potential with zero expected drift

At any exposed history, a processed edge cannot currently be inverted,
since it was made ordered when processed and its left/right values
have since only decreased/increased. All current inverted edges are
unprocessed; all currently noninverted edges remain inert. Conditional
on that actual history, the next effective edge is uniform among the
CURRENT inverted edges. Restricting a fresh uniform permutation of the
complete graph gives the identical future state law, because inserting
the missing processed edges now only inserts permanently inert gates.

Consequently Phi(current state) equals conditional expected remaining
successful exchanges. For a state x with nonempty inversion set I(x),

    sum_(e in I(x)) [Phi(x)−Phi(T_e x)] = |I(x)|,

and accumulated moves plus Phi is a martingale at effective edge
events. With I empty Phi=0. This is a joint rank potential, with an
explicit O(P+Q) bound and an exact Bellman equality, for this law.
It is not a deterministic per-edge payment: individual drops can be
smaller than1 and may require averaging over the full active set.

## Transfer boundary: no constant multiple pays arbitrary macro colors

The color-law premise is essential. For the ordinary H-macro input

    x_H=(1,3,5,...,2H−1 | 0,2,4,...,2H−2),

the only active diagonal is d=0. Every d>0 gate has left2i+1 less
than right2(i+d). Diagonal0 swaps all H pairs; afterwards ALL macro
gates are inert. Thus every color word costs exactly H and has just
one effective color event.

The full-complete-graph Phi on the initial side sets has terms p+j<=H+1;
after that color it has terms p+j<=H. Its drop is exactly

    Delta_H=sum_(p=1)^H 1/max(p,H+1−p) <=2.

For H=2k, Delta_H=2(h_(2k)−h_k); for H=2k+1, it is
2(h_(2k+1)−h_(k+1))+1/(k+1). In both parities it tends to2 log2.
Hence no fixed multiple C Phi can pay the actual color's H exchanges
through a nonnegative conditional one-step drift, as H>2C defeats it.
This also defeats C Phi plus a constant offset or a term invariant
under this color. The post-color full-graph inversions are physically
unavailable macro edges; Phi retains their value after the real macro
process is finished.

This counterexample rejects that ONE proposed local potential transfer.
It does not reject E_COLOR W<=C Phi(initial), a geometry-dependent
correction, a different potential, or a general linear macroband mean.
In particular the ordinary input above has W=H, still linear. Any use
of the complete-graph theorem in the full research must explicitly
handle the missing edges and the color grouping.

## Verification and remaining task

The new verifier uses explicit numeric min/max histories over every
small edge order, independent rank-side sums, a direct Phi definition,
and exact rational curl/Bellman checks. Rectangular as well as balanced
states are covered; a separate literal Shellsort implementation checks
the full family x_H and its finite-size potential drop.

Completed independent audit:4160 exact curl identities,2016 additional
A-branch identities,62 numeric initial states over7272206 complete edge
words,242 full side-rank states,962 exact Bellman checks,16 rectangular
maximum checks,2880 exposed-prefix future laws,80 color-boundary family
parameters and5913 complete small color words. Every final check passed.

All-size statements use the rank-side proof and history restriction
above. The unresolved main step is a joint potential valid for the
actual colored chain geometry, then full-band/whole-word transfer and
deterministic all-input selection.393/394 already exclude rank-separable
uniform budgets. The secondary uniform-INPUT expected TOTAL NlogN
question remains separate: no independent random-edge construction
here supplies a sparse all-N Shellsort schedule or controls its scans.
