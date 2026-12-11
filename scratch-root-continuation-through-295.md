# Continuation through 295: independent work only

2026-10-11. The user explicitly instructed: do not create so many subagents;
from now on all work must be done by Root alone. All three subagents are
interrupted. Do not start or resume agents. The latest process inventory
showed no python.exe processes. There are no pending shell jobs known.

The long-term goal remains ACTIVE. The unrestricted fixed-word Shellsort
optimal moves/comparisons problem is NOT solved. Comparison baseline remains
Poonen Theorem 4 Omega(N(log N/log log N)^2), versus Pratt O(N log^2 N).
Do not revive O(N log N) comparisons as an open possibility. Earlier section
187 supplies the separate all-word Omega(N log N) move lower bound.

Workspace: F:\code\java\optics-java\docs\shell-sort-monoid.
Do not read specific Lean sources or high-school guides. New results here
are not Lean-verified. Registered proof/verifier/audit files are immutable;
corrections must be new independent notes. Main and indexes may be appended.

## Registration

Main: scratch-chebyshev-prime-weighted-critical-refresh.md, through section295.
Ledger: 40-proved-results-and-prior-art-ledger.md, through entry146.
README.md and scratch-long-term-optimal-shellsort-roadmap.md synchronized.
Latest aggregate: scratch-root-sections-174-295-audit.json.
423 paired displays/unique tags;451 matching source hashes;zero controls.
Command: python verify_registered_sections_root.py.

Earlier details through289 remain in scratch-root-continuation-through-289.md.

## 290: all-k, all-t sharp nonconsecutive cubic

For x both k-sorted and (tk+1)-sorted, k>=2,t>=1:

    Inv(x)<=floor[N t(k^2-1)/6].

Same b_i=k*a_i+i and cyclic U2,U3,V3 as287; potential

    Phi=-U2/(2k^4)-U3/[12k^4(tk+1)]+V3/[6k^5(tk-1)].

Exact legal-color0 bridge n_i satisfies n_(i+1)<=n_i+t, n0=nk=0.
Set y_i=ti-n_i, nondecreasing in[0,tk]. Fixed-sum concavity reduces
slack to three plateaus. With t=T+1, a symbolic Bernstein certificate
contains1245 positive rational monomials and proves all parameters.
Initial/final potentials cancel. This is NOT naive rescaling.

Root exact sharpness family X_(ka+r)=ka-(tk-1)r, N=kM, M>=t(k-1):

    W1=N t(k^2-1)/6-k t(k^2-1)(tk-2)/24.

Sources scratch-agent-nonconsecutive-proof.md, -build.py, -certificate.json,
-verify.py, -audit.json. Root independently checked raw moments and actual
arrays in verify_root_dilated_cubic_independent.py and its audit.
Full symbolic audit61059 bridges plus larger checks;Root3843 bridges,
471 rotated edges,2370 endpoints,55 actual affine arrays and suffixes.

## 291: multicolumn interval semigroup obstruction

Let S(K,r)=<K,...,K+r>,1<=r<K. On Fix(K), if ALL gaps before first1 belong
to S(K,r), one actual source stays unchanged throughout that prefix and
first1 pays at least N(K^2-1)/(24r) for N>=4K ceil((K-1)/r).

Source x_(Kj+i)=Kj+i-K floor((i+c)/r), choose one phase0<=c<r.
For m_ij=floor((j+c)/r)-floor((i+c)/r), exact Inv on L periods is
sum_i<j sum_d=0..min(m_ij,L)-1 (L-d). Phase-average period coefficient
is K(K^2-1)/(6r). Ordered larger tail gives arbitrary finite lengths.

Completed-barrier recursion K~h^a,r~h^b on n=2^h has lower
Omega(N H^(1+2a-b)/log H), H=log2N. This excludes only that stated
family when2a-b>=1. It does NOT exclude outside-semigroup gaps, nor
directly lower-bound pair-entry prefixes (source is already pair-sorted).
Sources scratch-agent-multicolumn-interval-obstruction.md/.py/-audit.json.

## 292: ordinary inversion cannot pay proportionally to long gap

k=2m+1,q=2m,L=m+1,P=kL. Reveal ranks in groups j0..k-1, each with
colors j,j+1,...,j+m modk, filling next site of each color. This explicit
permutation is k/(k+1)-sorted. Actual q pass has

    Wq=m(m+1)(m+2)/3=Inv(X)-Inv(FqX).

Every exchange has unit ordinary-inversion decrease. Endpoints need NOT
have consecutive ranks; no intermediate physical position has rank
between their values. Ordered copies give Wq/N=(k-1)(k+3)/(12k) and
qWq-DeltaInv=Theta(Nk^2). Hence DeltaInv>=qWq-O(Nk) fails on this class.
Group-boundary q-sortedness prevents between-group exchanges; one reverse
consecutive-rank block per group gives the exact count.

Agent hit429 after saving its draft;Root completed an independent proof
and verifier: scratch-root-bulk-inefficient-exchange.md,
verify_root_bulk_inefficient_exchange.py, corresponding audit.
113490 literal swaps checked. Old agent draft remains provenance only.

## 293: interval source is cheaply repaired by outside mixing

For291 source,K=mr,N=KL,L>=2m,m,r>=2, the SAME word(r,1) on ALL phases
has max cost <=N(m^2-1)/6+NK/4. Actual r-pass output:

    y_(rj+b)=r*v_j+b-K*1[b>=r-c],

where v is sorted z_(mt+a)=mt-(m-1)a. Exact

    Wr=N(m^2-1)/6-K(m^2-1)(m-2)/24,
    Inv(y)=c(r-c)[m^2 L-m(m-1)(2m-1)/6].

For K=m^2,r=m the worst word cost divided by smallest initial Inv is
at most(5m^2-2)/(m(m^2-1))->0. Thus initial-reserve lower charging for
this whole phase family fails once outside-semigroup mixing is allowed.
This initially was ONLY a source-family upper, NOT all-input.
Sources scratch-agent-multicolumn-outside-repair.md/.py/-audit.json;
459 actual histories,910 first-escape formulas,55 genus cases checked.

## 294: pairwise moments fail at5/7; mixed cubic succeeds

For all Fix5 intersect Fix7 inputs, Inv<=floor23N/5. Exact complete graph:
330 normalized states in{0,...,6}^5;1050 legal edges. b=5a+i,Z=5b-sum b;
Qd=sum(b_i-b_i+d)^2;T000=sumZ_i^3;T00d=sumZ_i^2 Z_i+d.

    Phi=(-58500Q1-11250Q2+68T000-54T001+33T002-57T003)/7031250.

All edges checked exactly; endpoints equal. Four explicit weighted edges
annihilate Q1,Q2,C1,C2,V3 separately yet average G=14/3>23/5. Thus all
pairwise cyclic quadratic/cubic moments plusV3 fail at sharp rate, while
mixed cubic succeeds. No conclusion that nonpolynomial potentials needed.

Sharp affine window w=(0,-17,-4,-21,-8), X_(5a+r)=5a+w_r has W=23M-30
for N=5M,M>=5. IMPORTANT: residues of w are0,3,1,4,2, not r. Root caught
and corrected this prose error BEFORE registration; equations unchanged.
Sources scratch-agent-nonconsecutive-five-seven-proof.md/-verify.py/-audit.json.
Experiments for other coprime pairs/full cubics are unregistered evidence,
not universal theorems. Do not resume their agent.

## 295: uniform interval router and quadratic residual

MAIN POSITIVE NEXT INTERFACE. Let K=mr,m,r>=2,d>=1. If an ACTUAL input
is sorted at every dK,d(K+1),...,d(K+r), then fixed word(dr,d) completes
each d-chain with

    W<=floor[N(m^2-1)/6]+floor[Nm(r-1)/2],
    C<=W+(N-dr)+ +(N-d)+.

First pass follows287 on each dr-chain using dK and d(K+r). Actual output
preserves interval and is dr-sorted. On each d-chain it is r-sorted with
all mr+s (1<=s<r) retained. Root quadratic potential:

    b_i=r a_i+i,V=sum_i<j(b_i-b_j)^2,Psi=-V/(4r^2).

At legalcolor0edge, n_i=a_i-a0 lies[-m,m] (lower bound requires AFTER
increment). DeltaPsi=sum n_i/2. Thus G<=m(r-1)/2+DeltaPsi; exact finite
endpoints cancel. This gives half of elementary genus bound.

More generally for ANY r-sorted input, h_t^s=a_t-a_s-1[t<s] on actual
rank edge s gives exact Inv=(1/2)sum_edges sum_t!=s |h_t^s|.
For retained numerical semigroup with Apery w_d=r c_d+d:

    Inv<=floor[(N/2)sum_d max(c_d,c_(r-d))].

This is rank-clock accounting, not a new cross-q telescope. At K=m^2,
widthr=sqrtK interval entry has uniform O(NK) two-pass completion.
The missing task is CHEAPLY PRODUCING THIS INTERVAL ENTRY. No such prefix
has been constructed. A product DAG of all K+s generators can explode;
do not assume it yields a polylogarithmic number of passes.
Sources scratch-agent-global-bridge-uniform-interval-routing.md/.py/-audit.json.
Root270 actual histories,23875 quadratic edges,1856 endpoints,
123 generalApery/exactidentity cases passed.

## Next independent work

1. Work alone: current user prohibits new/resumed subagents.
2. Prioritize interval-entry construction with actual prefix comparisons
   charged, possibly on Fix(K) merger inputs. If K~log n/loglog n and
   r~sqrtK, a merger prefix of O(n logn/loglogn) plus295 would meet the
   previous276 sufficient merger gate. Still conditional.
3. Do not repeat finite merger tables or call extra local constants a final
   solution. The main remaining gap is producing useful simultaneous
   retained constraints with cheap actual histories, or a stronger
   all-word lower bound. Obstructions291--293 delimit naive routes only.
4. Preserve frozen proof bytes. Root registration helper scripts290--295
   are one-shot append operations, not idempotent. Do not rerun them.
