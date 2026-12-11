# Actual phase-union transport past large connectors

2026-10-11. Independent continuation after the growing-mesh family lower.
This note studies prefixes containing connectors whose individual scalar
modular displacement is large. All retained stock belongs to one actual
distinct-rank orbit and one fixed root threshold.

## Completed-pass correlation transport

Let N be divisible by 2d, with d even, and let y be the binary word
(1^{d/2}0^{d/2})^{N/d}. Use its distinct-rank refinement obtained by
assigning low ranks and high ranks in increasing physical order within
their respective threshold classes. For a gap q, write T_q for a complete
binary q-sort and define its reference defect

\[
 e_q=\tfrac12\|T_q y-y\|_1.
\]

For any actual prefix q_1,...,q_t, its actual binary projection z satisfies

\[
 \tfrac12\|z-y\|_1\le\sum_{j=1}^t e_{q_j}.                 \tag{1}
\]

Indeed a complete q-sort is nonexpansive in Hamming distance: on each
q-chain the distance between two sorted binary outputs is the absolute
difference between their numbers of ones, at most their original Hamming
distance. Apply the triangle inequality against the fixed reference y
at each completed pass. No assumption on the intervening actual state
is used.

The square-wave phase correlation

\[
 C(z)=\sum_{p=0}^{N-1}(2y_p-1)(2z_p-1)
     =N-2\|z-y\|_1
\]

therefore obeys C(z)>=N-4 sum e_q. If h is the actual number of highs in
the first physical half (equivalently the number of lows in the second),
then h>=N/4-||z-y||_1/2, and

\[
 \operatorname{Inv}(z)\ge
 \bigl(N/4-\sum_j e_{q_j}\bigr)_+^2.                       \tag{2}
\]

This completed-pass criterion already tolerates a single q approximately
N/2 whose residue is d/4: its reference defect is approximately N/8,
although its scalar modular drift is d/4. The stronger result below avoids
adding defects for repeatedly encountered large connectors.

## A one-jump theorem for arbitrary many connectors

Partition an actual prefix into background gaps B and connector gaps G.
The passes may be interleaved in any order. Require every g in G to satisfy
g>=N/2. Define

\[
 D=\sum_{q\in B}\lfloor(N-1)/q\rfloor\operatorname{dist}(q,d\mathbb Z),
 \qquad C=\{0\}\cup\{g\bmod d:g\in G\}.                   \tag{3}
\]

Let A={0,...,d/2-1} be the high source phases and A^c the low phases.
For integer E={-D,...,D}, all phase sets below are taken modulo d. At
actual prefix exit, every position with phase outside

\[
 R_{\rm low}=\bigcup_{c\in C}(A^c-c+E)
\]

is forced high, and every position with phase outside

\[
 R_{\rm high}=\bigcup_{c\in C}(A+c+E)
\]

is forced low. Thus the correct transport operation for these connectors
is a union of one-jump translates, rather than a sum of all connector
displacements.

To prove this, execute the actual binary projection with distinct auxiliary
tags, retaining tag order within each threshold class. A successful binary
exchange moves its high tag right and its low tag left. Hence each high
tag is physically nondecreasing and each low tag nonincreasing throughout
the entire prefix. A connector g>=N/2 has chains of size at most two. Its
one possible exchange moves a high tag from below N/2 to at least N/2,
and a low tag from at least N/2 to below N/2. Either tag can participate
in at most one connector exchange over the entire prefix: after this
crossing its monotone physical trajectory cannot reach the appropriate
side of a later connector.

On a background complete q-pass a tag has net displacement kq with
|k|<=floor((N-1)/q). Replace q by a nearest signed representative rho_q
modulo d; its contribution k rho_q has absolute value at most the
corresponding term of (3). Thus total background phase displacement is
in E. A high tag adds either no connector shift or one +c; a low tag adds
either none or one -c. Their final phases lie in R_high or R_low.

These auxiliary tags track the actual threshold colors, not the individual
rank identities within a threshold class. Equivalently, attach tags to
colored slots during the numerical pass, exchange them when a numerical
exchange crosses the threshold, and leave them fixed during same-color
numerical exchanges. Their completed-pass trajectory is the stable binary
sort used above. Complete rank sorting commutes
with threshold projection, and each pass has exactly the same crossing
count on the rank orbit and binary orbit. Consequently the resulting
forced colors and stock belong to the actual rank state. Same-child rank
exchanges do not invalidate the tag construction.

## Quantitative phase-arc stock and actual tail payment

Suppose signed representatives of all connector residues lie in [-a,b],
where a,b are nonnegative integers and

\[
 m=d/2-a-b-2D>0.                                        \tag{4}
\]

The forced-high phase interval is
[a+D,d/2-b-D), and the forced-low interval is
[d/2+b+D,d-a-D). Both contain exactly m integer phases. Thus the actual
first physical half contains at least M=Nm/(2d) highs and the second
contains at least M lows, giving

\[
 \boxed{\operatorname{Inv}(z)\ge M^2=N^2m^2/(4d^2).}      \tag{5}
\]

If every later gap is less than beta and the orbit finishes sorted, each
actual tail high/low exchange at gap q removes exactly q global binary
inversions. All later passes, including any odd gaps, participate in the
payment. Therefore

\[
 \boxed{W_{\rm tail}\ge N^2m^2/(4d^2\beta).}              \tag{6}
\]

In particular, D<=d/16 and connector residues in [0,d/4] give m>=d/8
and an actual reserve at least N^2/256. The number of connectors does
not appear in this estimate.

For a concrete coprime example take d divisible by 8, d>=32, and

\[
 g_0=N/2+d/4+1,\quad g_1=g_0+2,\quad g_2=g_0+4.
\]

All three are odd and pairwise coprime: their pairwise differences are
2 or 4. Their individual residues are approximately d/4, so their total
scalar drift is approximately 3d/4, much larger than d/16. Nevertheless
the theorem uses b=d/4+5, a=0 and m=d/4-5-2D. For D<=d/32 and d>=80,
m>=d/8, preserving at least N^2/256 actual inversions. More generally
any number of connectors N/2+c with c in a fixed arc [0,L], L<d/2-2D,
obey (5), including a dense consecutive collection with gcd 1.

The background can contain every large d-divisible Pratt gap and bounded
residue-drift odd routers. They are executed in the same prefix; their
only charge is D. Thus the construction can extend the earlier growing-
mesh family with large coprime connectors without changing its source.

For an explicit asymptotic instantiation, take the already proved
truncated-Pratt/odd-router family N=2^A, A=2^s, K=floor(A/s), s>=5;
its growing d and cutoff beta=64N/d; and augment the word by the three
pairwise coprime gaps g_0,g_1,g_2 displayed above. The background drift
is strictly less than d/16, and d>=512. Thus
m>d/8-5>=d/16, so its same explicit source satisfies

\[
 \operatorname{Inv}(z)\ge N^2/1024,\qquad
 W\ge Nd/65536>
 \frac1{131072}N^{3/2-(\log_2 3)/(2s)}.                 \tag{7a}
\]

All three new gaps lie above N/2 and have centered residues approximately
d/4. Their aggregate scalar drift alone is greater than 3d/4, while their
additional mandatory comparison budget is O(N). The augmented family
therefore retains the original Theta(NA^2/s)=o(NA^2) mandatory budget,
has a pairwise coprime large connector block, and still has an actual
N^{3/2-o(1)} lower on one fixed rank source. This uses the earlier family
proof only to bound the background drift; it does not re-prove that result
or infer a matching upper for the augmented family.

## General connector step-budget sumset

The same monotone binary-tag argument works for designated connectors
g>=G, with G not necessarily N/2. Over the entire prefix, a high tag's
total rightward motion is at most N-1, and a low tag's total leftward
motion is at most N-1. Every successful connector exchange contributes
at least G to this motion. Consequently each tag participates in at most

\[
 k=\lfloor(N-1)/G\rfloor
\]

connector exchanges in total, regardless of the number or order of
connector passes and of all background interleaving. For one complete
connector pass, several exchanges of the same tag contribute several
steps to this same global budget.

Choose centered integer residues rho_g for the connectors and form the
real-lift sumset

\[
 C_k=\{\rho_{g_1}+\cdots+\rho_{g_j}:0\le j\le k\},
\]

allowing repetition as a safe overapproximation. High tags have phases
in A+C_k+E and low tags in A^c-C_k+E, modulo d. If every real lift in C_k
lies in [-a,b], the same forced intervals and bounds (4)--(6) hold.
In particular, if all connector residues are in [-u,v], one can take
a=ku, b=kv. The charge depends on the total possible physical exchanges
of one tag, rather than the sum of the per-pass maximum displacements.
For G=N/2, k=1 and this reduces exactly to the one-jump union theorem.

This extension was suggested by the root agent after the one-jump result.
The auxiliary identities remain binary tags; it does not assert monotone
motion of individual numerical ranks within a threshold class.

## General phase-mask interface

There is no need for an even d or a half-period mask in the transport
theorem. For any positive integer d and any A subset of Z/dZ, use the
periodic binary source y_p=1 iff p mod d belongs to A, for p=0,...,N-1.
Assign distinct ranks to its low and high classes in physical order as
before; the rank threshold is its actual total number of low labels.
The number N need not be divisible by d.

With arbitrary background gaps and designated connectors g>=G, define
D and C_k as above, and E={-D,...,D}. The actual forced phase masks are

\[
 U=\{r:r+C_k+E\subseteq A\},\qquad
 V=\{r:r-C_k+E\subseteq A^c\},                         \tag{8}
\]

where all inclusions are modulo d. A position in U cannot hold a low tag:
its low-origin phase would be r+c-e, which (8) forces into A. The symmetric
argument forces low at every phase in V. Each physical half contains at
least floor(N/(2d)) complete periods, even if its starting phase is not
zero. Consequently

\[
 \boxed{\operatorname{Inv}(z)\ge
   \lfloor N/(2d)\rfloor^2 |U|\,|V|.}                  \tag{9}
\]

An actual sorted tail with gaps below beta costs at least the right side
of (9) divided by beta. This interface permits arbitrary masks, coprime
connector phases, odd d, nonaligned N and every background gap, including
small gaps. If its masks are empty the bound is zero; no retention claim
is inferred in that case. The phase-arc theorem (4)--(6) is a quantitative
corollary for the half-period square wave, while k=1 makes C_k a union of
individual connector translates. The root agent independently verifies
this more general interface; the local verifier below concentrates on
the square-wave, near-half, and k=3 cases.

## One uniformly random near-half connector

Fix the source y and the background schedule first, and choose one
connector g=N/2+c with c uniform on {0,...,d-1}. The same source is used
for every draw. Assume D<d/4 and put l=d/2-2D. The phase-arc estimate for
each realized c gives

\[
 m(c)=(l-\operatorname{dist}(c,d\mathbb Z))_+,
 \qquad \operatorname{Inv}(z_c)\ge N^2m(c)^2/(4d^2).
\]

The exact discrete average is

\[
 \sum_{c=0}^{d-1}m(c)^2=l^2+2\sum_{j=1}^{l-1}j^2
                    =(2l^3+l)/3.
\]

Consequently

\[
 \boxed{\mathbb E_c\operatorname{Inv}(z_c)
       \ge N^2(2l^3+l)/(12d^3).}                          \tag{7}
\]

With no background drift this is at least N^2/48. With D<=d/16 it is
at least 9N^2/1024, and at least half of all residues retain N^2/256
inversions when d is divisible by 8. This is a fixed-input average over
connector choices; no maximum/expectation exchange or separate source
per realization is involved. A common small-gap tail converts this
average reserve into the corresponding expected actual move lower.

For several unrestricted independent uniform connector residues the
one-jump union can cover all phases. This note does not prove a polynomial
retention theorem in their number. Its proved multiple-connector result
is the quantitative common-arc criterion (4), which permits pairwise
coprime gaps and arbitrarily many connectors with large aggregate scalar
drift. No universal spectral-retention assertion is made.

## Independent actual-orbit verifier

`verify_agent_nearhalf_phase_union_transport_61.py` executes complete
prefixes on distinct ranks and separately on tagged threshold colors.
It verifies the actual projected state, crossing counts, monotone tag
motion, the global connector step budget (including a k=3 case), net background modular
displacement, forced phase intervals, retained root stock, and every-gap
tail payment. It also checks the exact fixed-source random-residue
average separately. All seven trajectories execute every gap of the
truncated-Pratt/odd-router word augmented by their connectors. The k=3
case uses a lower prefix cutoff; it does not omit the intermediate gaps.

Completed exact trajectory results:

| N | K | d | connectors | k | background D | full scalar D | safe phases m | actual entry Inv | actual tail crossings |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 65536 | 0 | 256 | 1 positive | 1 | 2 | 66 | 60 | 265715843 | 530687 |
| 65536 | 0 | 256 | 1 negative | 1 | 2 | 66 | 60 | 268959744 | 1394114 |
| 65536 | 0 | 256 | 3 pairwise coprime | 1 | 2 | 203 | 55 | 244659203 | 462743 |
| 65536 | 0 | 256 | 32 consecutive | 1 | 2 | 2546 | 29 | 135061507 | 146501 |
| 262144 | 1 | 256 | 3 pairwise coprime | 1 | 2 | 203 | 55 | 3897872387 | 1726129 |
| 262144 | 0 | 512 | 32 consecutive | 1 | 6 | 4598 | 85 | 3206168960 | 2665144 |
| 16384 | 0 | 128 | 3 pairwise coprime | 3 | 2 | 65 | 33 | 21445379 | 117499 |

The fixed-source random-residue audit uses N=16384,d=128 and all 128
connector choices. The sum of actual entry inventories is 2164260864;
97/128 phases have the proved reserve at least N^2/256. The exact
phase-square sum and expectation inequality (7) both pass.

```text
PASS: actual_rank_prefix_moves=118685, actual_rank_prefix_passes=100,
actual_source_trajectories=7, all_gap_tail_passes=205,
connector_tag_crossings=232576, fixed_source_uniform_residue_cases=128,
general_sumset_trajectories=1, pairwise_coprime_connector_cases=3,
prefix_threshold_crossings=117903, reference_correlation_passes=4,
tail_crossing_moves=7042817
```

These finite runs audit exact identities and actual trajectories. The
transport theorems and asymptotic retained-stock conclusions follow from
the proofs above, rather than extrapolation from these runs.
