# Matching-pass actual charges lie in contracting spacing columns

2026-10-17. Unregistered analytic interface, not a wholeword fee bound.
The full growing-q paid prefix remains unproved.

Let X be one ordinary q-sorted rank-separated input and Y=Q_g X its real
complete g-pass. Assume BOTH 2g and 3g are held. The same orders hold on
the interpolation A_t(i)=X(i)+t[X(i+q)-X(i)], since its endpoints hold them
and the inequalities are linear. Thus every interpolation sorting map is
a matching of disjoint adjacent g-pairs. In particular the exact P of
ST1 has P_ij=0 unless i is j-g, j, or j+g (with the genuine integer lift).

Put d_j=X(j+q)-X(j), e_i=Y(i+q)-Y(i). If j is an actual successful
smaller endpoint in the ORIGINAL pass, then X(j-g)>X(j) and m(j)=1.
For EVERY output row i with P_ij>0,

    e_i <= d_j.                                           (CD1)

Here is a direct proof including all three possible outputs.

* If i=j-g, then Y(j-g)=X(j). Every matching pass satisfies
  Y(k-g)<=X(k): the output at k-g comes from k-2g,k-g,or k, and the first
  two input values are below X(k) by 2g-order or by the actual swap rule.
  Therefore Y(j-g+q)<=X(j+q), proving CD1.
* If i=j has positive occupancy, the comparison between source lines
  j-g and j cannot stay inverted at both interpolation endpoints.
  Otherwise its affine difference is positive for all t, and line j
  occupies j-g throughout. Since it is inverted at t=0, it is consequently
  noninverted at t=1. Thus source j+q is not a smaller endpoint against
  j-g+q, so Y(j+q)<=X(j+q). Since Y(j)=X(j-g)>X(j), CD1 follows.
* If i=j+g has positive occupancy, source j must become a larger endpoint
  against j+g at t=1. It cannot have this role at t=0 because j is already
  the smaller endpoint in a disjoint matching. The affine comparison can
  become inverted only if it is inverted at t=1. Hence
  Y(j+g+q)=X(j+q). On the other hand Y(j+g)>X(j): its possible original
  sources are j,j+g,j+2g; j cannot be its source because it really moves
  left, while X(j+g)>X(j-g)>X(j) by 2g-order and X(j+2g)>X(j) by 2g-order.
  This proves CD1 in the remaining case.

Endpoint equalities of affine comparisons occur at finitely many t and
have zero occupation; the same proof applies whenever P_ij>0. Aliased
matrix entries modulo n can be read as sums over their genuine lifts.

The local reverse Doob transition is V_ij=P_ij d_j/e_i. Thus every charged
column satisfies

    sum_i V_ij >= sum_i P_ij =1,
    R_g := sum_ij V_ij m(j) >= sum_j m(j)=W_g.             (CD2)

This is a pointwise-in-column analytic fact, stronger than the previously
sampled total inequality. In particular ordinary successful moves need
no POSITIVE Pinsker correction when compared with this particular
one-pass Doob fee. It does not bound the sum of R_g over a word. Columns
are not the marginal law of the ST17 wholeword process unless the relevant
future law is uniform, so CD2 is not a free substitution in ST16 either.

Finite exact checks already made with the untouched spacing-transport
module: 5,695 matching ordinary passes through n=7; 2,901 charged source
columns; 6,500 positive matrix entries of charged columns. All satisfy
CD1 and CD2. The proof above, rather than those checks, establishes the
all-size interface.
