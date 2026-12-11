# Reflection-path solution for random diagonal orders on sorted halves

2026-10-11. Independent proof note; registered files and shared manuscript
unchanged. This solves the random diagonal expectation exactly for inputs
whose left and right halves are each increasing. It identifies the
half-rotation as the largest such expected source. It does not cover
arbitrary unsorted halves or full Shellsort words.

## 1. Sorted-half model and the rank path

Let L_0<...<L_{H-1} and R_0<...<R_{H-1} be the two physical halves.
Merge their ranks increasingly and record an up-step for each R token and
a down-step for each L token. This gives a balanced walk M with 2H edges.
For each L_i, let lambda_i=#\{k:R_k<L_i\}; equivalently the matching
inversion edge around L_i is represented by the corresponding down-step.
For each diagonal d=0,...,H-1, the complete gap H+d pass compares
(L_i,R_{i+d}), 0<=i<H-d.

A direct merge-path check gives:

    L_i succeeds at diagonal d iff lambda_i-i>d;
    R_j is the successful partner iff j-r_j>=d,

where r_j=#\{i:L_i<R_j\}. Thus all currently successful positions are
exactly the down-steps whose starting height is >d, paired with the up
steps whose starting height is >=d. The disjoint comparator swaps flip
all such local step orientations.

After the pass the entire path is the pointwise reflection above level d:

    M_new(t)=min(M(t),2d-M(t)).                  (RP1)

The portions below d are unchanged. This is a path identity, not a
mean-field approximation: each flipped down/up pair is one actual
successful insertion exchange, and the pairs are disjoint. Therefore the
pass cost is one half of the number of path edges flipped.

## 2. One-edge threshold recurrence

Track one path edge whose current lower height is m>=0. A diagonal d>m
never touches it or any future descendant of it; condition on the first
remaining relevant diagonal. Under a uniform random order of all
remaining diagonals, that d is uniform on {0,...,m}. If d<=m, the edge
flips once. Its new lower height is

    r=2d-m-1.                                  (RP2)

If r<0 no descendant inversion remains. If r>=0, every still-relevant
future threshold is at most r and is unprocessed, while thresholds above
r are inert for this descendant. Thus the same problem restarts at r.
Let f_m be the expected number of flips from one edge of lower height m,
and f_m=0 for m<0. Then

    f_m=1+(1/(m+1))*sum_{d=0}^m f_(2d-m-1)
        =1+(1/(m+1))*sum_{r=m-1,m-3,...>=0} f_r.   (RP3)

The first-relevant threshold is uniform because a random permutation
induces a uniform relative order on the subset {0,...,m}; no independence
between different path edges is assumed. Linearity of expectation can
therefore sum f_m edge by edge.

## 3. Closed form and exact expectation

Induction in RP3 gives

    f_(2k-1)=f_(2k)=2-c_k,
    c_k=binom(2k,k)/4^k,  k>=1,
    f_0=1.                                      (RP4)

Indeed pair the recurrences for m=2k-1 and 2k; using
c_(k+1)=c_k(2k+1)/(2k+2), the difference telescopes to the displayed
central-binomial expression. The first values are

    f_0=1, f_1=f_2=3/2, f_3=f_4=13/8,
    f_5=f_6=27/16, f_7=f_8=221/128.

For any sorted-half input, sum f_m over its path edges (each edge's
initial lower height m) and divide by two according to the path edge
orientation accounting. Equivalently, if the walk has edge lower-height
multiset \mathcal M, then

    E_pi W = (1/2) sum_(e in path edges) f_(m_e),

with the convention that each successful swap flips two path edges. This
is exactly the actual insertion cost expectation by RP1.

The half-rotation input has path lower heights

    0,1,...,H-1,H-1,...,0,

so its exact expectation is

    E_H=sum_(m=0)^(H-1) f_m.                    (RP5)

Using RP4, this yields

    E_(2k)=(4k+1)(1-c_k),
    E_(2k+1)=4k+3-(4k+2)c_k.                    (RP6)

## 4. Half-rotation maximizes sorted-half expectation

For any balanced path of length 2H, the lower heights of its edges are
bounded by the half-rotation multiset in the dominance order: its sorted
list is termwise no larger than

    0,0,1,1,...,H-1,H-1.

The recurrence makes f_m nondecreasing in m. Therefore the half-rotation
maximizes the exact expected cost among all sorted-half inputs. This is a
pathwise source comparison, not a statement about arbitrary unsorted
halves.

## 5. Scope

The random order is over the H macroband diagonals only. Every pass is an
actual complete insertion pass; no failed comparisons are counted as
moves. The result gives an exact fixed-input expectation and identifies
its sorted-half maximizer. It does not select one deterministic order
that is simultaneously good for all inputs, and it does not cover
smaller gaps whose chains have three or more vertices or either half's
internal inversions.

A verifier independently checks RP1 by direct complete insertion, the
one-edge recurrence, closed values through finite m, and the exact
half-rotation expectation through all H<=8 diagonal orders.
