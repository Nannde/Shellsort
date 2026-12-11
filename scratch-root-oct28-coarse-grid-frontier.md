# A single frontier input pays every cell of a full coarse product grid

2026-10-28, solo continuation. This proves a same-input lower for a
specified full two-base product grid. It extends the coprime inverse
column construction in `scratch-root-oct28-coprime-column-inverse.md`.
The origin-rectangle extraction now also covers the complete product-grid
support under arbitrary divisibility-linear-extension order: every outside
cell is a multiple of the rectangle periods (A^m) or (B^K), hence inert
on the same source.  Arbitrary sparse masks and non-grid words remain
outside.

Let (A,Bge2) be coprime. Let (m,Kge1), (R=A^m), (P=B^K), and
assume (nge10RP). Execute every gap (A^aB^b<n) in any divisibility-
linear-extension order (numeric decreasing is one choice); cells outside
(0le a<m, 0le b<K) may also be present.

## GF1. Periodic frontier state

For (qge1), (Dge2), and (S=A^h), define

    T(q,D,S)(i)=i+q[(D-1)(S-1)/2
                    -(D-1)((Dq)^(-1)i mod S)].

For a height vector (mathbf h=(h_0,ldots,h_{K-1})), define

    F_h = T(B^(K-1),B,A^(h_(K-1))) o ... o
          T(B^0,B,A^(h_0)),
    V_h(i)=F_h(i)-i.

Factors with (h_b=0) are identities. The finite frontier lemma is:

> If (g=A^{h_b-1}B^b) is the next numeric gap, the complete
> (g)-pass on (i+V_{mathbf h}(i)) produces (i+V_{mathbf h-e_b}(i)).
> Its periodic move count is
>
>     M(A,B,m)=A^(m-1) ell(A,B),
>
> independent of (b), the current frontier, and the chosen cell.

Here (ell(A,B)) is the exact inversion count in one period of
(T(1,B,A)). The proof is a finite residue calculation: split the
(g)-chains by residues modulo (A^a), substitute the displayed
formula for (T), and observe that the inverted edges are
(A^{m-1}) reindexed copies of the (A)-periodic (T(1,B,A)) edges.
The same substitution removes exactly the factor for the updated
height. Induction over the finite frontier proves the output identity.
No limit or independently chosen input is used.

The base displacement gives

    2 ell(A,B) >= (B-1) floor(A^2/4),

so (M/R=ell/Age (B-1)lfloor A^2/4floor/(2A)).

## GF2. One finite original pays all rectangle cells

Take the original finite keys (X_i=i+V_{(m,ldots,m)}(i)), then rank
them once. The affine source holds (R)-order and (P)-order, so every
outside gap with (age m) or (bge K) is a multiple of an order it
already holds and remains inert throughout the history.

The source displacement is below (RP/2). At a rectangle cell, held
parent orders (Ag) and (Bg) bound every inversion partner by the
two-generator conductor. Summing the endpoint trims over all cells
gives a total agreement margin below (4RP). Since (nge10RP), at
least half of each periodic cell fee survives in the finite ranked
history. Therefore this ONE original satisfies

    W_n >= (n/(2R)) mK M(A,B,m)
         = n mK ell(A,B)/(2A)
         >= n mK (B-1) floor(A^2/4)/(4A).

The usual positive-semigroup argument gives the matching order upper

    W_n <= n mK (A-1)(B-1)/2.

Thus, whenever (10A^mB^Kle n), the full rectangle has worst moves
(Theta(nmKAB)) up to absolute constants. The lower is one actual
history, not a sum of independently maximized pass inputs.

## GF3. Consequences

For a full grid with growing bases, choose the largest (m,K) with
(10A^mB^Kle n). When both logarithms are (o(log n)), the lower is

    W_n = Omega(n A B (log n)^2 /
                 ((log A)^2 (log B)^2)).

For A,B=Theta(sqrt{log n/loglog n}), this is Omega(n(log n)^3/(loglog n)^3), excluding the retuned full-grid
candidate at its scan target. Fixed bases recover (Theta(nlog^2n)).

This does not cover arbitrary interior-cell masks; those must omit cells
while satisfying the DT11 corner-cover condition, or use other gaps.

## GF4. Verification

`verify_root_oct28_coarse_grid_frontier.py/.json` checks126 periodic
frontiers,588 actual periodic passes and47,880 frontier-value identities,
plus18 complete ordinary histories with108 active passes,465 permanently
inert outside requests and660,776 protected central value checks. It
includes numeric and random topological frontiers, several coprime
base pairs and non-power lengths. All histories finish sorted and record
literal moves, comparisons and scans. Six additional frontier-only cases
check larger (R,P) displacement scales without constructing length-(n)
arrays. The finite checks audit GF1--GF2; the asymptotic statements are
analytic.
