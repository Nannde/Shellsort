# Exact coarse charges inside the same rectangular original

2026-10-28. Multi-runner extension of PR with a conserved charge vector
and an orthogonal energy identity. All quantities here are affine raw-key
quantities. No ordinary compressed-rank energy identity, uniform move
lower, or unrestricted complexity conclusion is asserted.

## DC1. Restrict an entire row composition modulo any dyadic divisor

Let R=2^m and D=2^s divide R,1<=s<m; put L=R/D. Use PR's row

    T(i)=i+d+q(R-1)-2q*((3q)^(-1)i+phi modR).

Here q is odd. For an input residue c in[0,D), set

    I=(3q)^(-1) modR, eta=(Ic+phi) modD,
    raw=c+d+q(D-1)-2q eta,
    c'=raw modD, d'=(raw-c')/D,
    phi'=((Ic+phi-eta)/D) modL.                     (DC1)

The divisions are exact and substitution proves

    T(Dt+c)=D T_(L,q,phi',d')(t)+c'                 (DC2)

for every signed integer t. At each row of a composition, propagate the
CURRENT c' into the next row. This yields D actual child affine
permutations Z_c and final residues e_c with

    X(Dt+c)=D Z_c(t)+e_c.                           (DC3)

The map c->e_c is a permutation. The mean displacement d_c of Z_c is
the sum of its row drifts, since row composition adds the affine means.
Thus the original runner mean displacement is

    mu_c=D d_c+e_c-c.                               (DC4)

Neither its integer mean nor its residue phases may be discarded when
asserting actual inter-runner orders or the global raw state.

## DC2. The means of the original rectangle are exactly a smaller rectangle

Let X_(m,k) be the original unshifted rectangle of period R and k rows,
and let v_(m,k)(i)=X_(m,k)(i)-i. Then, for D=2^s,

    (1/L) sum_(t=0)^(L-1) v_(m,k)(Dt+c)
        =v_(s,k)(c), 0<=c<D.                       (DC5)

Proof tracks the same original through its defining row composition.
Before a row, the restriction to residue c is an affine bijection with
one output residue modulo D. Its output indices modulo R visit exactly
that residue class, once each. Therefore its row residue index has form
eta+D j, with j running through0,...,L-1, and its mean is
eta+D(L-1)/2. The mean displacement ADDED by a zero-phase zero-drift
row is consequently

    q(R-1)-2q[eta+D(L-1)/2]=q(D-1)-2q eta.

This is exactly the corresponding row's displacement at that residue
for period D. The output residue updates by the same smaller-period row.
Induction from the identity proves DC5. No averaging over independent
inputs or over word choices is used; this is an exact deterministic
average across physical runners of ONE original.

## DC3. Exact splitting and conserved raw charge on the real high prefix

The original holds3^k-order. A gap r2^a3^b with a<s and b<k has priority
at most

    Z_(s,k)=11*4^(s-1)*9^(k-1).

Any higher-priority request not divisible by D must therefore have b>=k,
and is an inert multiple of retained3^k. All other active requests in
this prefix are D-multiples. They split exactly into the D child passes
of gaps g/D with priority divided by D². Their periodic fees sum to the
parent fee. The actual children evolve together from DC3, not from
independently optimized sources.

Every such pass preserves each runner's raw-label mean: each actual
exchange lies within one physical residue class and exchanges two keys.
Per-period sums also agree when an exchange wraps the fundamental
period, by cancellation over the full periodic orbit. Thus mu_c is
constant throughout this high prefix, and remains the value in DC5.
Inert nonmultiples change nothing. Comparisons/scans of these passes
are still paid in the actual finite word; the statement is not a
permission to grant their entry orders for free.

## DC4. Energy splits exactly into internal and coarse parts

For any state still satisfying DC3, write

    Z_c(t)=t+d_c+z_c(t), sum_(t<L) z_c(t)=0.

Its parent displacement at Dt+c is D z_c(t)+mu_c. Consequently

    Q_parent=D² sum_c sum_t z_c(t)² + L sum_c mu_c². (DC6)

During the prefix in DC3, the second term is CONSERVED, not a new
payment on every pass. By DC5 its original value is explicitly

    B_s=(R/2^s) Q(X_(s,k)).                          (DC7)

This is useful exact state information, but it is raw affine energy,
not unweighted successful moves and not ordinary rank-compressed Q.
Transfers RF and LE retain their stated distinct scopes.

For the original fixed vector v on R sites, the sigma-fields of
residues modulo1,2,4,...,R are nested. Their conditional mean vectors
mu^(s) therefore give the exact deterministic orthogonal identity

    B_s-B_(s-1)
       =sum_(i=0)^(R-1) [mu^(s)_(i mod2^s)
                         -mu^(s-1)_(i mod2^(s-1))]²>=0. (DC8)

B_0=0 for the zero-charge original and B_m=Q_parent(original). Thus
sum_s(B_s-B_(s-1))=Q_parent(original), whereas sum_s B_s generally
counts the SAME reserve repeatedly. The preserved prefixes have
different cutoffs Z_(s,k); one cannot add their reserves as if each
were independently consumed on the full common history.

## DC5. A concrete error avoided by keeping charges

The affine displacement v=(3,-3,3,-3) has global mean0 and is a valid
integer bijection. Its two parity runners have means3 and-3. Each runner
is internally sorted, but the parent has the inversion X(0)=3>X(1)=-2.
Subtracting each child's mean produces the identity displacement0 and
erases that inversion. Charge normalization is harmless for comparisons
within ONE runner only; it is not a replacement global state before an
odd-gap pass. DC4 keeps the missing inter-runner information explicitly.

## DC6. Remaining obligation and checks

The formulas identify exactly which portion of raw disorder survives a
same-residue prefix and how its original value is inherited at smaller
periods. A move lower still needs to bound how efficiently later genuine
cross-residue passes can remove that reserve, including correlations
between physical gaps and key spans. No constant charge-to-move
conversion or all-scale fee additivity is asserted. CT's diagonal
Rm² lower and the main all-schedule objective remain unproved.

The independent checker verifies19260 signed restriction identities,
105 coarse-original mean identities,3900 actual high-prefix passes,
33964 runner-mean conservation checks,3900 exact energy splits and2906
parent/child fee sums. All pass, including the explicit charge-erasure
counterexample. These are periodic exact computations; no finite-array
energy equivalence is inferred. Existing proof artifacts remain unchanged.
