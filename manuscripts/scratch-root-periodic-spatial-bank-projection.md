# Eliminate the rank sum without changing the actual periodic source

2026-10-17. Mutable research interface. No ordinary move coercivity or
asymptotic gain is claimed here; the whole-prefix fee problem remains active.

Let X be a genuine affine q-periodic ordinary source, X(i+q)=X(i)+q,
with its q residues carrying distinct numerical residues modulo q. Retain
q+1 order, so all the following positive spacings are real held constraints.
For a fixed length 1<=L<=q put

    D_(L,r)=Lq+X(r)-X(r-L)>0.

Use the literal extension in this expression, including its q wrap. Write
D=qn+m, 0<=m<q. Across the SAME q consecutive numerical thresholds, the
length-L backward chip window ending at r has value n at q-m thresholds
and n+1 at m thresholds. This is an exact integer histogram identity.

Indeed, the actual q-runner LOW counts at threshold k are
a_r(k)=ceil((k-X(r))/q). A backward window has load

    L+ceil((k-X(r-L))/q)-ceil((k-X(r))/q).

Absorb L into the last ceiling. The difference counts integers in a
translated interval of length D/q; letting k run through q residues proves
the histogram. No separate rank input, free phase, or independently chosen
maximum enters this calculation.

Consequently, for ANY function phi on the nonnegative integers, if psi is
its piecewise linear interpolation, its normalized all-rank window bank is

    (1/(q^2 L)) sum_(k,r) phi(window_(L,r,k))
       = (1/(q L)) sum_r psi(D_(L,r)/q).

This includes x log x, factorial entropy, and quadratic banks. It reduces
an individual window-bank computation from q rank cuts to one actual
displacement vector, with exact integer multiplicities. The q-periodic
restriction is explicit; this formula is not a free periodic reduction of
an arbitrary ordinary input. In a genuinely evolving matching word it
applies separately to each actual output X_t, which remains affine
q-periodic and retains q+1 order.

The new pure tool scratch_root_periodic_spatial_bank_projection.py compares
these integer histograms with direct rank thresholds: 5,996 sources,
43,041 complete histogram identities, including 261 actual same-history
matching passes. It writes no audits. The analytic ceiling identity above
is the all-q proof. This computational simplification does not repair any
of the failed single-pass fee hypotheses; work continues on whole-word
scale transport and actual rank/residue congestion.
