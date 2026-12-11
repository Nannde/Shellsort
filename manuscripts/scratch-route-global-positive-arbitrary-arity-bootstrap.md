# Arbitrarily expensive finite arity and a sublogarithmic shared coefficient

2026-10-18. Unregistered positive sufficient theorem. The required actual
phase estimate is still open. This does not claim a new Shellsort bound.

Use the genuine radix-window constructor already defined in
`scratch-route-global-positive-radix-window.py`: B is a power of two,
q=B^J, R=q+1 is retained throughout, and the output conductor is at most
2R. Its actual hierarchy has one phase at each d=B^j, 1<=j<=J.

Suppose, uniformly on every genuine ordinary entry to these actual
phases and on every ordinary length m, one proves

    W_phase <= C m [ A(B) + c(B) log(d+2) ].                 (AA1)

Here C is universal, A(B)>=1 is any finite computable function, and
c(B)>=0 is computable with c(B)/log B tending to zero along powers of
two. No polynomial bound on A is needed. All preceding phases, long
insertion chains and retained orders are the ones actually executed.

Summing on the SAME input gives the actual prefix price

    p(q) <= C' [ A(B) J + c(B) J^2 log B ]
         <= C' [ A(B) log q/log B
                 + (c(B)/log B) (log q)^2 ].               (AA2)

Thus any sublogarithmic coefficient in the shared recording term is
enough for a strict little-o global moves improvement, provided the
radix grows slowly enough. In particular c(B)=log B/loglog(B+3) would
suffice. The earlier polynomial-arity-plus-universal-log(d) target is
only a convenient stronger special case.

## Explicit dense computable target moduli

Write logarithms in base two here. Let

    M(b)=max(1,b,A(2),A(4),...,A(2^b)).

For each sufficiently large integer L, choose the largest b>=1 with
M(b)<=sqrt(L), put B_L=2^b, J_L=floor(L/b), and

    q_L=B_L^J_L=2^(b J_L).

Such a b exists eventually. It tends to infinity; b<=sqrt(L), and
A(B_L)<=sqrt(L). Moreover

    L-sqrt(L) < log q_L <= L.

Consequently q_L tends to infinity and its logarithms are dense in the
relative sense needed by the recursive coarse-grid construction:
for every real target log-scale T, a computable q_L has
log q_L/T tending to one. Monotonicity of q_L is unnecessary; one may
enumerate this computable family and choose L=ceil(T), or remove
duplicates. Even a large jump in the selected radix changes the
logarithm of q_L by only O(sqrt(L)).

In (AA2), the first term divided by (log q_L)^2 is at most
O(1/sqrt(L)); the second divided by that square tends to zero by
c(B_L)/b tending to zero. Hence

    p(q_L)=o((log q_L)^2),    conductor<=2q_L+2.             (AA3)

This calculation permits arbitrarily large finite A(B), including
non-elementary growth. It does not permit an unproved dependence hidden
in C or a log(d) coefficient comparable with log B.

## The actual all-N little-o bootstrap

Use the already paid coarse-grid recurrence from
`scratch-root-paid-compression-bootstrap.md`, replacing its floor
choice of q by the computable dense q_L above. Take 1<s<sqrt(2), and
a fixed large integer k with

    K1 (s/k)^2 < 1,       K1=(k+1)(k+2)/2.

Choose L=floor((log N)/k), so q<=N^(1/k). The dense logarithms give
log q/log N ->1/k, while q^{s}=N^{s/k+o(1)} and the conductor padding
O(q) is negligible compared with q^s. For all large N no cell has
degree k+1, since (k+1)log q>log N. There are at most K1 cells of
degrees zero through k, and here every one is charged at full m p(q).
The earlier small top-boundary discount must NOT be used: the dense
modulus can be substantially smaller than N^(1/k) multiplicatively.
The larger constant K1 is harmless because K1/k^2 tends to1/2.
Each physical chain's actual prefix and actual source sorter are paid
as before, using its true length, so D(N)/N is at most K1 times the
paid local macro price. If D(N) is the recursively constructed ordinary
worst moves certificate, normalize by N(log N)^2. For some r<1 and
all sufficiently large N, that recurrence has the form

    f(N) <= epsilon(N) + r f(n_q),

where epsilon(N)->0 and n_q<N. This implies f(N)->0: fix eta>0,
choose a finite threshold beyond which epsilon<eta(1-r)/2, and iterate
until the finite base. The accumulated epsilon terms are <eta/2;
the finite-base term is multiplied by r once per recursive level,
and the number of levels tends to infinity with N. Therefore

    D(N)=o(N(log N)^2) for EVERY sufficiently large integer N.

No quantitative loglog gain follows from arbitrary A and c alone.
The polynomial-A, bounded-c case retains the sharper previously
recorded O(N log^2 N/loglog N) target. Neither conclusion is available
until (AA1) is actually proved. Comparisons/scans are separate because
the formal radix-window word still has q-1 passes.

The remaining research is the common-history recording estimate in
(AA1). Independently paying O(log d) at each of log B valuation stages
gives c(B)=Theta(log B), which yields no gain by this theorem.
