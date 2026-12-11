# Joint inversion discounts survive a fully paid sorting prefix

2026-10-28. A whole-word separation between actual TOTAL and the bare
weighted-ray certificate, for an explicit all-size fixed schedule family.
This is a method boundary and a fully priced construction, NOT an improved
Shellsort upper bound. Its actual complexity is much worse than Pratt's.

Reused inputs: Report74's small-bias residue set, simultaneous height
Lipschitz/Poincare argument, and Apéry genus lower; the elementary
footrule-to-inversions bound in `scratch-soft-rank-footrule-halvers.md`.
The new connection below pays the complete acquisition prefix, bounds its
conductor, and retains the discount after all comparisons and scans are
included. No claim of literature priority or Lean verification is made.

## JD1. The retained expander family

For a sufficiently large odd prime m, put d=ceil(16 ln m). As in Report74,
take the lexicographically first d-subset B of {1,...,(m-1)/2} satisfying

    (1/d) sum_(a in B) sin²(pi*r*a/m) >= 1/4
       for every r=1,...,m-1.                            (JD1)

Report74 proves existence by sampling without replacement: each mean is
at least1/2, its bad probability is <=exp(-d/8), and the union probability
is <1. The size restriction d<=(m-1)/2 holds for all sufficiently large m.
Selection is deterministic and independent of the sorting input.

Define P={m} union {m+a:a in B} union {2m-a:a in B}; p=|P|=1+2d.
Let S=<P>, with genus G and conductor c. Report74 proves, for every
finite N and EVERY S-held ranked array x,

    Footrule(x)<3Nm.                                    (JD2)

This uses all rank-threshold ideals of the same actual array, not
independently selected incompatible threshold arrays. Each residue-height
vector has differences <=2 on the selected Cayley edges; JD1 gives L2
variance <=4m and L1 variation <=2m. Summing threshold dirtiness gives JD2.

It also proves, with

    R=floor( ln(m/2)/ln(2d+1) ),

that G>=mR/2 and R=Omega(ln m/ln ln m). One direct derivation: a degree2d
residue graph has at most(2d+1)^R<=m/2 residues at distance<=R. A positive
representation of an Apéry representative w_r requires at least that
many nonzero-residue generators, each>=m. Thus floor(w_r/m)>=dist(0,r);
the Apéry genus identity sums these floors.

## JD2. A logarithmic conductor bound from the SAME retained set

Let A be the normalized adjacency matrix of the undirected graph with
steps +/-B. Its nonconstant eigenvalues satisfy

    lambda_r=(1/d)sum_a cos(2*pi*r*a/m)
            =1-(2/d)sum_a sin²(pi*r*a/m)<=1/2,

and all eigenvalues are>=-1. The lazy matrix L=(I+A)/2 therefore has
every nonconstant eigenvalue in[0,3/4]. Choose t as the smallest integer
with (3/4)^t<1/(2m); equivalently 2m*3^t<4^t.
The spectral expansion gives

    L^t(0,r)>=1/m-(3/4)^t>0

for every residue r. Hence r is a sum of at most t selected signed steps.
Realize +a by the ACTUAL positive generator m+a, and -a by 2m-a;
discard lazy stays. Each representative costs less than2mt, and adding
copies of the genuinely held m reaches every larger integer of its residue.
The Apéry conductor formula consequently gives

    c <= 2mt = O(m ln m).                               (JD3)

This uses no unacquired residue generator and no zero-cost physical pass.
The lazy walk is an existence proof for positive semigroup representations,
not randomized execution of the sorting word.

## JD3. An explicit fixed schedule for every sufficiently large N

Let m=m(N) be the least prime >=ceil(sqrt(N ln N)). Bertrand's elementary
prime-interval theorem gives m=Theta(sqrt(N ln N)). Form P above and
execute its gaps once, for definiteness in descending numeric order,
then execute gap1. For the finitely many N where the size/fit conditions
fail, define the schedule to be just gap1; N=1 uses the empty word.
The conditions are explicitly testable: d<=(m-1)/2, 2m<N, and 4mt<=N.
They all hold eventually, since m ln m=o(N).

For complete constructive selection, JD1 is a finite comparison of
algebraic real numbers: cos(2*pi*r*a/m) lies in a cyclotomic field.
Exact algebraic comparison can decide the non-strict threshold, so the
lexicographic definition is computable even in an equality case. No
efficient schedule-precomputation claim is needed or made here.

Every prefix pass has g>=m. If a g-runner has length ell, its successful
moves are at most ell(ell-1)/2 and ell-1<=N/g. Summing runners gives

    W_g <= N²/(2g) <= N²/(2m).

Its actual key comparisons are <=W_g+(N-g), with scans exactly N-g.
Therefore the ENTIRE acquired prefix has

    TOTAL_prefix <= p*(N²/m+2N).                        (JD4)

This deliberately coarse upper is valid on every original input, without
assuming the intermediate states are favorable. All p scans are paid.

The resulting actual array holds every gap in P by preservation, so JD2
applies at this actual checkpoint. The elementary charging argument gives
Inv(x)<=4Footrule(x): for an inverted pair i<j with values a>b,
j-i<|i-a|+|j-b|; charge it to an endpoint with larger displacement delta,
which has at most4delta possible charged partners. Thus the final1-pass has

    W_1<12Nm, C_1<=W_1+N-1, scans_1=N-1.

Together,

    worst TOTAL <= p*(N²/m+2N)+24Nm+2N=O(Nm),         (JD5)

because p=O(ln m) and m²>=N ln N. Every original input and all actual
comparisons/scans are covered. No word randomness or input randomness is
used in this upper.

There is a matching lower FOR THIS PARTICULAR SCHEDULE FAMILY. Reverse
each consecutive physical block of length m and use increasing disjoint
rank ranges across blocks. This ONE original array holds EVERY gap>=m,
so every prefix pass performs zero moves but still pays its comparisons.
Gap1 pays exactly

    floor(N/m)*m(m-1)/2 + r(r-1)/2, r=N mod m.

For large N this is Omega(Nm). Hence the family's worst moves, actual
comparisons, and TOTAL are each

    Theta(Nm)=Theta(N^(3/2)*sqrt(ln N)).                 (JD6)

Its deterministic scans are Theta(N ln N): p+1=Theta(ln N) passes and
all prefix gaps are o(N). The costs in JD6 are plainly NOT competitive
with Pratt O(N log²N); the point of this family is JD7 below.

## JD4. Growing bare-ray overcharge, despite the paid prefix

For any word w let Q(w) be the sum of its bare missing-multiple position
counts from WR1 in `scratch-root-oct28-weighted-ray-compiler.md`.
Before the last1-pass here, the closure is exactly S=<P> below N.
Since N>=4mt>=2c, every hole is below N/2. Consequently

    Q(w) >= Q(S,1)=sum_(h notin S)(N-h)
         >=NG/2 >=NmR/4.

Combining with JD5 gives the all-size whole-word separation

    worst_x TOTAL(w_N,x)/Q(w_N)
        =O(1/R)=O(ln ln N/ln N) ->0.                  (JD7)

This disproves any uniform constant inequality Q(w)<=C*worst TOTAL(w),
even for explicit descending schedules with only Theta(log N) passes,
all acquisition costs included, and a final genuine ordinary1-pass.
It also disproves the tempting stage repair Q(S,g)<=C*(Phi(S,g)+N-g),
where Phi is the exact joint maximum of the g-pass over S-held inputs:
use g=1 and JD2. The scan term does not absorb the discrepancy.

The exact STATIC-envelope objective sum[Phi(S,g)+N-g] for these same
words is likewise O(Nm): the prefix uses the universal chain cap and the
last step uses JD2. Therefore simultaneous inversion constraints really
can improve the bare-ray accounting by a growing factor after acquisition
is paid. One cannot dismiss them on the grounds that acquisition must
always erase that gain.

This does NOT contradict WR3's equality of minimum bare-ray prices and
minimum fundamental scan prices. JD7 compares TWO DIFFERENT objectives
on the SAME selected word; it does not compare their global minima.
Nor does it show a better optimal static-envelope order or an improved
unrestricted Shellsort bound. Report75's restriction on geometric
cumulative soft-image flags remains intact. The unrestricted worst-case
objective remains unsolved. Existing518--519 gives the original-uniform
average result for nonmonotone/repeated words; the user's2026-10-28
upgrade requires CLASSICAL STRICTLY DECREASING gaps with average
Theta(N log N). The subsequent same-day narrow-band theorem supplies a
computable fixed family for that average-execution target; see
`scratch-root-oct28-strict-narrow-average-theorem.md`. This result is not a
stopping criterion for either ongoing lane.

## JD5. Verification and provenance

Run `python verify_root_oct28_paid_joint_discount.py`. Seven finite
residue sets are certified by exact rational LDL for the Poincare matrix;
no floating-point spectral lower bound is trusted. The checker verifies
the Apéry/conductor and genus inequalities and executes49 complete
ordinary histories, at physical sizes up to1860. Prefix costs, actual
retained orders, footrule, last-pass costs, all scans, and final sorting
are checked. The finite seeds are hypothesis tests, not claimed to be
the large-prime lexicographically first d-subsets or evidence of JD7's
asymptotic limit. The limit follows from the proof above.

The exploratory `scratch_root_oct28_joint_stage_probe.py` separately
optimizes finite static envelope costs through N=14. Its pointwise
candidate 2Phi>=Q-(N-g) passed those small cases but JD7 disproves it in
general. The probe's finite equality/inequality outcomes must not be
promoted to uniform bounds. It also detects that summing independent
stage maxima of a refined macro can exceed the original stage maximum,
despite pointwise actual-move domination, as expected from MR1's scope.
