# Actual-cost certificates for the multiscale drift-killer candidate

2026-10-11. New independent cost note and verifier. The all-local drift
obstruction is already complete in its separate note; this investigates
actual costs without inferring an upper from failure of that certificate.
We prove an analytic upper only for stated source classes, and a universal
FINITE upper for one saved N=1024 word. Neither proves an asymptotic
worst-input improvement over Pratt.

## 1. A preserved-prefix semigroup gives a legitimate universal upper

Let S_j be the positive additive semigroup of the gaps completed before
the current gap q_j, truncated below N. Every actual prefix output is
h-sorted for every h in S_j. Therefore an inverted pair in one input
q_j-chain can only have physical distance kq_j outside S_j.

There are exactly N-kq_j possible position pairs at that physical distance.
A complete chain insertion exchanges each inverted INPUT pair once. Thus
for EVERY original input, at this actual pass,

    W_j <= U_j := sum_(1<=kq_j<N, kq_j notin S_j) (N-kq_j).  (CC1)

For one insertion key the number of prior inverted partners is at most

    kappa_j=#{k:1<=kq_j<N, kq_j notin S_j}.           (CC2)

This bounds its actual number of exchanges. It is not an estimate of
independent stage maxima which are then used as a lower: CC1 is an upper
valid for every legal actual stage state, so summing is safe. Consequently

    W_Q(x)<=sum_j U_j,
    C_Q(x)<=B_N(Q)+sum_j U_j.                       (CC3)

The second inequality is the standard comparison upper; no generic
C>=B+W assertion occurs.

The finite verifier computes S_j exactly. Start with reachable[0]=true.
After completing gap q, scan t=q,...,N-1 and mark t reachable whenever
t-q is reachable. The forward scan incorporates all multiples of the new
generator and all combinations with earlier ones. Bounds CC1 are computed
BEFORE adding the current gap, matching the actual chronology.

## 2. An analytic source-class upper for every allowed phase choice

The multiscale word contains every router 2^a-1 below its largest dyadic
scale: these are the deterministic M-1 terms, with the smaller routers in
the complete baseline 1,...,255. Additional phase choices subdivide the
descending mesh.

Every initially 2-sorted source remains 2-sorted. Even passes are inert.
Between consecutive odd gaps g,q, the router mesh gives g<=3q. Before q,
the input is both 2-sorted and g-sorted, so its q-chain inversions can
only have physical distance q: even distances are ordered, and odd
distances >=g are g+2k. Adjacent q-chain inversions form a matching because
two consecutive descents would violate the ordered difference 2q.
The first odd gap is also large enough that 3q>=N. Hence

    W_Q(x)<=floor(N/2) r_odd <=(N/2)|Q|             (CC4)

on every initially 2-sorted input. This is an actual source-class upper,
regardless of the internal numerical rank refinement.

More generally fix d=2^u3^v>=2. Every initially d-sorted source retains
that order. The odd-exponent routers g=2^(2j+1)-1 are coprime to d and
have consecutive ratio at most 7. Before the largest such router, current
gaps are at least N/4-1, so each insertion has at most 8 prior chain
positions. After one has completed, d- and g-sortedness imply all inversion
spans are below the Frobenius conductor (d-1)(g-1). Until the next coprime
router, g/q<=7, allowing at most 7d prior inverted chain partners per key.
Scheduled multiples of d are inert. Therefore

    W_Q(x)<=8dN r_nonmultiple <=8dN|Q|.             (CC5)

The word has |Q|=Theta(log^2 N/log log N) and
B_N=Theta(N|Q|). Thus every FIXED-Pratt-d-sorted source has

    C_Q(x)=O_d(B_N)=O_d(N log^2 N/log log N).        (CC6)

The constants are not uniform in d. Arbitrary inputs need not be sorted
at any fixed Pratt gap. CC4-CC6 do not upper-bound those inputs or rule out
expensive growing-mesh, adaptive-mask, or other refinements.

## 3. A finite universal bound and actual executions at N=1024

The saved word in scratch-agent-all-local-drift-obstruction-audit-61.json
has 515 distinct gaps and mandatory budget 346321. Exact CC1 computation
gives

    sum_j U_j=411365,
    max_j kappa_j=2.

Hence its key-comparison count on EVERY permutation of length 1024 is

    C_Q(x)<=757686.                                (CC7)

This is a certified upper, not an exhaustive worst-input computation or
a claim that the upper is attained. Every insertion in this particular
word exchanges at most twice by CC2. At these small parameters the phases
still use the max-128 sample size, so their density is far larger than in
the eventual asymptotic family. These finite facts cannot be extrapolated
to the asymptotic candidate.

The independent complete-insertion simulator also records these actual
same-input totals:

| Original input | Successful moves | Key comparisons |
|---|---:|---:|
| Identity | 0 | 346321 |
| Reverse | 814 | 346791 |
| Half rotation | 85554 | 388943 |
| Closed A-atom | 65000 | 388943 |
| Rank bit reversal | 48894 | 383796 |
| Periodic mesh 2 | 73058 | 399209 |
| Periodic mesh 16 | 75502 | 400054 |
| Periodic mesh 128 | 83040 | 403726 |
| Periodic mesh 512 | 95342 | 404869 |

All periodic sources use the increasing-rank refinement of alternating
high/low half-periods; meshes 4,8,32,64,256 are also saved in the audit.
The comparison counts include the exact boundary correction
C=B+W-R, where R counts moving insertions reaching global chain roots.
The table is not a worst-input estimate and is not used for rate fitting.

## 4. Nondivisor mixing does not automatically make every pass a matching

For the concrete word, q=511 occurs but 2q=1022 does not. Every earlier
gap exceeds q. An additive representation of 2q by two or more earlier
gaps would have size at least 2(q+1)>2q; a one-gap representation is absent.
Thus 2q is genuinely outside the preceding semigroup.

There is one original input which is inert under EVERY earlier pass and
has x_0>x_q>x_(2q). Impose the old prefix order arcs i -> i+h for h>q,
then the two reverse arcs 2q -> q -> 0. Among these three positions the
old prefix has no path: differences q and 2q are not in its semigroup.
The enlarged graph is acyclic. Assign ranks by a topological order.

Executing every prior complete pass on this fixed global rank assignment
is indeed inert. At gap q, its first chain has the three reversed values
at positions 0,q,2q. The first insertion exchanges once and the second
exchanges twice. The complete target pass has exactly three successful
exchanges on the constructed input. Thus a genuinely multi-exchange key
insertion survives all these previous nondivisor connectors.

This is a finite feasibility witness, not an asymptotic cost lower. It
shows why missing 2h/3h closure cannot be replaced by a matching assertion
on arbitrary source refinements. The source-class matching proof CC4
needs its retained 2-sortedness; the constructed source violates it.

## 5. The unresolved asymptotic question

The phase-existence proof controls aggregate nearest-multiple errors and
the mandatory budget. It does not control the prefix semigroup holes
kappa_j or the sum of CC1 over the asymptotic family. The finite value
max kappa=2 does not prove a uniform insertion-length bound. Nor do the
source-class uppers handle arbitrary inputs.

A proof of sum_j U_j=O(B_N) for suitable phase choices would yield a real
sub-Pratt comparison upper, but no such result has been established here.
The known universal Poonen comparison lower remains a necessary baseline.
Conversely, a new expensive common source must be checked through these
actual prefixes rather than inferred from failure of scalar drift.

Run python verify_agent_all_local_candidate_cost_61.py. It verifies every
actual tested pass against CC1, executes 14 complete original inputs,
computes the exact finite universal bound, and constructs/executes the
prefix-inert two-exchange insertion witness. Registered files are read
only; its outputs have separate names.
