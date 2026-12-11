# One common atom source gives an all-schedule Omega(N log N) moves lower

This note promotes the completed closed-atom calculation in section187 to
the primary objective's explicit quantifiers. It is a genuine successful-
move lower for standard complete insertion, independent of comparisons,
failed terminals, scan bills, monotonicity, pass count, order and repeats.
It does not provide the matching deterministic upper; the known Pratt upper
remains O(N log^2 N). No novelty or external-priority claim is made.

## UL1. The same ordinary input for every schedule

Let H=floor(N/2), and on the first2H sites take

    A_H=(1,3,...,2H-1,0,2,...,2H-2),

followed, when N>2H, by the increasing identity padding2H,...,N-1.
The padding has a higher rank interval, so it creates no cross-block
inversions and is inert in every gap pass. Every schedule that sorts all
inputs must contain gap1: without it, the input with only positions0 and1
exchanged is fixed by every gap>=2. We therefore analyze an arbitrary legal
fixed word Q containing1, including arbitrary order, repetitions and any
number of passes, on this ONE A_H input.

The atom A_h has inversion potential h(h+1)/2. For a direct complete q-pass,
write h=aq+eta, 0<=eta<q. Its exact output is

    (A_eta + B_(q-eta)) repeated a times, then A_eta,

with B_s a singleton + shifted A_(s-1) + singleton, and its exact moves are

    W_q(A_h)=q a(a+1)/2.                          (UL1)

All equal-rank blocks in the displayed direct sum have consecutive global
rank intervals, so costs add exactly across atoms. After the pass every
nonempty child has half-size <q; all later requests >=q are inert on that
actual state. Thus the full arbitrary history reduces to the strict
running-minimum record sequence of its requested gaps.

## UL2. Record-jump lower and entropy lower

For record gaps H+1=q_0>q_1>...>q_R=1 let

    b=max_j(q_(j-1)-q_j).

The exact fragmentation formula gives, on the same A_H history,

    W_Q(A_H)>=H(H+1)/(2(2b-1)).                    (UL2)

This handles schedules whose useful record gaps descend slowly. To handle
large jumps, assign each atom of physical size2h the potential

    Phi(2h)=2h ln(2h),

and sum it over all current atoms. A q-pass splits an atom into at most
4a+1 nonempty children, preserves total physical mass, and its exact moves
are q a(a+1)/2. Entropy concavity and h<(a+1)q yield the pointwise actual
pass payment

    0 <= Delta Phi <= 4 ln(5) W_q.                 (UL3)

The initial potential is 2H ln(2H); after gap1 every atom is a singleton,
so the final potential is0. Summing UL3 over the ONE actual history gives

    W_Q(A_H)>=H ln(2H)/(2 ln5).                    (UL4)

With H=floor(N/2), every legal fixed schedule satisfies

    max_x W_Q(x)>=c N log N                       (UL5)

for an absolute c>0 and all sufficiently large N. The input is independent
of Q; no max/expectation exchange or incompatible per-stage witness is used.

## UL3. Matching source-specific upper and randomized consequence

For this same source, a halving schedule choosing q=ceil(M/2) for the
current largest atom half-size M costs at most3H/2 per round and finishes in
ceil(log2(H+1)) rounds. Thus A_H itself has an O(NlogN) schedule-specific
upper, while UL4 is a universal lower for every schedule. This does not
control the same schedule on arbitrary inputs.

Combining UL5 with the audited random-word upper

    sup_x E_word TOTAL(word,x)=O(NlogN)

gives a tight Theta(NlogN) randomized minimax order for W, C and TOTAL when
the schedule is sampled before the input. The fixed-word deterministic
worst-case problem still has the comparison bracket

    Omega(N(logN/loglogN)^2) <= C*_opt <= O(Nlog^2N),

and the move bracket

    Omega(NlogN) <= W*_opt <= O(Nlog^2N).

The upper endpoints are not asserted optimal. In particular, UL4 does not
show every fixed schedule has NlogN moves on its worst input; it supplies
one common hard input for all schedules.

## UL4. Independent rerun of the atom and record audits

The three independent scripts were rerun without importing a frozen result:

* `verify_agent_atom_record_fragmentation_61.py`: 820 exact active atom
  transitions, 46,344 successful events, 92 arbitrary full words, 115
  bounded record words and 7 exact dyadic sources;
* `verify_agent_dense_record_entropy_61.py`: 465 local entropy transitions,
  7 actual descending-Pratt words, 2,666 successful events and 39 record
  potential checks;
* `verify_agent_record_run_extraction_61.py`: 5,456 closed states, 11,690
  inert intervening passes, 1,396 complete words and 43,792 certified
  prefix events.

All returned `all_checks_passed: true`. The all-N conclusion is the analytic
fragmentation and entropy proof UL1--UL4; finite runs check exact insertion
accounting and the closed atom model. The primary goal remains ACTIVE because
the deterministic upper and matching comparison/move order are unresolved.
