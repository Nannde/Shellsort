# Wide numeric pools remove the B-fold overlap and boundary-event bills

2026-10-19. Live root continuation toward the TG whole-word MOVE bound.
The probability, displacement, and capacity statements below are proved.
The local thin-service inequality LP4 is explicitly UNPROVED. No improved
Shellsort asymptotic order, deterministic word selection, comparison
bound, Lean verification, or registration is being asserted.

## LP1. One actual complete-insertion history, one independent grid

Fix an ordinary rank permutation of length N, with numeric ranks 0..N-1.
Consider any actual microhistory of inverted transpositions whose
physical lengths g are all at least H>=1. This includes the entire TG
band [H,BH) and its real matching compilation. Suppose the ENTRY has
|x_i-i|<=C-1, as guaranteed by an actual tail C=BH. Set

    Q=sum_i(x_i-i)^2 <=N(C-1)^2.

An inverted transposition exchanging A>B at i<j, g=j-i, decreases Q
by exactly 2g(A-B). It also cannot increase max_i |x_i-i|: both new
displacements B-i and A-j lie between the old displacements B-j and
A-i. Thus the hard displacement bound holds even inside a literal
complete insertion pass, without assuming preservation of every old
gap at every microcheckpoint.

Choose an integer width D>=1 and offset a uniformly in {0,...,D-1},
independently of the entire already specified actual history. Partition
the rank line into intervals I_k=[a+kD,a+(k+1)D), intersected with
{0,...,N-1}. Let X_a count ALL actual swaps whose two ranks are in
different intervals, not merely the swaps counted as thin.

Two integer ranks at distance delta are separated with probability
min(1,delta/D). Energy telescoping on this SAME history gives

    E_a X_a <=sum_actual_swaps delta/D
            <=Q_entry/(2HD)
            <=N(C-1)^2/(2HD).                          LP1

There is no law of uniform inputs, no change in the algorithm, and no
separate maximization of different grid cells. The random grid is a
proof device applied to one actual input and word.

## LP2. All resident keys have a genuinely fixed physical pool

For a numeric cell I define its physical pool P_I as all original
physical sites within distance C-1 of a numeric rank in I. Intersect
with {0,...,N-1}. The displacement bound proves that every key of I
stays in P_I throughout the ENTIRE history. This pool is fixed before
the history and is not the changing set of occupied sites.

Conversely, any physical site whose distance from both boundaries of
I is at least C is always occupied by a key of I. Boundary strips may
contain other keys, and their real actions must be retained. The
existence of a fixed pool does NOT justify deleting those actions or
freezing the physical locations of the I-keys.

For a fixed physical site i, its number of pools is at most the number
of grid cells meeting the rank interval [i-(C-1),i+(C-1)]. Averaging the
offset gives exactly 1+2(C-1)/D for the untruncated infinite grid;
discarding empty original rank cells only reduces it. Hence

    E_a sum_I |P_I| <=N[1+2(C-1)/D].                   LP2

For D>=2C each site is in at most three pools, a deterministic bound.
Thus the apparent B-fold pool-capacity loss from width-H numeric cells
is avoidable by using D much larger than C. This does not yet prove
any per-pool service estimate.

## LP3. A parameter choice that pays even logarithmic boundary recourse

Put ell=max(1,log(2H)), C=BH, and choose

    D=ceil(B^2 H ell),

enlarging to at least 2C if desired. LP1--LP2 then imply

    E_a X_a <=N/(2ell),
    E_a sum_I |P_I| <=N[1+2/(B ell)].                 LP3

The inequalities remain valid if D>N; the grid may have only one or
two nonempty rank cells, and the external-event bound becomes small.
They do not rely on an asymptotic assumption N much larger than D.

## LP4. The exact remaining sufficient local statement

For the actual nonexceptional Gray matching passes, let U_H be the
number of successes with numeric span <H. It is enough to prove,
for every such resident cell in the SAME real history, a bound of
the following form with absolute constants A,K:

    thin internal successes of I
       <= A |P_I| log(2H)
          +K log(2H) * (# actual swaps with exactly one key in I). LP4

LP4 is OPEN. It is not implied by a fixed physical pool, Hall-birth
monotonicity on fixed roles, or the all-unit GU theorem. In particular
the roles of a key can change, boundary strips contain real background
keys, and internal non-thin swaps can regenerate thin configurations.
Any proof must account for those actual updates. An alternative local
statement charging a DIFFERENT globally paid quantity would also work,
but that quantity must be proved paid on this history.

If LP4 were proved, summing over cells counts each cross-cell swap at
most twice on its right side. Every thin swap is either an internal
one or one of X_a. Consequently LP1--LP3 would give

    U_H <= A log(2H) sum_I |P_I|
                        +(2K log(2H)+1)X_a,
    U_H <= O(N log(2H)) after averaging the proof offset. LP5

U_H itself does not depend on the proof offset, so this averaging is
valid without choosing a gap schedule from the realized input. LP5
would close precisely the unpaid thin term in TG7. With the existing
input-independent growing B(N) construction, it would yield genuine
whole-word O(N log^2 N/loglog N) moves. Scans of that word remain large;
no comparison improvement would follow automatically.

The purpose of LP1--LP3 is to isolate the genuinely mathematical
obstruction: wide, high-density resident pools and a paid logarithmic
cross-cell recourse budget. They remove two extraneous losses, but do
not disguise the still-unproved local dynamic service as a theorem.

## LP6. Weaker local goals still suffice; LP4 is not a task restriction

LP4 is stronger than necessary. It is permissible to have a further
per-pool startup A(B)|P_I| for any fixed polynomial A(B), or to charge
each already-paid thick/exceptional internal action a polylogarithmic
function of B. These must be real pathwise or expectation inequalities,
not omitted production terms. If a proved bound gives, for example,

    U_H <= O(N log(2H)) +N A(B),

then the real TG7 total is

    W <= O(N log^2 N/log B)
             +O(N[A(B)+B^2+log^2 B] log N/log B).

Choosing an input-independent B(N) tending to infinity sufficiently
slowly, rounded down to a power of two, makes the second term little-o
of N log^2 N while log B tends to infinity. For a fixed polynomial
A(B)=O(B^s), a small fixed positive power B=(log N)^epsilon with
epsilon<1/max(s,2) suffices. This would still be a genuine whole-word
MOVE improvement, even if its gain is slower than the illustrative
single-loglog choice. Comparisons/scans would remain separate.

Likewise each band has at most O(NB^2) actions of numeric span at least
H/2, by LP1's energy identity before division by D. Paying a
polylog(B) recourse per such event is harmless after a sufficiently
slow B choice. Paying log H per such event generally destroys the
intended gain. The main open issue can therefore be approached with
this relaxed ledger rather than insisting on zero regeneration debt.

Fresh exact-offset validation completed 40 actual TG histories, 2,436
successful microexchanges and 3,968 analysis offsets. It checked the
hard displacement bound after EVERY exchange, the exact average
cross-cell bound and total fixed-pool capacity. This validates LP1--LP3
only; no run of an old verifier or proof of LP4 was involved.
