# One frontier input pays every cell of an arbitrary Ferrers product-grid support

2026-10-28, solo continuation. This generalizes the full-rectangle
frontier theorem to every divisor-closed Ferrers/downset support inside
a coprime two-base grid. It is a same-input actual lower, not a sum of
passwise witnesses. Arbitrary nonclosed masks and non-grid gaps remain
outside this theorem.

Let (A,Bge2) be coprime. Let heights (h_bge0) be nonincreasing in
(b), and retain

    F={A^a B^b:0<=a<h_b}.

Put (m=max h_b), (K=|{b:h_b>0}|), (R=A^m), (P=B^K), and
assume (nge10RP). Execute every retained cell in a topological order
that removes a maximal cell; numeric decreasing order is one such order.

## FR1. Frontier identity

Use the inverse maps

    T(q,D,S)(i)=i+q[(D-1)(S-1)/2
                    -(D-1)((Dq)^(-1)i mod S)]

and compose them over columns (b=K-1,ldots,0), with modulus
(A^{h_b}). Extend the resulting displacement to the common period
(R=A^m). If a maximal cell is (g=A^{h_b-1}B^b), the complete
(g)-pass maps (V_{mathbf h}) exactly to (V_{mathbf h-e_b}), and
its periodic move count is

    A^(m-1) ell(A,B).

Here (ell(A,B)) is the base period-(A) inverse fee. The proof is
a finite residue calculation: split (g)-chains by residues modulo
(A^{h_b-1}); the inverted edges are (A^{m-1}) reindexed copies of
the base (T(1,B,A)) edges. Removing one maximal cell deletes exactly
one column factor. Induction proves the identity for the whole Ferrers
shape and every maximal-cell order.

## FR2. Finite boundary and one actual history

Take (X_i=i+V_{mathbf h}(i)) and rank the finite keys once. The
source displacement is below (RP/2). Held parent orders (Ag,Bg)
bound each cell's inversion span by the two-generator conductor. The
cumulative endpoint trim over all retained cells is

    2(A-1)(B-1) sum_b sum_(a<h_b) A^aB^b < 2RP.

Thus (nge10RP) leaves at least half of every periodic cell fee in the
finite central interval. With (Q=|F|=sum_bh_b), one actual history
satisfies

    W_n >= n Q ell(A,B)/(2A)
         >= n Q (B-1) floor(A^2/4)/(4A).

The standard positive-semigroup upper gives

    W_n <= n Q (A-1)(B-1)/2.

Hence every Ferrers support with (10A^mB^Kle n) has worst moves of
order (Theta(nQAB)), up to absolute constants, with the lower paid by
one finite input. Outside gaps that are multiples of (R) or (P) stay
inert on this same input.

## FR3. Growing-base consequence

The DT11 rectangle-cover condition requires any support with worst moves
at most (nf) to contain

    Q = Omega((log n)^2/(1+log(f+1))^2)

small cells. Combining this necessary count with FR2 gives, for Ferrers
supports,

    W_n = Omega(n A B (log n)^2 /
                 (1+log(f+1))^2).

For (A,B=Theta(sqrt{log n/loglog n})), this is
(Omega(n(log n)^3/(loglog n)^3)), excluding every Ferrers/downset
support at those bases, including all staircase subsets. For fixed bases,
the statement returns only the known ((loglog n)^{-2}) necessary scale.

The remaining positive route must use a non-Ferrers support, omit divisors
of retained interior cells, or leave the two-base product alphabet. Such
supports still must satisfy DT11; cover sufficiency remains unproved.

## FR4. Verification

`verify_root_oct28_ferrers_frontier.py/.json` checks82 periodic Ferrers
histories,666 actual periodic passes and154,562 frontier identities. It
includes numeric and random maximal-cell orders, multiple coprime base
pairs and nonrectangular shapes. It executes18 finite ordinary histories
with96 active passes and2,238,986 protected central value checks; every
history finishes sorted and records literal W/C/scans. The finite cases
audit FR2; FR1, FR2 and FR3 are analytic statements.
