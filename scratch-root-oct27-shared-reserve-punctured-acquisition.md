# One actual reserve buys multiple gaps while deferring one missing order

2026-10-27. Solo continuation of IC and DA, unregistered and not Lean
verified. This is an executable multi-pass acquisition theorem. Its
initial reserve and the original prefix are real costs, not assumed small.

## GS1. Analytical median rounds preserve all held orders

Suppose x is genuinely 2g-sorted. All its currently inverted adjacent
g-edges form a matching. Simultaneously exchange all these pairs. The
result is exactly

    T_g(x)_i = median(x_(i-g), x_i, x_(i+g)),

where entries to the left of the array are analytically -infinity and
entries to the right are +infinity. This identity follows because the
two neighbors satisfy x_(i-g)<x_(i+g) when both exist; only one adjacent
inversion can touch the middle site. Finite-endpoint medians give the
same matching update without moving any artificial entry into the array.

If a gap h is held before the round, each of the three arguments at i
is <= the corresponding argument at i+h. Median is coordinatewise
nondecreasing. Thus h remains held afterwards; equality is impossible
between two actual distinct keys. In particular 2g remains held.

Repeat these analytical rounds until the g-chains are sorted. Every
nonempty round decreases the integer sum of g-chain inversion counts.
The terminal array is the unique full g-sort. Each adjacent g-exchange
deletes one chain inversion, so the TOTAL exchanges in the rounds equal
the moves of STANDARD complete insertion on the same entry, even when
the insertion itself contains long chains.

The rounds are a proof device. The executed schedule still contains ONE
complete g-pass. Its comparisons and scans are those of actual insertion,
not a charge per analytical round. Nor are intermediate states, physical
exchange locations or chronological historical graphs identified with
those of standard insertion.

## GS2. IC's move contraction extends to complete insertion

Assume 0<q<g<N and the actual entry holds g-q and g+q. Their positive
sum supplies 2g, so GS1 applies. Every analytical round retains both
cross-orders. The direct partner argument in IC puts each changed value
at sites p,p+q strictly inside their prior numeric interval. Thus the
interval's integer width drops by at least its number of changed endpoints.

Summing over p gives at least two units of width loss per successful
round exchange. There is NO need to assume N>=2q: an endpoint i of a
g-edge (i,i+g) has neighbor i+q, and the other endpoint has neighbor
i+g-q. They are both valid because q<g. Therefore every changed site
is incident to at least one of the counted q-edges.

Write V_q=sum_(i+q<N)|x_i-x_(i+q)|. Summing all rounds, whose total move
count is the actual insertion count, gives

    2 W_g(x) <= V_q(x)-V_q(F_g x).                GS2a

This extends IC3 from matching passes to COMPLETE insertion, with the
stated cross-order premises. It does not extend IC5's entry-only escape
formula to long chains without further work.

There is a stronger formulation in IC's defect stock. Define

    B_q(x)=sum_(i<q)x_i - sum_(i>=N-q)x_i,
    M_q(x)=sum_(i+q<N)(x_i-x_(i+q))_+.

The overlapping prefix/suffix portions cancel if 2q>N, and always
2M_q=V_q+B_q. Any real inverted swap moves a smaller key left and a
larger key right. Hence every initial-prefix key sum is nonincreasing,
every final-suffix sum nondecreasing, and B_q is nonincreasing. Combine
this fact with GS2a to obtain

    W_g(x) <= M_q(x)-M_q(F_g x).                  GS2b

This is the same stock through the actual pass, not a new bound on its
entry class. No 3g premise or separate matching helper acquisition is
needed for GS2a--b.

## GS3. A whole legal acquisition module spends this reserve only once

Fix q. Let the actual entry x hold 2q, and execute a fixed word
P=(g_1,...,g_t), each g_j>q, whose real entry holds g_j-q and g_j+q.
The orders can come from the paid original prefix or earlier executed
members of P and their positive additive consequences. Then

    W_P(x)+M_q(Px) <= M_q(x).                    GS3a

Every price is on this ONE actual trajectory. There is no factor t.
Comparisons satisfy C_P<=W_P+sum_j(N-g_j), and the scan sum is exact.

If a complete q-pass is appended, it really retains the initial 2q-order.
DA1 gives W_q(Px)<=M_q(Px), so the ENTIRE module obeys

    W_(P,q)(x) <= M_q(x),
    C_(P,q)(x) <= M_q(x)+S,
    TOTAL_(P,q)(x) <= 2M_q(x)+2S,                 GS3b

where S=sum_(g in P,q)(N-g). Omit vacuous gaps >=N. All scans are paid.
Without the terminal q-pass, GS3a retains the unspent M_q as a genuine
reserve. Correction using the ALREADY established sections503/504 and
517.1: every intervening complete gap-sort also dissipates this SAME
fixed-lag stock M_q=L_q. It cannot recharge it. Thus the selected
cross-order passes may be interleaved arbitrarily and their strict
charges still telescope against one reserve. See
[the interleaved fixed-center statement](scratch-agent-oct27-algebra-global-fixed-lag-reserve-priority-correction.md).

When x is the result of an actual original prefix U, the full word costs
include U's actual W/C/scans. These inequalities do not acquire its entry
orders for free. A following arbitrary suffix also executes on the actual
modified state; no unproved pointwise suffix improvement is implied.

## GS4. Concrete translated-generator construction, with q still missing

Let S be the retained additive semigroup including0, generated by a finite
positive list A. Suppose 2q belongs to S but q does not. The real input
holds every order in S. Execute the complete passes

    P=(q+a : a in A),                            GS4a

in any fixed order, omitting requests >=N and requests already certified
held by positive addition. There are at most |A| nonvacuous requests.
For each one, g-q=a and g+q=a+2q belong to the ORIGINAL S. Hence GS3a
pays ALL requests jointly by M_q(entry). No child input is chosen anew.

The resulting retained semigroup is exactly

    S' = S union (q+S_positive)
       = <S,q> minus {q}.                        GS4b

Proof: every positive s in S contains a generator a as a summand, so
q+s=(q+a)+(s-a) is generated after P. Conversely a sum with an even
number of translated generators belongs to S because 2q is in S; a sum
with an odd number belongs to q+S_positive. This set is closed under
addition and excludes q. Since <S,q>=S union(q+S), the second equality
follows. This is an all-integer argument, with the usual truncation for
orders beyond the finite array.

Thus actual passes acquire every additive consequence of q except the
single q-order itself. This allows q to remain deferred. It is not a
free abstract closure: every generator q+a is actually executed and its
moves, comparisons and scans are included in GS3.

Moreover 3q is now held, since 2q is positive in S. Together with retained
2q, this makes a later q-pass matching as long as these orders persist.
It then costs at most floor(N/2) moves. GS3b also bounds it by the remaining
actual reserve after any intervening complete passes: the old fixed-lag
monotonicity precludes recharge at the same q.

The absence of q is a universal-image statement, not an assertion that
every particular input still violates q. Since q is outside S', positions
0 and q can be reversed in a linear extension of its retained position
orders. Such an ordinary distinct-rank input is already fixed by S and P
but still has a q-inversion. No hidden q-sort has been assumed.

## GS5. Two explicit passes and the remaining iteration issue

For every q>=1, take S=<2q,2q+1>. The two genuine requests

    3q, 3q+1

produce exactly <q,2q+1> with q alone omitted, and their combined moves
are at most the ONE entry M_q. Their scan component is exactly
(N-3q)_+ +(N-3q-1)_+. Existing 2q and 2q+1 are paid prefix prerequisites.
All finite lengths are allowed; vacuous orders and passes are handled
without padding the input. For q=1, the two passes acquire every gap>=2
while gap1 can remain missing. They do not sort every input completely.

This construction does not automatically iterate to q/2: its required
2(q/2)=q is precisely the missing order. A claimed growing schedule must
either pay that order, choose a different admissible next center, or
prove a separate interleaving bridge. This obligation is not waived by
the semigroup identity. Nor is the current M_q known uniformly small
after a cheap original prefix. These are the next global construction
questions, alongside actual comparisons and scans.

## Reproducible checks and proof boundaries

New scratch_root_oct27_shared_defect_reserve.py independently checks
3,620 exhaustive cross-order pass cases through N7, including 39 with
N<2q. It checks the median permutation and ALL actually held gaps after
every analytical round, then the endpoint and exact move-count agreement
with ordinary insertion. A length24 long-chain example has 19 moves in
two analytical rounds and an actual M_1 decrease of98.

Another120 ordinary modules through N96 include12 nonmatching requests.
For the explicit translated pair, 9,344 semigroup memberships,16 ordinary
missing-q witnesses, and48 complete histories through N133 were checked.
Those histories execute and record the original prerequisite prefix and
a final gap1 in addition to the priced module; their costs are not hidden.
All-size claims use the proofs above, not those finite counts.

IC's previous matching-only move boundary is superseded specifically
by GS1--2. Other old restrictions remain. Registered state stays544,
no new Lean verification or final asymptotic improvement is claimed.
The unrestricted optimal-complexity goal remains ACTIVE.
