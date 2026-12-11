# Threshold restriction converts fundamental scan prices to pass counts

2026-10-28. Exact reduction within the existing fundamental-acquisition
certificate model. It does not establish a new unrestricted Shellsort
bound or assert Pratt optimal for all sizes.

Use FS1 in scratch-root-oct28-fundamental-scan-dp.md. Let p(M) be the
minimum number of nonredundant fundamental acquisitions needed to reach
gap1 from the ordinary ideal {0} union [M,infinity). Let B*(N) minimize
sum(N-g) in that same model. The model allows nonmonotone orders and
positive-combination parents; it is only a sufficient all-input upper
certificate for Shellsort.

## TH1. Restriction preserves the true chronological premises

Given an admissible length-N word w and 2<=M<=N, delete requests >=M.
A positive representation of any integer k<M cannot use a summand >=M.
Hence the acquired closures below M are exactly the restrictions of the
original closures at the corresponding checkpoints.

For any surviving g, each of 2g,3g below M still has its original
positive representation; parents >=M are now vacuous. A surviving g
cannot become redundant, because its membership below M is unchanged.
The restricted word ends in1 and is an admissible M-word. Therefore

    count_{g in w}(g<M) >= p(M).                     (TH1)

This is a statement about ONE word's acquired orders at all cutoffs,
not a sum of different inputs' move lower bounds.

Conversely any admissible M-word can be embedded in length N without
adding small requests. First acquire N-1,N-2,...,M, omitting currently
held gaps. Each such g has both parents either previously acquired or
vacuous. This establishes every order >=M. Then execute the M-word.
Its closures below M are unchanged and its formerly vacuous orders
are genuinely held. Consequently, for every N>=M,

    min_{N-words w} count(g<M) = p(M).                (TH2)

## TH2. Exact scan identity and the compatibility issue

Every occurrence of g contributes once to each cutoff M=g+1,...,N.
Thus the deterministic scan bill satisfies

    B(w)=sum_(M=2)^N count_{g in w}(g<M),

and TH1 proves the all-size lower within this certificate model

    B*(N) >= sum_(M=2)^N p(M).                       (TH3)

This is an exact finite counting identity applied to legitimate
restrictions. Equality does NOT follow from TH2: the individually
minimizing words for different M need not be restrictions of one
common N-word.

More generally let c(g) be any nonnegative nonincreasing request price,
with c(N)=0. Finite summation gives

    sum_{g in w} c(g)
      >=sum_(M=2)^N [c(M-1)-c(M)] p(M).             (TH4)

The familiar cumulative-count/Hall condition for an injection assigning
each Pratt request h to a distinct acquired request g<=h is equivalent
to count_w(g<M)>=P(M) at every threshold, where P(M) is the number of
Pratt gaps below M. Since Pratt supplies p(M)<=P(M), establishing
p(M)=P(M) for all M would prove that injection and its weighted
consequences. This equality remains UNPROVED. Equal scan optima at
finitely many sizes do not establish it.

## TH3. A reachable obstruction to the naive smooth-hole potential

Define, at N=12,

    Phi(S)=sum_{h<12, h=2^a3^b, h notin S}(12-h).

The legal prefix (8,6,7,4) produces exactly

    S intersect[0,12)={0,4,6,7,8,10,11}.

Each acquisition has true held or vacuous double/triple parents.
Next g=2 is eligible because4 and6 are held. Its new closure adds
2,9, so the potential drops

    (12-2)+(12-9)=13,

whereas the actual scan price of this request is 12-2=10.
The legal completed word is (8,6,7,4,2,3,1).

Therefore the proposed pointwise inequality
Phi(S)-Phi(S+g)<=N-g is FALSE even on an actually reachable state.
The preceding rough request7 makes9 available via2+7. A successful
potential or matching argument must retain the cost of that earlier
acquisition instead of counting smooth holes alone.

This counter does not disprove TH3, the conjecture p(M)=P(M), or a
more elaborate amortized charge. It identifies the missing credit
in this specific attempted proof.

## TH4. Executed finite calibration

verify_root_oct28_fundamental_thresholds.py independently optimizes
pass count (not scan cost) for EVERY M=2,...,30. All 29 optima equal
P(M), with the same state/time limits as the scan probe. It checks
435 exact restrictions, 29 high-prefix embeddings and the explicit
TH3 potential counter. The JSON records every recovered word and
state count.

The full-size assertions in TH1--4 follow from positivity of summands
and finite summation. The all-size pass-count conjecture is not inferred
from the 29 entries; N=32 remains outside the completed exact search.
All comparisons and scans in prospective constructions still require
FS2 or another actual-cost argument. Main goal remains ACTIVE/OPEN.

