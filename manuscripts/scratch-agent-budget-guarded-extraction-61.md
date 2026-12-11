# Mandatory budget, guarded local extraction, and the limit of the current source interfaces

2026-10-11. Independent note and verifier; registered sources and shared
manuscript unchanged. All passes are complete insertion sorts of residue
chains. A comparison means a key comparison, excluding the index test.
The positive gaps of a legal word Q lie below n, and Q contains 1.

This note strengthens the available actual-input extraction by a guarded
comparison identity. It also isolates an obstruction: mandatory budget
does not make the closed-atom and prefix-inert ascending-router interfaces
alone give a universal matching Pratt lower. No upper on the worst input
of a dyadic schedule is asserted.

## 1. Mandatory overhead and exact harmless reduction

Write

    B_n(Q) = sum over h in Q of (n-h).

Each pass makes at least one key comparison for each insertion position
h,...,n-1. If W is its number of successful insertion exchanges, the
standard general bounds are

    max(B_n(Q), W_Q(x)) <= C_Q(x) <= B_n(Q)+W_Q(x).       (BG1)

The lower B+W is NOT a general statement. More exactly, let R_Q(x) count
moving insertions which end at the first position of their GLOBAL residue
chain. Each nonmoving insertion has one failed comparison. Each moving
insertion has W insertion comparisons and one failed comparison, except
when it reaches that chain boundary. Consequently

    C_Q(x) = B_n(Q)+W_Q(x)-R_Q(x).                      (BG2)

The established preservation lemma says a complete h-sort preserves every
previous g-sortedness. If h is in the additive semigroup of previous gaps,
the input is already h-sorted: each h-chain step is a concatenation of
forward ordered previous-gap steps. Such a pass is inert on EVERY input.
Deleting it leaves every later state identical. Repeats are a special
case, and every pass after the first 1 is inert. Recompute the prefix
semigroup after each retained gap; delete redundant gaps and truncate at
the retained 1. This preserves the final map and the successful-move trace
on every input and weakly decreases B. The comparison count of the deleted
passes was exactly their mandatory budget. This reduction does not permit
reordering the retained passes.

Thus a possible comparison improvement over Pratt must satisfy
B_n(Q)=O(n log^2 n), and a strict asymptotic improvement needs
B_n(Q)=o(n log^2 n). These conditions refer to the actual word, or to its
harmless reduced representative if redundant passes are removed first.

## 2. Cheap words have few genuinely local passes

Fix any contiguous interval of length m. Give its input ranks its own
contiguous rank interval, assign identity lower ranks to the prefix, and
identity higher ranks to the suffix. No exchange can cross those physical
rank blocks. A global h-chain is a concatenation of already ordered
within-block subsequences. Its insertion sort acts on the middle interval
exactly as the standalone local h-sort, regardless of the residue offset.
For h>=m the middle subsequences are singletons, so the global pass is
inert. This is an actual original input reduction, valid for every word.

Let Q_<m be the original subsequence of occurrences with h<m, retaining
their original order and repetitions. Every such occurrence pays at least
n-m+1 mandatory global comparisons. Hence

    |Q_<m| <= B_n(Q)/(n-m+1).                           (BG3)

In particular, all intervals of length at most n/2 see only
O(log^2 n) local pass occurrences under the candidate budget. Arbitrarily
many very large cheap gaps cannot avoid this bound. Also

    B_m(Q_<m) <= (m-1) B_n(Q)/(n-m+1).                  (BG4)

These are restrictions on the induced actual word, not on the static
number of available gaps. The restriction and its semigroup reduction
can be performed independently at each m.

## 3. A lower-rank guard makes the comparison budget additive

Let p be ANY size-m permutation and let

    g=m-1,    K=floor((n-g)/m),

where n>=2m-1. Construct ONE n-token permutation consisting of g identity
lower-rank positions, K direct-sum copies of p, and identity higher-rank
padding. All rank intervals increase with the physical block order.

Direct-sum autonomy proves that its only moves are the K copies of the
standalone Q_<m execution. For h>=m there are no moves anywhere. For h<m,
every local chain root is at a global position at least g>=h. If a local
insertion reaches that local root, the preceding position of the global
h-chain belongs to the guard or to an earlier rank block and contains a
strictly smaller rank. The insertion therefore terminates by a failed
key comparison BEFORE reaching the global chain boundary. The same is
true when it terminates earlier within the local block. Thus R_Q(x)=0.

BG2 gives the exact guarded execution identity

    W_Q(x)=K W_(Q_<m)(p),
    C_Q(x)=B_n(Q)+K W_(Q_<m)(p).                        (BG5)

The mandatory part includes every global pass and all guard, cross-block,
and padding insertions. This is why BG5 is a valid source-specific
additive statement, although the generic B+W lower would be false.

Maximizing p within this finite local permutation space gives

    max_x C_Q(x) >= B_n(Q)+K max_p W_(Q_<m)(p).         (BG6)

One chosen local maximizer is copied into one original input; the proof
never adds independent maximizing inputs for different stages or sizes.
For m<=n/3, K>=n/(3m). Thus a lower for the worst MOVES of the cheap induced
local word transfers at its per-token rate in addition to the global
mandatory budget. BG6 is a usable all-word extraction principle; proving
a sufficient local move lower remains the hard step.

## 4. Guarded closed atoms give a valid all-word additive lower

Recall A_H=(1,3,...,2H-1,0,2,...,2H-2). The exact closed fragmentation
orbit proves every gap greater than H is inert, and every actual later
active gap is at most H. Therefore this source needs only H guard positions
rather than 2H-1. Let

    K_H=floor((n-H)/(2H)),    3H<=n.

Use the H-position lower-rank guard, K_H copies of A_H, and upper padding.
BG2 again has R=0. The original word acts through its actual strict
running-minimum records below H+1, with all nonrecords inert. The exact
fragmentation recurrence computes its local total T_Q(H). Therefore

    max_x C_Q(x) >= B_n(Q)+K_H T_Q(H).                 (BG7)

The previously proved entropy lower yields

    T_Q(H) >= H ln(2H)/(2 ln 5).                       (BG8)

Choosing H=floor(n/3) gives an all-word lower B_n(Q)+Omega(n log n).
If b_H is the maximum consecutive additive decrease of those records,
including the initial H+1 barrier, the earlier actual inversion-payment
bound additionally gives

    T_Q(H) >= H(H+1)/(2(2b_H-1)).                      (BG9)

The dense multiplicative-record estimate of section 189 can replace BG8
in BG7 whenever its actual record hypothesis holds. This keeps its
super-n-log-n conclusion and makes the mandatory comparison contribution
additive on the guarded source. None of these estimates may be SUMMED
over H without allocating distinct physical blocks. Taking the maximum
over H is always valid. Space-allocated heterogeneous atom blocks are
also valid, using the single guard equal to their largest half-size.

## 5. Packed prefix-inert ascending routers are absorbed by their own budget

Take the exact section-192 router on s=H+L positions, L<=H, with prefix P
whose semigroup avoids

    [1,L-1] union [H,H+L-1].

It pays exactly L-j successful exchanges at complete target stage H+j,
j=0,...,L-1, on one rank realization; all prefix passes are inert. Put a
guard of s-1 lower ranks before K=floor((n-s+1)/s) ordered copies. Autonomy
and the guard argument give, through the end of the selected run,

    W_selected = K L(L+1)/2,
    C_prefix+selected = B_prefix+selected + K L(L+1)/2. (BG10)

An arbitrary later suffix contributes at least its mandatory budget, so
the complete word has C>=B_n(Q)+K L(L+1)/2 on this same input. This is a
valid packed strengthening of the previous single-router move lower.

However, each selected router chain has only TWO local positions. Each
moving insertion exchanges only once. In the global packed execution,
the number K(L-j) of successful insertions is therefore at most the
number n-(H+j) of global insertion positions. Summing gives

    K L(L+1)/2 <= sum_(j=0)^(L-1) (n-H-j)
                 = B_n(selected run).                         (BG11)

Hence the selected contribution certified by this template is never more
than its own mandatory target budget. Under B_n(Q)=o(n log^2 n), these
selected events alone cannot force Omega(n log^2 n). This conclusion does
not upper-bound the arbitrary suffix or rule out another entrance
template with multi-exchange insertions.

The same obstruction applies to any compatible collection of disjoint
direct-sum routers on one input when their prefixes remain inert: at each
selected global pass every certified moving insertion exchanges once,
and the certified events collectively number at most n-h. Thus the
space-compatible sum of their selected payments is bounded by B_n(Q).
Overlapping the physical blocks or replacing actual prefixes by separate
stage entrances would no longer justify such a sum in the first place.

## 6. Budget does not force either existing expensive interface

Let Q_n be the descending powers of 2 below n, down to 1. If r is its
number of gaps, then

    B_n(Q_n)=r*n-(2^r-1)=Theta(n log n).               (BG12)

Its gaps are distinct and none is in the additive semigroup of the earlier
larger gaps, so harmless reduction does not change it. Its actual record
ratios are bounded away from 1 on every substantial atom scale, and it
has no consecutive ascending run of length at least 2.

More strongly, the ENTIRE direct-sum atom source class is cheap on Q_n,
not just one selected atom. At a noninert dyadic stage q, every actual
atom has half-size h<2q: this is true initially for the largest power,
and follows thereafter from the preceding 2q fragmentation. Every active
atom consequently has floor(h/q)=1 and costs exactly q<=h. The total
actual atom half-mass never exceeds its initial sum, at most n/2. Thus

    W_Qn(any direct sum of A-atoms and singletons) <= (n/2)*r. (BG13)

The generic comparison upper then gives C<=B_n(Q_n)+(n/2)r=O(n log n)
on all these sources, including guarded heterogeneous packing. Exact
dyadic H=2^k-1 atom executions pay k*2^(k-1), as previously established.

BG12-BG13 provide an interface counterexample to the implication
"small mandatory budget forces enough dense atom records or enough
prefix-inert ascending target payment to reach the Pratt scale."
They are NOT an upper on max_x C_Qn(x). The known universal comparison
lower applies to Q_n and therefore forces larger cost on OTHER inputs.

The needed new ingredient must detect and charge another actual local
trajectory, allow an active prefix that creates a useful router entrance,
or prove a multi-exchange lower for the induced O(log^2 n)-pass local word.
Mandatory budget and the current two exact source interfaces do not
provide that ingredient by themselves.

## 7. Audit and scope

Run python verify_agent_budget_guarded_extraction_61.py. It uses an
independent comparison-counting complete insertion simulator and imports
only read-only source/semigroup functions from the frozen independent
verifiers. It checks harmless reductions on the same inputs, per-pass
locality, exact guarded C=B+W counts, packed compatible routers and their
budget ceiling, exact dyadic atom counts, and heterogeneous atom executions.
The audit is finite; BG1-BG13 follow from the arguments above. It does not
search arbitrary-order worst inputs or infer asymptotic rates from data.
