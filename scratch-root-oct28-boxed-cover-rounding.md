# Capped doubling closes the variable-upper-bound exception

2026-10-28. Self-contained set-cover argument applied to FC's Shellsort
support model. This extends RD's explicitly unbounded result to the
natural0/1 box. It is a limitation of a proof/optimization method, not a
new Shellsort complexity lower or the requested final theorem.

General background and attribution: the relationship between covering
integrality gaps and closure rank has been studied previously, including
Bodur, Del Pia, Dey, Pokutta and Molinaro, *Aggregation-based cutting-planes
for packing and covering integer programs*. Their author-hosted research
entry explicitly treats covering problems with bounds and logarithmic
rank consequences:
https://optimization-online.org/2016/06/5516/ .
No novelty is claimed for a general covering-rank principle. The proof
below is included to verify the exact bounded formulation and constant
used in this Shellsort application, rather than transfer a theorem with
unchecked hypotheses.

## BR1. The box and its monotone closure

For any nonempty finite family H of nonempty subsets of[d], let

    P={x in[0,1]^d: sum_(i in E)x_i>=1 for every E in H}.

Let X=P intersect{0,1}^d. We call Q upward within the cube when x in Q
and x<=y<=1 imply y in Q. P has this property. Suppose Q is compact,
upward within the cube, and X subset Q subset P. Define its CG closure
by all integer-normal cuts c*x>=ceil(min_Q c*x), retaining Q itself.

Signed integer normals introduce no additional difficulty. Write
c=c^+-c^-, with disjoint nonnegative supports, and s=sum_i c_i^-.
Increasing all negative-normal coordinates to1 is permitted in Q and
does not alter c^+*x. Compactness gives attained minima, so exactly

    min_Q c*x = min_Q c^+*x - s.                     BR1

Since s is an integer, the rounded nonnegative cut c^+*x>=ceil(min_Q c^+*x)
and the bounds x_i<=1 imply the rounded signed cut. Thus CG(Q) can be
described within the cube using ONLY nonnegative integer normals. It
is again upward within the cube, and still contains all X.

This argument is different from claiming negative normals are invalid:
they are valid in the box, but their rounded cuts are dominated as shown.

## BR2. Zero-or-one on every upper face

Fix any set H0 of coordinates to1. The face Q_H0 is nonempty, because
the all-one vector belongs to X. Let a be any nonnegative integer normal
on the complementary coordinates, with support U. Write

    gamma=min_(x in Q_H0) sum_(i outside H0)a_i x_i.

If there exists an original edge E disjoint from H0 and contained in U,
then every x in Q_H0 subset P has gamma>=1: positive integer coefficients
are at least1 on that complete uncovered edge.

If no such edge exists, the binary vector equal to0 on U and1 elsewhere
hits every original edge. It belongs to X, hence Q_H0, and has objective0.
Therefore in every case

    gamma=0 OR gamma>=1.                            BR2

This remains true after any number of CG rounds, since the same binary
witnesses survive and the original cover constraints remain valid.

## BR3. Capped doubling survives the next COMPLETE closure

Take any x in Q, and put y_i=min(1,2x_i). Set
H0={i:x_i>=1/2}, and fix these coordinates of x upward to1 to form x'.
Then x' belongs to Q_H0, while y also belongs to Q by monotonicity.

For any nonnegative integer normal c, put a=sum_(i in H0)c_i, an integer,
and let gamma be the minimum of the remaining c-objective on Q_H0.
If beta=min_Q c*x, then beta<=a+gamma, and

    c*y = a+2 sum_(i outside H0)c_i x_i >= a+2gamma.

If gamma=0, this is at least a>=ceil(beta). If gamma>=1, it is at least
a+ceil(gamma)=ceil(a+gamma)>=ceil(beta). Thus y satisfies every rounded
nonnegative cut, and BR1 transfers this to every signed cut. Therefore

    min(1,2x) belongs to CG(Q) for EVERY x in Q.      BR3

Inducting from P gives the explicit inclusion

    x in P implies min(1,2^r x) in P^(r).            BR4

The minimum and multiplication in this statement are coordinatewise.
All coordinates remain within the box. No invalid post-hoc clipping of
the previous unbounded-round result is used; BR2 is the extra face
argument that licenses clipping.

## BR4. Application to the complete Shellsort cut family

Use every fundamental-gap edge from FC, with prices c_g=N-g. AB's
harmonic initial point z_g=min(1,24/g) belongs to this boxed P. Hence

    z_g^(r)=min(1,24*2^r/g)

belongs to the rth COMPLETE boxed CG closure, and its price is at most

    24*2^r*N H_(N-1).                               BR5

The integer optimum is still the universally matching scan minimum I_N.
Combining BR5 with the classical Poonen comparison lower and C<=3B/2
gives the same necessary round count as RD, NOW INCLUDING the box:

    r >= log_2(logN)-2log_2(loglogN)-O(1)
      =Omega(loglogN)                               BR6

before the scan objective can attain its integer value. Every fixed
number of rounds still permits price O(NlogN). Exactly the same argument
applies to BK's fixed-capacity-K covering hypergraph, with constants
depending on K.

This replaces the previous UNKNOWN boxed case, not the underlying final
complexity problem. It does not establish the actual CG rank, estimate
I_N more sharply, or apply to arbitrary extended formulations and other
hierarchies. In particular it says nothing against IC's branch-and-bound
certificates, which make explicit disjoint choices rather than just fixed
rounds of this closure. No bound on actual successful moves follows from
the feasible fractional points.

## BR5. Exact diagnostics and scope

verify_root_oct28_boxed_cover_rounding.py starts from all2615 N20 cuts
and the earlier exact fractional witness. It samples5600 valid rational
aggregate-and-rounded inequalities over four levels, INCLUDING upper-bound
rows with negative coefficients. Twenty-eight sampled normals have negative
coordinates, and49 coordinate-round instances really clip above1.
It checks all sampled rows on each capped point exactly, without a solver.
An additional4000 random upper-face/support cases verify the binary
zero-witness alternative:3722 contain an uncovered edge,278 have a zero
integer witness. The saved JSON reports PASS.

These samples do NOT enumerate all CG cuts. The all-normal proof is
BR1--3, and the asymptotic consequence uses the already attributed
classical Shellsort lower, not finite data. The main goal remains ACTIVE
and unresolved. Formal secondary documentation is complete and remains
the subagent's artifact; this turn changes only main research files.
