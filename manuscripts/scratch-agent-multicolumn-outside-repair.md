# Outside-semigroup mixing cheaply repairs the interval source family

2026-10-11. Independent agent 6.1-sol/high continuation of the interval
multicolumn obstruction. This is a limitation of that witness family,
not a uniform merger upper bound. No registered source is changed.

## 1. Main result: a genuine common-history repair

Let K=mr with integers m,r>=2, let N=KL, and suppose L>=2m. Consider ALL
r phase sources from the interval obstruction:

    x^c_(Kt+i)=Kt+i-K floor((i+c)/r),  0<=c<r.

They are K,...,K+r-sorted, and their large original inversion reserve
made every word confined to <K,...,K+r> expensive at its first gap 1.
But the SAME fixed word (r,1), on their actual successive states, obeys

    max_c W_(r,1)(x^c)
      <= N(m^2-1)/6 + NK/4.                              (OR1)

Its phase-average bound is better:

    E_c W_(r,1)(x^c)
      <= N[(m^2-1)+K(1-r^(-2))]/6.                      (OR2)

For K=m^2 and r=m, OR1 is O(Nm^2), whereas EVERY source in the family
has Inv(x^c)>=N(m^3-m)/12. Thus one outside-semigroup pass followed by
gap 1 sorts the entire witness family for an asymptotically vanishing
fraction of its initial inversion reserve. Actual comparisons add at
most 2N to OR1 or OR2. This prevents extending the interval-source lower
by assuming that repair of its inversion reserve costs proportional to
that reserve.

These are bounds only for the stated source family. They do not say that
(r,1) cheaply merges every K,...,K+r-sorted input.

## 2. Exact r-pass and exact residual inversion count

Write i=ar+b, 0<=a<m, 0<=b<r, and put

    delta_b=1[b>=r-c],
    z_(mt+a)=mt-(m-1)a.

Then the source has the exact child decomposition

    x^c_(rj+b)=r z_j+b-K delta_b.                         (OR3)

Every residue-b child has exactly the same order type z. Its key set
differs only by the indicated constant. Let v be the increasing sort of
the one fixed finite list z. The ACTUAL output of the r-pass is therefore

    y^c_(rj+b)=r v_j+b-K delta_b.                         (OR4)

No child is restarted or chosen after observing a stage. The r-pass
performs r copies of the consecutive affine m-source sort. For
L>=m-1 its exact move count is independent of c:

    W_r=N(m^2-1)/6-K(m^2-1)(m-2)/24.                     (OR5)

The finite clipped-sum formula from the interval note applies for
smaller L as well.

In OR4, within each child values increase; children with the same delta
also have no mutual inversions. An inversion across delta types must
have an unshifted residue b<r-c followed by a shifted residue b'>=r-c.
For each of the c(r-c) residue pairs it occurs exactly for

    j<=ell and v_ell-v_j<m.

The opposite temporal orientation cannot invert. Define

    D(m,L)=#{(j,ell): j<=ell, v_ell-v_j<m}.

This gives the exact residual identity

    Inv(y^c)=c(r-c) D(m,L).                               (OR6)

Because v consists of distinct integers, D<=m*(mL). There is also a
closed finite formula:

    D(m,L)=mL + sum_(h=1)^(m-1) [
                  (m-h)(L-h)_+ + h(L-m+1+h)_+ ].         (OR7)

To prove it, write the unsorted value set as

    Z={a+mu: 0<=a<m, -a<=u<=L-1-a}.

For a positive value difference h<m, the residue change a->a+h has no
wrap for m-h residues and one wrap for h residues. Intersecting the two
u-intervals gives respectively (L-h)_+ and (L-m+1+h)_+ pairs. Add the
mL diagonal pairs. For L>=m-1, OR7 simplifies to

    D(m,L)=m^2 L-m(m-1)(2m-1)/6.                         (OR8)

The actual final gap 1 costs exactly OR6. Hence the COMPLETE word has
the exact formula

    W_(r,1)(x^c)=W_r+c(r-c)D(m,L).                        (OR9)

Taking max c gives OR1. Averaging uses
E_c[c(r-c)]=(r^2-1)/6 and proves OR2. Boundary corrections in OR5 and
OR8 are nonnegative subtractions and were only discarded for the upper
bounds.

## 3. The reserve separation is uniform across phases

For these divisible parameters, the interval note's period coefficient
is explicitly

    A_c=sum_(i<j)[floor((j+c)/r)-floor((i+c)/r)]
       =r^2 m(m^2-1)/6 + m c(r-c).                       (OR10)

Indeed the c final sites in each r-block gain one floor level, and their
total weight sum_(affected i)(2i-K+1) is m c(r-c). The c=0 coefficient
comes from m blocks of r equal floor levels.

Every floor difference is at most m. When L>=2m the interval note's
exact inversion formula consequently gives

    Inv(x^c)>=L A_c/2>=N r(m^2-1)/12.                    (OR11)

Set r=m and K=m^2. Dividing the worst complete-word upper by this
smallest source reserve yields

    max_c W_(m,1)(x^c) / min_c Inv(x^c)
      <=(5m^2-2)/(m(m^2-1)) ->0.                        (OR12)

Thus the repair is cheaper even under worst-phase cost versus
best-phase reserve. It is stronger than a mere phase-average example.

## 4. Exact first-escape fee for a general outside gap

There is a separate explicit formula before any noninert repair has
occurred. For arbitrary K,r and N=KL, write nq=K t_n+s_n with
0<=s_n<K. On the ORIGINAL phase family,

    E_c W_q(x^c)
      =(1/r) sum_(n>=1) (L-t_n)_+ (K-s_n)
                   min(r,(s_n-r t_n)_+).                 (OR13)

Only finitely many terms are nonzero; terms with s_n=0 are zero.
An inversion at physical gap nq can only have a nonwrapping residue
pair i,i+s_n. Its floor difference must be at least t_n+1. Over all
c, the fraction of phases satisfying this is exactly
min(r,(s_n-r t_n)_+)/r. There are K-s_n residue starts and L-t_n period
starts. Since a q-pass costs precisely the number of original inversions
at positive multiples of q, summing proves OR13.

If all preceding gaps lie in <K,...,K+r>, their passes are inert on
every x^c, so OR13 is also the ACTUAL first-escape fee after that entire
prefix. It is not a formula for later passes on altered states. In the
divisible repair above, OR3--OR9 explicitly carry those altered states
through the whole word instead.

## 5. Static semigroup upper: useful calibration, not a new main theorem

Every positive integer has a unique expression n=aK+b, 0<=b<K. It lies
in S=<K,...,K+r> exactly when a>=ceil(b/r): the shortest representation
of residue b uses ceil(b/r) generators, and longer representations are
obtained by adding K. Thus the holes are

    H={aK+b:1<=b<K, 0<=a<ceil(b/r)},
    genus(S)=sum_(b=1)^(K-1) ceil(b/r),
    conductor(S)=K ceil((K-1)/r).

In particular for K-1=ur+v, 0<=v<r, the genus is

    r u(u+1)/2+(u+1)v.

Every inversion of an S-sorted array has a distance in H, so the exact
elementary distance-count upper is

    Inv(x)<=sum_(h in H)(N-h)_+<=N genus(S).               (OR14)

This is O(NK^2/r), within a constant factor of the interval witness.
It is the standard retained-semigroup bound and is only recorded to
calibrate the source. It is not claimed to sharpen the all-k cubic
constant, or to solve the static sharp-density problem for r>1.

## 6. Scope and audit

OR9 is the main new point: one fixed outside-semigroup word has an exact
cost on all phase sources, with actual intermediate states and explicit
finite boundary corrections. A lower-bound strategy that tracks only
their original inversion reserve cannot charge its destruction one for
one after unrestricted mixing. A stronger source ensemble or another
state statistic is needed for that purpose.

The companion scratch-agent-multicolumn-outside-repair.py checks the
closed formulas against direct finite inversions and actual gapped
insertion runs, checks first-escape fees, and audits the genus formula.
It writes only its own new audit JSON. None of this constructs a cheap
common prefix for all inputs or resolves the arbitrary fixed-word
Shellsort optimum.
