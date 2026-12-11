# Exact column restriction for the mixed priority history

2026-10-28. All-size paid-prefix recursion for the unresolved mixed-word
periodic move problem. It does NOT yet prove positive incremental fees
or a matching asymptotic lower. It uses the actual same-source histories.

## CR1. Source definitions and a strictly monotone change of keys

Fix R=2^m, m>=1. Define

    T_b(i)=i+3^b[(R-1)-2*((3^(b+1))^(-1)*i modR)],
    X_k=T_0 composed with T_1 composed ... with T_(k-1), X_0=id.

Composition applies the rightmost map first. These are precisely the
rectangular originals of RC/RF. Each is an integer bijection with
X_k(i+R)=X_k(i)+R. For c in{0,1,2} put

    delta_c=(3^(-1)c modR), lambda_c=(c-3delta_c)/R,
    f_c(z)=T_0(3z+lambda_c R).

Then for every integer t and every k>=1,

    X_k(3t+c)=f_c(X_(k-1)(t+delta_c)).                (CR1)

Proof: for b>=1 and any integer z,lambda,
T_b(3z+lambda R)=3T_(b-1)(z)+lambda R, by reducing its centered
expression modulo R. Iterate through the factors T_(k-1),...,T_1 and
finally apply T_0. This is a raw-key identity at ALL signed positions,
not just a comparison of finite residues.

The map T_0 satisfies T_0(y+3)-T_0(y)=1 unless its residue index wraps,
and then the difference is1+2R. Hence f_c is strictly increasing on Z.
Also f_c(z+R)=f_c(z)+3R. Thus each physical3-runner of X_k has exactly
the comparison ordering of a translated X_(k-1) original. This is the
needed order equivalence; f_c need not be an affine linear function.

## CR2. Restriction commutes with EVERY actually executed multiple-of-three pass

Apply any common word of gaps3g_1,...,3g_l to X_k. Its three physical
3-runners do not mix. Within runner c, the operations are ordinary
complete gaps g_1,...,g_l. Strict increase of f_c means all insertion
comparisons agree with those on the translated smaller source, and
each resulting transported key retains the same f_c relation. Thus
CR1 persists at every such complete checkpoint, with X_k and X_(k-1)
replaced by the corresponding REAL evolved states.

The successful move count per physical period R is exactly the smaller
history's count per period R. To see the normalization carefully, count
over a physical interval of length3R. Each of its three runners covers
one full smaller period and pays the same periodic fee e. The total is
3e; the large state and its pass are R-periodic, so its fee per R is e.
There is no extra factor3 and no independent maximization over runners.

## CR3. The actual mixed high-priority prefix has exactly this form

The word uses gaps g=r2^a3^b, r in{1,5,11}, with priority
pi(g)=r(2^a3^b)^2, descending, ties by decreasing gap. Put

    P_m=11*(R/2)^2.

Initially X_k is R-sorted; this order is preserved under every actual
complete pass. Every gap with2-adic exponent a>=m is therefore inert
throughout. If3 does not divide g and a<m, then b=0 and
pi(g)=r4^a<=P_m. Consequently every NONINERT request of priority>P_m
is a multiple of3. This is true regardless of how those requests are
interleaved with the inert R-multiples.

Dividing a gap3g by3 divides its priority by9 and preserves tie order.
CR2 therefore identifies the full mixed prefix of X_k with pi>P_m
with the mixed prefix of X_(k-1) with pi>P_m/9, including exactly the
same periodic paid fee. Infinite formal high-priority requests cause
no convergence issue: every original has bounded displacement, so all
sufficiently large gaps are initially and permanently inert. Use the
finite cutoff covering both coupled originals and discard only these
proved identity passes. The direct smaller-prefix replay gives the
same result regardless of this cutoff.

More generally, define F_k(z) as the periodic move fee of the actual
mixed prefix with priority STRICTLY above z. For every z>=P_m,

    F_k(z)=F_(k-1)(z/9).                             (CR2)

Iterating is legitimate only while the threshold at that step is at
least P_m. This proviso is essential: lowering the threshold below it
introduces nondivisible rough passes and breaks the3-runner separation.

## CR4. An exact residual-fee recurrence and the missing sign

Let E_k be the full periodic move fee of X_k and let
L_k(z)=E_k-F_k(z) be the actual remaining paid fee at priorities<=z.
CR2 at z=P_m gives the identity

    E_k-E_(k-1)=L_k(P_m)-L_(k-1)(P_m/9).             (CR3)

Both L quantities belong to their specified original histories. They
are not independent optimized residuals. CR3 isolates exactly what
would be needed for a positive per-column contribution. Nonnegativity
of each L separately does NOT imply a lower bound on their difference.
The existing numerical stabilization for small fixed m is insufficient
to assert one uniformly as m grows.

There is a uniform-in-k finite bound on each residual expression: any
priority<=P_m has g²=r*pi<=11P_m and hence g<=11R/2. Each such pass is
matching and pays at most R/2 per period. The number of these gaps is
O(m²), so each L here is O(Rm²), with an absolute constant. This bounds
the difference's magnitude but is much too weak to prove the desired
E_(m,m)>=epsilon*R*m². A lower requires an additional common-history
invariant linking the two residual states or their actual fees.

The finite-boundary theorem RF is available once that periodic lower
is proved. It must not be counted as proving CR3's missing sign. Main
unrestricted optimum and the mixed candidate's move order remain open.

## CR5. Independent checks

The checker verifies56(m,k) cases,18288 signed source equalities,1524
strict monotone increments,1787994 evolved prefix raw-key equalities,
4026 exact large/small per-pass fee equalities, and831 actual nonmultiple
inert requests. Each smaller prefix is also replayed directly from its
own original and its own request list. All pass.

The largest checked case m7,k8 has R128, P_m45056 and high-prefix fee
2117 per period. These are periodic exact-integer histories, not finite
arrays or asymptotic evidence. The general recursion is the algebraic
CR1--3 argument; no source files or older audits are overwritten.
