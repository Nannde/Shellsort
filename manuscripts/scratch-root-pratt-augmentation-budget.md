# A paid whole-word upper for sparse augmentations of descending Pratt

This is a constructive robustness bound for the standard complete-insertion
model, using the OLD smooth-tail conductor certificate PC1. It is not a new
optimal Shellsort bound. It provides a safe class of nonmatching extra
passes without assuming that inserting passes decreases later move costs.

## Explicit word and actual inherited orders

For N>=2 let G_N={2^a3^b<N}. Choose any fixed set E_N of additional integer
gaps in[1,N), disjoint from G_N, before seeing the input. Execute
G_N union E_N in decreasing numerical order. Gap1 is present and every
input is sorted. N<=1 uses the empty word.

Every core Pratt gap g still has its 2g and3g orders acquired earlier or
vacuous. Complete extra passes preserve those orders. Thus each core pass
is matching on every actual input and its actual TOTAL is at most3(N-g).
No claim is made that an extra pass itself is matching.

## Exact finite extra-pass bound

At an extra gap g put t=g+1 and K=ceil(log_2 t). Let Q=2^K and

    h_j=2^j 3^ceil(log_3(t/2^j)),  0<=j<K,
    C_t=sum_j h_j-Q+1.

All h_j and Q are smooth and at least t. They are therefore genuinely held
at this checkpoint or vacuous at N. Their 2-adic valuations are distinct.
The 2^K subset sums of the h_j have distinct residues modulo Q, as their
smallest differing valuation cannot cancel. Each residue has a representative
at most sum_j h_j. Every integer n>=C_t is this representative plus a
NONNEGATIVE multiple of Q: otherwise the representative would exceed n by
at least Q and hence exceed the sum of all h_j. Consequently all physical
distances at least C_t are held, with

    0<C_t<3tK.

This is precisely the old PC1 conductor argument, explicitly credited.
It applies to the actual prefix; no auxiliary sort is being granted free.

Put

    L_g=min(floor((C_t-1)/g), floor((N-1)/g)).

An inversion within a g-runner can only have distance kg with1<=k<=L_g.
There are N-kg physical pairs at each such distance. Since complete
insertion's moves equal its entry runner inversions, its genuine fee obeys

    W_g<= U_g:=N L_g-g L_g(L_g+1)/2.

The generic literal C_g<=W_g+(N-g) then pays TOTAL_g<=2U_g+2(N-g).
This estimate is applied to the current array on the same original-input
history. Earlier extra passes may change its state, but cannot invalidate
the held core orders just used.

## Whole-word guarantee and its useful parameter regime

Summing these valid bounds on one history gives, for EVERY original input,

    TOTAL <=3 sum_(g in G_N)(N-g)
             +2 sum_(g in E_N)[N-g+U_g].             (PA1)

In particular L_g<3(g+1)K/g<=6K, so

    TOTAL <=3 B_core+2 B_extra
                  +12N sum_(g in E_N)ceil(log_2(g+1)). (PA2)

Thus any prescribed extra-gap family satisfying

    sum_(g in E_N)ceil(log_2(g+1))=O(log^2 N)

has an ALL-N, ALL-input O(N log^2 N) TOTAL bound. An arbitrary choice of
O(log N) extra gaps is one simple sufficient condition. All comparisons and
scans, including those of inert extra passes, are counted. The construction
is just the decreasing union, so no input-dependent schedule selector is
needed. Fixed constants in the budget give uniform asymptotic constants.

The retained Pratt scans already give Omega(N log^2 N) comparisons/TOTAL
on every input. Hence this class retains Theta(N log^2 N) order, without
claiming a matching successful-move lower. It cannot achieve a better main
comparison optimum while retaining the full Pratt core.

## Research interpretation and evidence

The initial attempt was to derive a smaller global endpoint-energy budget.
That attempt did NOT close. PA1 instead supplies a fully paid fallback for
this stated augmentation class. It does not prove cost monotonicity under
insertion, a constant-factor reordering theorem for all sparse matching
supports, or a bound for arbitrary gap placement. A future improved
construction must also remove enough core scans and pay for the resulting
lost order premises; PA1 alone does not accomplish this.

Run python verify_root_pratt_augmentation_budget.py. Independent arithmetic
checks verify255 subset-sum/conductor certificates, and literal insertion
checks11792 original histories and66968 complete passes, including extra
passes with multiple moves per insertion. The tests check core matching,
each extra's cap and actual cost, the complete PA1 bill and final sorting.
The JSON records PASS. No finite experiment establishes the asymptotic
result; that result follows from the all-N construction and inequalities.

Source reused: scratch-root-oct26-priority-core-reduction.md, PC1.
Main fixed-word optimal asymptotics remain OPEN; no ledger number is added
for this baseline-preserving construction.
