# A conditional fixed-word law excluding the long common-anchor resonance

2026-10-28. Positive repair of the PN support. The input-independent
filter has a uniform small rejection probability, so the existing
pointwise drift and complete average-execution payments survive. The
specific RP bad prefix is absent. No improved deterministic all-input
worst-case order is proved, and the main objective stays active.

## GF1. Explicit rule and all-N definition

Use K=2^16 and the larger fixed cutoff H_f=2^480. Keep the PN calendar
h0=floor((N-1)/2), h_next=floor(K*h/(K+1))-2. For N1 use the empty word.
At each h>=H_f, let J(h) be the odd integers in[h,h+floor(h/K)). If there
is no previous anchor, select uniform q in J(h). Otherwise let p be the
previous anchor and select uniform q among

    J_good(h,p)={q in J(h): gcd(p,q)^3<=h}.            (GF1)

Execute q,q-2 and continue. Finally execute the actual gap1. All choices
depend only on N and earlier random gap choices, never on sorting input
or array contents. The whole word may be sampled before the input.
The law is conditional rather than a product of independent anchors.

PN's strict-descent and finite-calendar proof is unchanged: all future
bands are below the current companion, all gaps are legal, and there
are at most2^17 bitlength(N) pairs. Each pair still has gcd1. The only
new feasibility question is whether the allowed subset is nonempty;
GF2--3 prove a uniform quantitative answer.

The supplied generator uses rejection sampling from the original uniform
odd band and tests gcd(p,q)^3<=h with exact integers. No cube-root rounding
is needed, and no arbitrary timeout is interpreted as a sampled word.

## GF2. A self-contained divisor-count estimate

For any positive integer z, its divisor count satisfies

    tau(z)<=2^24 z^(1/4).                            (GF2)

Write z as a product of prime powers. For primes ell>=17 and exponents
a>=0, a+1<=2^a<=ell^(a/4). Thus only ell in{2,3,5,7,11,13} can contribute
a factor above1 to tau(z)/z^(1/4). For each of those primes,

    (a+1)ell^(-a/4)
       <=sum_(b>=0)(b+1)ell^(-b/4)
       =(1-ell^(-1/4))^(-2).

Rational upper bounds for ell^(-1/4), in that order, are
6/7,4/5,7/10,5/8,3/5,3/5. Each is verified by taking fourth powers.
The product of the resulting six factors is less than2^24. This proves
GF2 for every integer, without an asymptotic divisor estimate or an
unproved restriction on the factorization of an actual anchor.

## GF3. Only a small fraction of the real band is removed

Let p be a genuinely previous anchor at the current h. PN's calendar
gives p<4h. If gcd(p,q)^3>h, some divisor d of p with d>h^(1/3) divides q.
All d here are odd. In the ordered odd candidate list, divisibility by d
has period d. With M=|J(h)|>=h/(4K), a union bound gives

    epsilon(h,p):=|J(h) minus J_good(h,p)|/M
       <=tau(p)[h^(-1/3)+4K/h]
       <=2^25 h^(-1/12)+2^43 h^(-3/4).              (GF3)

This counts the union from the same previous integer p and the same
finite band; it does not assume divisibility events independent. At
h>=H_f=2^480,

    epsilon(h,p)<=2^(-15)+2^(-317)<2^(-14)=epsilon0. (GF4)

In particular J_good is nonempty at EVERY reachable production state,
and the expected number of rejection draws is at most1/(1-epsilon0)<2.
This is a uniform guarantee on all previous histories, not merely a
measured rejection rate on generated samples.

## GF4. Conditional drift for the SAME actual array and complete cost

Let x be any genuine pair-entry array, condition on the full earlier
word history, and therefore fix its previous anchor p. The old SN bound
for the UNFILTERED q and monotonicity of the companion give

    E_full Q(F_(q-2) F_q x)<=(1-delta0)Q(x)+B0 N h²,
    delta0=1/2048, B0=2^86.

All energies are nonnegative. Restricting a uniform average to a subset
of relative size at least1-epsilon0 therefore gives

    E_good Q_after_pair
       <=[(1-delta0)Q(x)+B0 N h²]/(1-epsilon0)
       <=(1-delta_f)Q(x)+B_f N h²,
    delta_f=1/4096, B_f=2^87.                       (GF5)

There is no assumed independence between current x and p. Once the
earlier history is fixed, GF5 is pointwise for this very x. Future
conditional anchor sampling is independent of the original input.

Keep A=2^100, alpha=1-2/K. Exact rational arithmetic gives

    1-delta_f+B_f/A=1-2^(-13)<=alpha².

The real checkpoint invariant E Q(x_j)<=A N h_j² follows exactly as in
PN, including the exit checkpoint. The first pass has expected moves
at most2sqrt(A)N; the companion has at most4sqrt(A)N because its gap is
at least h/2 and its entry energy cannot exceed the first entry energy.
Both passes' comparisons and scans are paid. The actual final1 is paid
from the exit energy with h_exit<H_f. If the high phase is empty, N<=2H_f
and ordinary insertion pays the entire base case.

Thus one safe all-N statement is

    sup_x E_WORD TOTAL(w,x)<=2^538 N bitlength(N).    (GF6)

All support words have Theta(NlogN) scans as N tends to infinity.
Taking the lexicographically first exact uniform-INPUT mean minimizer
over this finite conditional support gives a fixed strictly decreasing
family with mean TOTAL Theta(NlogN). The support and its rational
probabilities are computable before input. Efficient offline synthesis
is NOT claimed or implemented by the sampling generator.

The structural PN and PW arguments do not require independence of anchors
or a full band support. Replacing their cutoff by H_f, they also give
EVERY word in this new support the bounds

    TOTAL(w,x)<=2^487 d N bitlength(N), x originally d-sorted,
    TOTAL(w,x)<=2^966 N^(3/2),          arbitrary x.  (GF7)

These deterministic bounds include all acquired passes and actual final
cleanup. The latter is still weaker than the existing Pratt upper.

## GF5. The previous resonant event is now impossible, without a claim about all sources

The RP event used a growing odd D, target h_t<=32KD, and consecutive
anchors p,c both divisible by D. At that target GF1 would require

    D³<=gcd(p,c)³<=h_t<=32KD.

For D²>32K this is impossible. In particular the RP scale
D asymptotic to sqrt(N/(1024K)) is excluded for all sufficiently large
N for which that target exists in the new calendar. The probability of
THAT event is exactly zero, not just bounded by a smaller probability.

The old assertion max_support max_input TOTAL=Theta(N^(3/2)) was proved
for the UNFILTERED PN support. It must NOT be copied to this new law:
its lower used an event now absent. The O(N^(3/2)) upper survives; a
matching lower for the filtered support has not been established here.

Conversely, excluding this event is not a proof of an improved upper.
Inputs may have nonlinear residue profiles, no fixed sorted modulus, or
costly histories whose anchors do not have a large common divisor.
GF1 controls only one concrete obstruction. No all-input high WORD
moment or improved deterministic minimax result follows from it alone.

## GF6. Implementation and audit

`scratch_root_oct28_gcd_filtered_pairs.py` implements the production
conditional law, including ordinary final1 and the exact rejection test.
The verifier checks the six rational divisor constants and all contraction
absorptions;414 full finite candidate sets check union counting and
conditional averaging. Those small sets do not stand in for the large
production cutoff in GF4.

A separate ACTUAL production two-block history is set up with a legal
previous anchor p=(K+3)D and a legal proposed next q=(K+1)D, D=H_f+1.
They have gcd D and violate the filter. A scripted random source verifies
that this candidate is rejected and the next admissible candidate is
returned after exactly two draws. This exercises the rejection branch,
which is too rare to expect in a few ordinary production samples.

Three complete production schedules at N=3*2^480,3*2^484,3*2^488 contain
624837 pairs in total. Every pair checks legal endpoints, strict descent,
the gcd predicate, exact integer cooling and paid scans; full word hashes
include final1. All checks pass. These are schedule/count checks, not
executions of astronomical arrays. The arbitrary-input cost theorem is
GF5--7 using the existing all-size drift and structural proofs.

The active unrestricted worst-case objective remains unresolved. This
is a concrete stronger input-independent construction with preserved
mean guarantees and a proved exclusion of a real bad-prefix family.
