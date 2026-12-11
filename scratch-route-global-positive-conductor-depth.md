# A conductor-relative depth requirement for every sparse acquisition family

2026-10-18. New all-parameter structural restriction and a positive design
criterion. It excludes neither unrestricted fixed words nor the current
global-greedy candidate. Research continues at deep actual acquisitions.

Let S_0=<q,R>, R=q+1. A sequence of positive genuinely new generators
g_1,...,g_K produces the actual retained numerical semigroups
S_i=<S_(i-1),g_i>. Let C_i=c(S_(i-1)) be the actual conductor just
before g_i. These conductors are nonincreasing. Assume an integer m>=2
has the property

    g_i >= C_i/m for EVERY genuinely new acquisition i.       (CD1)

No fundamental-parent assumption is needed for the following arithmetic
statement. It therefore applies in particular to true matching words,
while charging every pass remains a separate part of any positive bound.

THEOREM. The final semigroup has the exact finite-translate form

    S_K = union_{n in N_0^K, sum n_i<=m-1}
                (sum n_i g_i + S_0).                         (CD2)

For m=2 this is the safe half-conductor class's one-new-generator form.
For any fixed m, no new mixed-sum depth above m-1 can be indispensable.

Proof. Induct on i. Every representation in S_i is a multiple of g_i
plus an S_(i-1) member. By induction the latter has a representation
using at most m-1 old new-generators and an S_0 member. If this expanded
representation uses at least m new-generators in total, choose any m
of them, with multiplicity, including at least one g_i whenever a g_i
remains. An earlier g_j satisfies g_j>=C_j/m>=C_i/m, while g_i has
the same bound. Their selected sum is at least C_i and is consequently
already in S_(i-1). Replace this sum by its inductive representation
using at most m-1 old new-generators. Total new-generator degree drops
by at least one. Repeat until its degree is at most m-1, or until no
g_i remains, in which case apply the induction hypothesis. This proves
containment in the RHS. The reverse containment holds because every
listed generator and S_0 is actually retained. QED.

There are at most

    M=binom(K+m-1,m-1)

translates in CD2. If the final conductor is C_*, all q Apéry entries
must be at most H=C_*+q-1. The initial Apéry entries are rR, 0<=r<q.
Each positive translate of S_0 has at most floor(H/R)+1 residue minima
at most H. Therefore

    M [floor((C_*+q-1)/R)+1] >= q,                           (CD3)

and

    C_* >= R [ceil(q/M)-1]-q+1.                             (CD4)

With K=polylog(q) and any FIXED m, this gives q^(2-o(1)) conductor.
Thus no fixed relative safe window g>=C_current/m, even one as low
as C_current/1000, can give conductor exponent a<2 with polylogarithmic
acquisition count. This is an actual retained-semigroup restriction,
not a claim about a loose low-set cover certificate.

## The quantitative positive requirement

Suppose K=O(J^2/log(J+2)), J=log_2 q, and a family is to achieve
C_*=O(q^a), fixed a<2. Then CD3 requires

    log binom(K+m-1,m-1) >= (2-a) log q-O(1).

In particular any uniform m in CD1 must be Omega(J/log(J+2)).
Equivalently, somewhere in a successful sparse word an actual new gap
must be smaller than the CURRENT actual conductor by an unbounded
factor of order at least J/log J. A conjectured sparse family cannot
be justified by a fixed-relative-conductor shape alone.

This is useful for the positive constructor search: track C_i/g_i and
the whole low Apéry profile, not just a favorable finite final exponent.
Small true 2g parents have to come from the already acquired rich
profile, rather than the conductor tail. Repeated bottom acquisition
and subsequent valuation interactions may create that depth; this
theorem does not forbid them. The unrestricted global greedy code
allows all these interactions and is not assumed to satisfy CD1 for
any fixed m across unbounded q.

CD2 also suggests an explicit invariant to seek: obtain a residue digit
box whose useful representations really use Theta(J/log J) acquired
generators, while all their parent acquisitions are paid. A bounded
degree union of initial translates cannot serve this purpose.
