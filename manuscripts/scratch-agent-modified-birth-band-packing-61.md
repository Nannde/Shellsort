# Modified birth-band ranks pack independent protected-phase costs with Green

2026-10-10. Independent research note; main manuscript unchanged.
This generalizes the canonical physically increasing ties. It restores
input freedom inside the same global birth-band framework and handles
the cheap canonical (B-1,1) witness. It does not establish a universal
super-B-log-B lower for descending O(log B)-pass schedules.

## Birth bands and arbitrary internal assignments

Fix B and any finite positive gap word q_1,...,q_p. Let S_0={0},
S_j=<q_1,...,q_j>, and I_j={i:B-1-i in S_j}. Put

    K_t=I_t minus I_(t-1), 1<=t<=p,
    K_0=I_0, K_infinity=[0,B) minus I_p.

Assign consecutive increasing global rank intervals to K_0,K_1,...,K_p,
K_infinity. **Within each nonempty band assign any permutation of its
own ranks.** Denote its birth label t or infinity. The usual canonical
input is the special case of physically increasing internal assignments;
the reverse-tie input uses physically decreasing assignments.

Every cumulative cut I_t is the same reflected semigroup mask as before.
It is sorted for every earlier generator q_j, j<=t. Therefore it is
unchanged by those actual earlier passes regardless of the internal
assignments. All Green bounds remain simultaneously valid.

## Protected occupation and autonomous sparse chains

Immediately before pass j, each band K_t with t>=j occupies exactly its
initial physical set; the older ranks occupy exactly I_(j-1). Unlike the
physically increasing canonical input, the individual future token
identities need not be fixed.

For j<t, both boundaries of K_t are fixed by q_j, so no q_j-chain
inversion crosses either boundary. On each physical q_j-chain the K_t
positions constitute one interval of that chain: nested sorted binary
cuts are initial chain segments, and their difference is an interval.
Consequently the actual pass sorts the ranks on K_t's chain positions
and leaves their occupied set fixed. This is a complete restricted sort
on the sparse set K_t, independent of all other bands' internal ranks.
Induction proves exact autonomous histories through passes 1,...,t-1.

At pass t, the band starts mixing with the old ranks. Its **input** order
is still exactly the autonomous restricted history through t-1. Its
q_t-chain internal inversion count is therefore independent of the older
routing. Complete insertion cost is the input chain inversion count, so
these within-K_t inversions contribute once to actual pass cost even
though the subsequent output tokens are not autonomous. No restricted
history after birth t is used in the theorem.

The never-born band has autonomous history through the whole word. Empty
bands, repeated gaps, non-descending words and out-of-block gaps introduce
no exception.

## Exact stage decomposition

At entry to j let L_j be the target-chain inversion count between two old
ranks, occupying I_(j-1). Let N_(t,j) be the inversion count within the
current fixed positions K_t for t>=j. Then

\[
 \boxed{\kappa_{q_j}
    =\Gamma_{q_j}(S_{j-1};B)+L_j+\sum_{t\ge j}N_{t,j}.}
\tag{MB1}
\]

The sum includes infinity. To see exhaustiveness, I_j is fixed even by
q_j and all future band boundaries are fixed by that pass. No target
inversion connects the active I_j ranks to future bands, nor distinct
future bands. In the active set, old-old pairs contribute L_j; new-new
pairs contribute N_(j,j). New-before-old target pairs are exactly Green
and depend only on the unchanged old low mask I_(j-1). Every such new
endpoint belongs to S_j\S_(j-1), so its high token belongs to K_j.
These three types and internal future pairs are disjoint.

MB1 differs from §139: that exact canonical decomposition had zero
N_(t,j), because every future band was physically increasing and immobile.
The Green component itself was never dependent on that choice of ties.

## Same-input optimization is separable until birth

For an internal permutation pi_t of K_t, let W_t(pi_t) be the cost of
the restricted sparse-chain word q_1,...,q_t on K_t. For infinity use the
whole word. The last restricted pass may be simulated to calculate its
cost, but its poststate is not identified with the actual mixed output.
The preceding autonomy and input inversion argument give

\[
 \sum_{j\le t}N_{t,j}=W_t(\pi_t).
\tag{MB2}
\]

All pi_t can be chosen independently inside disjoint consecutive rank
intervals. Dropping the nonnegative old terms and maximizing each pi_t
therefore supplies a genuine shared-input lower

\[
 \boxed{\max_{\text{birth-compatible inputs}}M
 \ge\sum_j\Gamma_j+\sum_t\max_{\pi_t}W_t(\pi_t).}
\tag{MB3}
\]

This is a finite variational interface, not an already-efficient optimizer
or a solved asymptotic estimate. It does not add separately chosen inputs
to the same physical positions: one total rank assignment contains all
the chosen internal permutations simultaneously.

For a random mixture of independent internal assignments, linearity gives
the analogous lower sum Gamma+sum E W_t on that same law of inputs. One
may use any independently certified per-band witnesses or expectations
in place of the maxima. Maximum is at least this expectation; independence
is convenient for constructing the law, not needed for the inequality.

## Reverse ties repair the cheap canonical (B-1,1) branch

For B>=3 use q_1=B-1,q_2=1. The bands are

    K_0={B-1}, K_1={0}, K_2={1,...,B-2}.

With reverse internal ties the initial rank word is

    (1,B-1,B-2,...,2,0).

The first pass swaps positions 0 and B-1 and costs one. It leaves

    (0,B-1,B-2,...,2,1).

The last pass costs binom(B-1,2). Hence

\[
 \boxed{M=1+\binom{B-1}{2}
          =\frac{B^2-3B+4}{2}.}
\tag{MB4}
\]

The Green sum is B-1. The last band's prefix has no internal edge, and
its birth pass has binom(B-2,2) inversions. Thus MB3 is exact on this
family:

    (B-1)+binom(B-2,2)=(B^2-3B+4)/2.

The original physically increasing tie input had only B-1 moves. Its
cheapness does not survive optimization of the internal birth-band ranks.
This repairs that counterexample to an input-restricted interface, not
all possible short-schedule cheap branches.

## Full Pratt: birth-current cost vanishes but earlier protected cost need not

For full descending Pratt, every new endpoint u at gap h has the unique
Green predecessor u-h in S_before. If two new endpoints v and u=v+h
existed, then v-h would be old and u=(v-h)+2h would be old by the
completed 2h parent, contradiction. Therefore

\[
 \boxed{K_h\text{ contains no physical pair at distance }h.}
\tag{MB5}
\]

For u=v+ah with a>=1, the same argument uses the old endpoint v-h and
the old increment (a+1)h. Thus all multiple-h pairs are excluded and
N_(birth,birth)=0 for every internal
assignment. The protected gain on Pratt comes solely from future bands
sorting during earlier larger-gap passes.

Those edges genuinely exist. At B=8, the gap-2 birth band has endpoints
{2,5}; an internal reversal is sorted by the earlier gap-3 pass and adds
one protected move. Future occupation stays fixed but token identities
do not.

Because every actual Pratt pass is a disjoint matching, a useful static
upper on this protected interface is

\[
 \sum_t W_t(\pi_t)
 \le E_B:=\sum_j\#\{u:q_j\le u<B,
                    \beta(u)=\beta(u-q_j)>j\}.
\tag{MB6}
\]

It counts all eligible earlier-gap edges whose endpoints share one
future band. Only inverted edges become moves; they may not all be
simultaneously achievable over the whole word. MB6 is not a lower bound
or an asymptotic estimate. The quadratic inventory
sum_t binom(|K_t|,2) is another general upper on protected cost: within
each autonomous band an inverted swap decreases its ordinary relative
inversion count, and the initial inventory is at most binom(|K_t|,2).

## Verification and the still-open arbitrary-word gate

`diagnose_agent_modified_birth_bands_61.py --audit` checks the occupation,
restricted-history identity and MB1 on 955 arbitrary words with 2,654
stages (B<=6, word length<=3, gaps 1,...,B+1), using reverse ties. It
independently compares the O(B*passes) Pratt matching implementation
with full chain inversion accounting and restricted histories for
B=2,...,64, and verifies MB4 for B=3,...,64. All exact checks pass.

The script's `pratt_fast` is an O(B*passes) actual-rank scan. Each inverted
edge is assigned to Green, old, or same-future-band cost, giving the
protected stage counts without quadratic pair enumeration. Its default
diagnostics are finite data and imply no growth rate.

For the reverse-tie Pratt input the scan at B=1024 gives Green 1023,
protected internal cost 1125, shared lower 2148, and actual cost 6398.
At B=2048 these are 2047,2483,4530,14912. The protected portion is far
below the actual total in these finite cases; the actual remaining old
queue cannot be appended to the independently optimized right side of
MB3 without tracking the chosen band inputs. These numbers do not give
an asymptotic protected-cost rate or certify super-B-log-B growth.

The new degree of freedom in MB3 removes the specific canonical cheap
input obstruction. To obtain a super-B-log-B lower for every descending
O(log B)-pass word still requires an analytic alternative: a large Green
sum, a large independently certified sum W_t, or a post-birth shared cost
paid without restarting incompatible rank assignments. The conductor
product of §148 does not presently force any of these internal restricted
cost maxima to be large. A conductor hole count alone does not identify
the rank routing within each sparse K_t.

No arbitrary short-word impossibility or optimal Shellsort asymptotic
conclusion is asserted. The protected-band lower is a concrete enlarged
same-input interface for that unresolved gate.

## A directly computable protected-phase witness

For each band K_t, let e_t be the first j<=t for which two of its physical
positions share a q_j-chain; use infinity if no such j exists. Until e_t
every restricted pass is a no-op for every internal assignment. If
m_(t,r) counts K_t positions of residue r modulo q_(e_t), a reverse
internal assignment therefore contributes exactly

\[
 A_t^{\rm first}=\sum_r\binom{m_{t,r}}2
\tag{MB7}
\]

at that first touching pass. These per-band witnesses coexist in the
single reverse-tie input, so without evaluating any later routing,

\[
 \boxed{M_{\rm reverse}\ge\sum_j\Gamma_j
                         +\sum_t A_t^{\rm first}.}
\tag{MB8}
\]

For an arbitrary schedule this is a static semigroup birth-partition
certificate. In full Pratt every such first-touch chain contains at
most two K_t positions: three would produce a reverse inversion at
distance 2q_(e_t), contradicting the completed parent sorts while all
earlier restricted passes were no-ops. Thus that specialization counts
first-touch edges, rather than large chain squares. It can detect sparse
protected band activity, but does not by itself sum all subsequent
within-band episodes. On Q(B-1,1), it detects the entire quadratic band
term because its first touching pass is gap 1.
