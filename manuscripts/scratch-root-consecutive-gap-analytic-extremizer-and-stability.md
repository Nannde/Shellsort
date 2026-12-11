# Analytic consecutive-gap acquisition maximum and common-height stability

2026-10-15. Root alone. Continuation of428, preserving the423--426
local-versus-completed-word correction. Not Lean-verified. No priority
claim for the ordering inequality or two-pass asymptotics. This note
proves an unbounded-parameter sharp conditional acquisition theorem,
not the final unrestricted Shellsort complexity theorem.

## Exact statement and the actual entry class

Let q>=2, m>=1, epsilon in{0,1}, p=q+1,

    L=mp-epsilon, N=qL, g=p.

All gaps q,g are legal and L>=q>=2. The entry x ranges over ALL
ordinary permutations of N keys that are q-sorted. There is no free
assumption that x also holds any other previously executed gap.
Define

    M=q(q-1)m[p(3m+1)-6epsilon]/12.

Then max_x W_g(x)=M. An attainer is the descending-residue block entry

    x*_(kq+r)=L(q-1-r)+k, 0<=r<q, 0<=k<L.        (1)

The unique maximizing BLOCK order is q-1,...,0 from lowest to highest
values. We do not claim uniqueness among ALL nonblock entries.

## The ordering certificate, proved for every q

Apply428 to static distance weights lambda_d=[g divides d]. It suffices
to maximize a single block order. For r<s and d=s-r in[1,q-1], let A_d
count eligible physical pairs first in r, second in s, and B_d the
opposite physical direction. Physical gap multiples a*p qualify in the
first direction iff a=d+bq, and in the other iff a=q-d+bq. Consequently

    A_d=sum_(b>=0)(L-d-bp)_+
       =p*m(m+1)/2-m(d+epsilon),
    B_d=sum_(b>=0)(L-p+d-bp)_+
       =p*m(m-1)/2+m(d-epsilon),
    A_d-B_d=m(p-2d).                              (2)

In epsilon=1,d=1 the final B term is zero, already handled by the
positive part. Pair counts are never negative. Descending residues
choose A_d. For any other low-to-high block order pi, write a_ab=1
if label a appears BEFORE b in pi, for a<b, and set

    K=sum_(a<b) a_ab,
    D=sum_(a<b)(b-a)*a_ab,
    Q=sum_(a<b<c)(a_ab+a_bc-a_ac).

For each ordered-label triple a<b<c, a_ac=1 forces a_ab=1 or a_bc=1:
otherwise pi places c before b before a. Thus EVERY summand defining
Q is nonnegative (in fact each is0 or1). Each pair belongs to q-2
triples, while a long pair(a,c) occurs with c-a-1 intermediate labels.
Hence

    Q=(q-2)K-2(D-K)=qK-2D>=0,
    E_g(x*)-E_g(block_pi)=m[pK-2D]=m(K+Q)>=mK.     (3)

This proves the optimum and its block-order uniqueness without an
exponential oracle or a numerical extrapolation. A long pair with
negative individual A_d-B_d is paid by the SAME order's forced short
pairs, not maximized independently. Summing the attained counts gives

    sum_(d=1)^(q-1)(q-d)A_d
      =q(q-1)m[p(3m+1)-6epsilon]/12=M.            (4)

For m=1,epsilon=1, L=q, this certifies that the old424 source is a
global acquisition-MOVE maximizer on ALL q-sorted inputs. It still
does not certify any local band-price rejection of that generator,
as425's completed-suffix sign reversal remains in force.

## A same-entry quantitative stability constraint

For any q-sorted x, let pi_k be the low-to-high order of its q keys
x_(kq+r) at common height k, and let b^(k) be428's rank-block rounding.
Let K_k,Q_k be the preceding counts for pi_k. Put

    D_round(x)=(1/L)sum_k W_g(b^(k))-W_g(x)>=0.

The exact identity and its consequence are

    M-W_g(x)=D_round(x)+(m/L)sum_k(K_k+Q_k),
    sum_k K_k <= (L/m)[M-W_g(x)].                (5)

Here sum_k K_k counts physical same-row ASCENDING key pairs r<s.
All these orders come from ONE actual entry x. Near saturation of M
forces few such violations of descending-residue order. This is a
necessary stability condition, not a sufficient condition for an
actual earlier prefix to produce x; D_round can be large even if this
same-height constraint is small.

For a REAL schedule checkpoint held q-sorted, (5) applies to that
checkpoint. Extra retained constraints may only reduce the maximum;
the witness(1) is not assumed to satisfy them. No summation of
independently attained stage maxima, no uniform-image reset, and no
claim that block witnesses represent the entire suffix is made.

## Comparisons, records, and paid first-pass compatibility

On the explicit source(1), each g-chain's residue increases by1 modq
as the chain is traversed. All keys of a higher residue are smaller
than all keys of a lower residue, while repeated visits to a residue
have increasing k. Thus new chain prefix MINIMA occur at the first
visits to successively larger residues, until residue q-1 is reached;
later cycles cannot create a new minimum.

For roots s=0,...,q-1 the count is q-s. The remaining root s=q starts
in residue0 at row1. It contributes q except at m=1,epsilon=1, where
it contributes q-1. Indeed when L=q, g-chain0 has q positions and all
other g-chains have q-1; when L>=q+1 all g-chains have at least q.
The exact source record count is therefore

    R*=q(q+3)/2-[m=1 and epsilon=1],
    C_g(x*)=M+N-R*.                              (6)

For every entry, C_g=W_g+N-R_g and R_g>=g. Consequently

    M+N-R* <= max_(Fix q) C_g <= M+N-g.          (7)

The gap in this comparison enclosure is only R*-g=O(q^2), independent
of m; exact comparison maximality of the move attainer is NOT claimed.

Acquiring q as the FIRST actual pass is fully payable. Write
U=q*binom(L,2). Reverse each q-chain of x* to obtain an ordinary
original z*. Its q-pass has W=C=U and outputs exactly x*. Every first
q-pass has both W<=U and C<=U. Therefore, over ALL original inputs,

    max_z W_(q,g)(z)=U+M,
    U+M+N-R* <= max_z C_(q,g)(z) <= U+M+N-g.     (8)

These are two-pass acquisition costs, not full-sort costs. No reversal
is inserted for free at an intermediate checkpoint of an arbitrary
prefix. For growing q with m fixed, N=Theta(q^2) and M=Theta(N^(3/2));
for q fixed and m growing, M is quadratic in N. Thus a worst conditional
acquisition can remain expensive even though its new retained order
removes many later generic closure obligations. That observation alone
does not exclude any complete schedule or the secondary random-INPUT
target. The original source itself can become cheap after a completion
suffix, as already established425.

## Verification and boundaries

The accompanying new verifier checks the triple certificate on every
small block order, independent full rank-path maxima (including all
nonblock entries), the bounded428 subset oracle, literal physical
pair counts, direct insertion/record measurements, paid first-pass
originals, and common-height stability on actual q-sorted inputs.
It writes only its NEW audit. Frozen earlier verifiers are not run.

Restrictions matter: L must be mp or mp-1 for this theorem. Other
lengths are not inferred from a finite sweep. Static428 rounding alone
does not handle comparison records or the whole sequential suffix.
The stability bound is a restriction on ONE near-maximizing entry,
not a construction of a deterministic all-input near-optimal word or
a lower against every legal schedule. The main missing step remains
cumulative actual-history traffic/atom occupation and its all-N paid
comparison transfer, with block stitching and all divisor atoms.
