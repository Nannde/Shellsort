# A strict paired law with pointwise mean control and fixed-divisor L-infinity control

2026-10-28. Positive modification of the existing SN construction. It
removes the retained-divisor event from the preceding risk note without
losing the all-input WORD mean bound or fixed-word uniform-INPUT mean
bound. It additionally gives a deterministic bound on every Fix(d)
source. It does not settle unrestricted deterministic worst-case growth.

## PN1. Explicit all-N word law, before the input

Keep K=2^16,H=2^272,A=2^100,B0=2^86,delta0=1/2048 from SN. For N1 use
the empty word. Otherwise start h=floor((N-1)/2). While h>=H:

1. Choose uniform odd q in [h,h+floor(h/K)).
2. Execute the two complete passes q, then q-2.
3. Replace h by floor(K*h/(K+1))-2.

Append the actual gap1. All q choices are independent and can be drawn
before any input is supplied. The companion is not an extra random
choice. The executable generator uses exactly these production constants.

Let beta=K/(K+1), alpha=1-2/K. Since h>=H>=3K,

    alpha*h <= h_next <= beta*h.

For u=floor(beta*h), the old integer interval inequality is
u+floor(u/K)<=h. With h_next=u-2 this gives

    h_next+floor(h_next/K)<=h-2.

Every next sampled gap is STRICTLY below that half-open upper endpoint,
whereas the current companion is at least h-2. Hence the ENTIRE word is
strictly decreasing, including companions and final1. Gaps are positive,
below N, and the number L of pairs obeys L<=2^17 bitlength(N).

Each pair consists of odd numbers differing2, so gcd(q,q-2)=1. No
integer d>1 divides both. This excludes the event that every high gap
shares ANY fixed divisor, not only divisor3.

## PN2. The old drift remains valid after the whole paid pair

At an actual pair entry x, the first q has EXACTLY the SN narrow law.
Ordinary energy Q=sum_i(x_i-i)^2 is nonincreasing under the companion.
Thus the old all-size theorem yields

    E_q Q(F_(q-2) F_q x)
       <= E_q Q(F_q x)
       <= (1-delta0)Q(x)+B0 N h².                   (PN1)

This holds pointwise for every real current state. Its original binary
proof counts all divisor atoms on the same threshold inputs; no new
assumption about rank independence or a uniform current law is added.
The companion is executed and paid rather than used as a free order.

The same rational inequality 1-delta0+B0/A<=alpha² proves at every
actual pair checkpoint, including exit,

    E_WORD Q(x_j)<=A N h_j².                        (PN2)

For the first pass W_q<=2sqrt(NQ_entry)/h. For the companion, q-2>=h/2
and Q_after_first<=Q_entry, so W_(q-2)<=4sqrt(NQ_entry)/h. Each pair
therefore has expected moves<=6sqrt(A)N, expected comparisons at most
that plus2N, and exactly paid scans at most2N. Its expected TOTAL is
at most2^54 N. The final gap1 is paid from the REAL exit energy in PN2,
exactly as in SN. The no-pair base N<=2H is also paid by ordinary insertion.
One safe all-N statement is

    sup_x E_WORD TOTAL(w,x)<=2^329 N bitlength(N).    (PN3)

There are Theta(log N) pairs asymptotically, each of whose gaps is below
2N/3. Thus all supported words pay Theta(NlogN) scans. Choosing the
lexicographically first exact uniform-INPUT mean minimizer over this
finite support produces a computable fixed strictly decreasing word
family with mean TOTAL Theta(NlogN), as before. This offline selection
is a finite mathematical algorithm, not an efficient synthesis claim
or an implementation in the supplied generator.

## PN3. All original Fix(d) sources have a deterministic bound on every sample

Fix ANY positive integer d, even or odd and allowed to grow with N. If
the ORIGINAL permutation is d-sorted, it stays d-sorted under every real
complete pass. After a pair q,q-2 it also retains both new orders.

Consider the directed residue graph modulo d with steps q and q-2.
Since gcd(d,q,q-2)=1 it reaches every residue from0. A shortest path has
at most d-1 edges; its nonnegative integer sum is at most(d-1)q. Thus
every positive integer distance

    t >= (d-1)q

is a nonnegative combination of d,q,q-2: take the representative for
t mod d and add copies of d. Each positive intermediate position lies
between its finite-array endpoints, so the resulting order implication
is valid in ordinary finite arrays, with no cyclic padding assumption.

Consequently every inverted pair after that pair has physical span
less than(d-1)q. Every key displacement is bounded by the same quantity,
and, using q<2h, a safe bound is

    Q_after_pair <= 4 d² N h².                      (PN4)

For d1 the input is already sorted; PN4 remains a valid loose bound.
No need to select a different q for different d or ranks arises: every
sampled pair satisfies this statement for every applicable d at once.

At the NEXT pair entry h', h' >=alpha*h>h/2. Hence PN4 gives
Q_entry<=16d² N(h')². The same paid-pass inequalities as PN2 now hold
DETERMINISTICALLY: moves are at most8dN for its first pass and16dN for
its companion. Including both comparisons and scans gives at most64dN
TOTAL per pair. For the FIRST pair, Q_initial<=9Nh0² yields an even
smaller bound, without pretending a previous pair was executed.

At exit, the last pair temperature is below2H because
floor(beta*h_last)-2<H. PN4 therefore bounds the real final1 TOTAL by
18dNH. The no-pair base costs at most3HN, also within the bound. Thus
for EVERY supported word and EVERY originally d-sorted input,

    TOTAL(w,x)<=2^279 d N bitlength(N).              (PN5)

This is an L-infinity bound over WORD randomness, not just a mean.
In particular the previous explicit3-sorted inputs now have O(NlogN)
TOTAL on EVERY supported word and hence at every moment order. The
old persistent-divisor risk lower cannot be applied to this new law.

The basic retained-order/conductor method has earlier source-class uses,
including the mixed-router fixed-Pratt-d note. PN5 applies uniformly to
EVERY integer d and to this new sparse strict law, while PN3 simultaneously
retains the arbitrary-input mean guarantee. No priority claim is made.

## PN4. Scope of the positive repair

The generator is input-independent and applies to every N; arbitrary
original inputs receive PN3 in WORD expectation. The selected fixed
family receives the uniform original-INPUT mean conclusion. Every support
word, and therefore the selected one, also receives PN5 on each Fix(d).

For general inputs, d-sortedness is NOT supplied for free. If a prefix
must acquire it, that prefix's actual cost must be added. Choosing d=N
is vacuous and leaves a large bound; fixing d does not cover all originals.
Thus PN5 does not imply unrestricted deterministic O(NlogN), and does
not bypass the existing comparison lower bound. Growing d, joint rank
and residue constraints, nondivisor histories and paid acquisition remain
essential in the main task.

This construction removes the specific common-divisor event and gives
the displayed genuine source-class upper, without proving high WORD
moments on all inputs. The next obligation is to control those remaining
inputs or prove a matching all-word lower, not to reapply DR under a
conditional probability hypothesis that the new paired law violates.

## PN5. Independent checks

`scratch_root_oct28_paired_narrow_schedule.py` generates the actual
production law. The independent verifier checks2496 residue path
certificates,96 ordinary originals retaining eight different d orders,
432 actual pair blocks and960 complete passes. It checks displacement,
energy, preserved orders, paid per-pair bounds and real final sorting.

It also generates three complete production words at N=3*2^272,
3*2^276 and3*2^280, totaling624837 pairs, checking strict descent,
coprimality, legal gaps, exact cooling and scan bills. The largest has
779971 passes. These checks generate schedules only, not giant arrays.
The smaller literal histories calibrate structural identities; their
toy thresholds are NOT used to assert the production SN drift.

All checks pass. The all-size mean theorem uses the existing SN drift
plus PN1--3; the deterministic source bound is PN4--5. Neither finite
audit is presented as proof of the unrestricted main goal, which stays
active and unresolved.
