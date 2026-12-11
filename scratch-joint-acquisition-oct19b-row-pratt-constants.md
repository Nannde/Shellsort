# Row-ordered Pratt origin entropy and explicit independent-DA constants

2026-10-19. Exact constructive kernel variant and recursion calibration.
This does not prove a final growing-factor ordinary bound.

## RP1. A different valid literal kernel order

For smooth h=2^a3^b<m, execute b in decreasing order and, within
each fixed b row, a in decreasing order. This is a fixed legal word
and ends with gap1. At every request h, parent2h has appeared earlier
in its row and parent3h has appeared in an earlier row, unless that
parent is outside the cutoff. With hard entry displacement cap R and
m>=6R/g, every cutoff parent of physical gap>=2R is already held.
Consequently every nonzero complete pass is matching. The endpoint
is exact Q_g, since all helpers are multiples of g and g is last.

This row order replaces numeric-decreasing multiplier order. Its proof
must not be inferred by silently rearranging a recorded actual history.
The output equality follows from complete runner sorting, and matching
from the explicit parent precedence above.

## RP2. One whole row has disjoint symbolic origin inputs

Fix ANY subset of k original keys in one actual coarse g-runner.
At each row entry give their occupied slots singleton origins and
use PG's actual external transports and I--I support unions. If a
current gate in that row had intersecting input supports, the two
origin paths and its current gap would give a nonzero zero relation
with current coefficient +/-1 and earlier coefficients in[-2,2].
The current multiplier h has strictly SMALLER v2 than every earlier
multiplier in the same row. Thus all earlier terms are divisible by
2h but the current term is not. This is impossible. Hence input
supports are disjoint and each I--I success costs at least2log2 in
the same sum-of-log-support potential, whose cap is klogk.

Let A_b=#{a>=0:2^a3^b<m}. The row therefore costs at most

    (k/2) min(A_b, log_2 k)

actual I--I successes, where the first bound is matching participation.
Summing the retained complete kernel gives the refined actual bound

    W_(I--I)<= (k/2) sum_(3^b<m) min(A_b,log_2 k).    RP1

In particular W<= klogk logm/(2log2 log3)+O(klogk), improving the
explicit constant in the numerical-band argument. External key
traffic is fully present; it only transports these supports.

Writing Z=logm, a=log2, b=log3, and0<=y=logk<=Z, elementary area
comparison of the decreasing row lengths gives

    sum_rows min(A_b,y/a)
         <= [Zy-y^2/2]/(ab)+O(Z+y),

with absolute constants. Thus the leading actual group fee is

    k Z^2/(4ab) [2x-x^2], x=logk/Z.                 RP2

For larger k, the matching cap kP_m/2 applies, with
P_m=Z^2/(2ab)+O(Z). The triangular area must be retained in precise
constant calculations; replacing every row by its longest row loses
a factor two when k is comparable to m.

## RP3. The independent hard-DA recursion has a factor-two barrier

Let an arbitrary all-input finite seed have worst moves
M(m)<=c m log^2m+lower-order terms. Use the exact conditional hard
block transfer for each independently acquired core. Take normalized
entry radius d, seed m=A d, A tending to infinity slowly so the
transfer inflation m/(m-2d) tends to1 and logm~logd=Z. Put B=d^theta,
0<theta<1, and take Z much larger than logL, L=logR. Then

    t~L/(theta Z),
    delta L~(1-theta)Z,
    W_phase<=c N L Z/theta (1+o(1)).

The actual conductor and acquired endpoint justify the scale decrease;
its multiplicative t factor adds only O(logL)=o(Z) in this regime.
Summing these SAME fixed phase bounds, without stitching independent
intermediate rank maxima, gives leading coefficient

    c/[2theta(1-theta)] >=2c

in front of N log^2N. Seed-transfer inflation can only increase it.
Thus this particular independent-DA recurrence cannot amplify a small
seed improvement by a freely chosen strict contraction constant.

For a fixed-power seed Z=alpha L instead, the exact geometric phase
ratio is rho=1-alpha(1-theta), and the corresponding coefficient
multiplier is

    1/[theta(1-theta)(2-alpha(1-theta))] >=2.

This is a calibration of this explicit legal construction, not a
lower bound on all fixed words or on shared acquisition methods.

## RP4. Population entropy cannot silently remove large groups

PE bounds sum k logmin(k,B), while RP2 depends on logk. The extra
identity sum_groups k=D*t is available. Jensen on the concave
2x-x^2 is valid if ALL contributing groups have k<=B. It is NOT
valid without that premise: groups k~d=m>>B have saturated child
entropy logB while their full kernel cost can still be kP_m/2.
Having such large balanced groups at every stage is compatible with
PE's final population ledger. Therefore neither RP1 nor its triangular
area alone supplies a better whole-phase recursion coefficient.
The live task remains to obtain an actual shared/context restriction
on this large-group work, or a different whole-word construction.

Fresh scratch_joint_acquisition_oct19b_row_origin_check.py ran60
new literal row-ordered actual kernels,240 original subsets and1,056
actual rows. It checked every matching pass, disjoint origin union,
unchanged slot membership and row entropy inequality through35,772
internal successes and6,114 external transports. All exact endpoints
sorted and exit code was zero. No frozen verifier was invoked.
