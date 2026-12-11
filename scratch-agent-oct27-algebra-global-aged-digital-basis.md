# Retained digital bases with different physical ages

2026-10-27. Constructive algebraic continuation. This is an exact retained
conductor mechanism and an explicit paid refresh word. The present bound
has not beaten the established full worst-case baseline. No frozen index,
old audit, or Lean source is edited. It is separate from the older moving
rank-cache argument: here the retained objects are actual gap generators.

## AB1. Exact numeric certificate for an aged triangular basis

Fix B>=2, t>=1 and K=B^t. For each j=0,...,t-1 suppose an ACTUALLY held
positive gap a_j satisfies

    a_j=B^j c_j,  gcd(c_j,B)=1.

The generators need not have the same physical size or acquisition age.
Suppose K itself is actually held. For every residue r modulo K, process
j from0 to t-1, choosing n_j in{0,...,B-1} so that the current remainder
r-sum_(i<=j)n_i a_i is divisible by B^(j+1). The invertibility of c_j
modulo B makes this choice unique. Therefore

    w_r=sum_j n_j a_j,   w_r congruent r modK,
    0<=w_r<=W=(B-1)sum_j a_j.                              (AB1)

The n-vectors map bijectively onto residues: equality of their sums
moduloK forces their least differing digit coefficient times a unit to
vanish moduloB, a contradiction. All w_r are genuine nonnegative sums of
held gaps. Thus the semigroup contains every h>W-K: choose its residue r;
h and w_r differ by a multiple ofK. If h<w_r then w_r-h>=K, forcing
h<=w_r-K<=W-K, a contradiction. Hence

    conductor <= max(0,W-K+1).                            (AB2)

A safe simpler radius is W+1. This proof uses physical generator values,
not the newest K in place of an old a_j. If some represented residue is
not its least semigroup member, that only improves the conductor; AB2
remains valid. The actual ApÃ©ry conductor is max_r Ap(r)-K+1.

Existing digital phases with all a_j=K+B^j have W=(B-1)tK+K-1,
so AB2 gives the familiar bound (B-1)tK exactly. More importantly, if
only a subset J is refreshed to new actual gaps a'_j with the same
valuation/unit property, the certificate updates by

    W'=W+(B-1)sum_(j in J)(a'_j-a_j).                      (AB3)

No state-dependent choice is required: a predetermined generator table
and refresh times define an input-independent sequence of legal requests.
No negative gap or inverse semigroup step is used.

## AB2. A concrete old-high-digit reuse word on dyadic anchors

Take B=2 and anchors K_s=2^s, s descending. Maintain one held odd-unit
representative at each valuation j<s. At first activation of a larger
window, or when the table says to refresh j, request a_j=2^s+2^j. Since
2^s is even relative to2^j, its unit condition is automatic. Reuse all
other representatives at their actual old values. Higher j>=s disappear
from the current residue dictionary; their already held gaps remain held.
The current bound is

    R_s <= 1+sum_(j<s) a_j,                              (AB4)

or the sharper AB2 if anchor2^s is held. If an old representative has
value2^u+2^j, its honest contribution is2^u+2^j, not2^s+2^j.

Acquiring anchor2^s and every refresh gap uses the exact hard-cap finite
Pratt kernel HM1. If current known hard radius is R and g is a request,
use descending multipliers h smooth with h<m, m>=6R/g. Top h>=m/3
has physical gap>=2R and zero moves; all other nonzero passes have
actually held2h/3h parents and are matching. Every helper scan is paid.
The exact endpoint equals the direct complete g-sort, and all previous
held orders persist. Thus any fixed refresh table is a real full legal
word, once the finite final1-request is included.

## AB3. What the numeric recurrence allows and does not yet pay

If all active old a_j were acquired within age A of anchor scale2^s,
then a_j<=2^(s+A)+2^j and AB2 gives roughly

    R_s <= s 2^(s+A).

Thus for a target hard radius proportional to s2^s, only a bounded
average exp(age), rather than a bound on every age, is needed:

    sum_(j<s) 2^(u_j-s) <= C s.                            (AB5)

This is an exact sufficient condition on the predetermined refresh table.
It permits rare very old digits, but does not allow all digits to age
log s phases. In a schedule decreasing s by1 each time, the normalized
age weights double at every step unless refreshed. To keep AB5 with
absolute C over a long run, a positive fraction of the s entries must be
refreshed on average. Hence merely choosing fewer fresh low digits while
preserving the SAME factor-radius improvement has no immediate scan gain.
This last observation is a recurrence diagnostic, not a lower bound for
all Shellsort schedules or for all semigroup conductor certificates.

A more useful construction may let the base itself grow or shrink,
retain multiple representatives per valuation, or use joint positive
representations that improve on the rectangular digit certificate AB1.
The present exact numeric formula makes those options reviewable and
prevents treating old high physical gaps as cheap new low generators.
The actual mixed move and scan budget of a successful such table remains
to be established.

## AB4. Actual positive multiples propagate a refresh: exact closure

Specialize to current K=2^t. Suppose every retained/requested representative
has form a_i=K_i+2^i with K_i a dyadic multiple of current K. There may be
several acquired representatives at one valuation; keep the smallest a_i.
All old anchors are multiples ofK and remain held. For each j<t define

    w_j=min_(i<=j) 2^(j-i) a_i
       =2^j+min_(i<=j) 2^(j-i)K_i.                         (AB6)

The minimum ranges only over actually acquired representatives. Every w_j
is a positive multiple of an ACTUALLY held gap, hence its order is held
without any new pass. This is positive semigroup closure, not a free
request for an unrelated gap. AB6 includes repeated arrivals/old ages at
their full physical values. It gives w_(j+1)<=2w_j.

If every valuation0,...,t-1 has a representative, the semigroup generated
by K and all retained a_i is EXACTLY generated by K and the w_j. One
inclusion is immediate from the positive multiples. Conversely
a_j-w_j is a nonnegative multiple ofK, so each a_j belongs to the latter
semigroup. Moreover2w_j-w_(j+1) is a nonnegative multiple ofK.

Thus every positive sum of the w_j can be normalized, from low to high
valuation, by replacing2w_j with w_(j+1) plus nonnegative K-coins. The
top w_(t-1) doubles to a multiple ofK. The resulting digits in{0,1}
are the unique residue representation. Consequently those binary sums
are the ACTUAL Ap¨¦ry minima, not just upper witnesses, and

    conductor = sum_(j<t) w_j-K+1.                          (AB7)

This proves an exact same-table closure formula with simultaneous mixed
ages. A low-digit refresh can reduce many w_j at once. If it reduces all
old anchors from Kold to Knew over A adjacent digits, its propagated
values grow geometrically, so its whole contribution is O(2^A Knew).
Choosing2^A comparable toKold/Knew recovers the old radix-B grouping
when all ages are uniform; that special case is not a new construction.
The useful extension is the exact lower envelope for genuinely mixed ages.

## AB5. A deterministic finite optimization of the next refresh batch

At current anchorK, let b_j=w_j-2^j be the inherited lower-envelope
contribution. A fresh requested gapK+2^i contributes2^(j-i)K at each
j>=i. For a chosen subsetJ of actual fresh requests, the new exact
certificate is

    C(J)=1-K+sum_(j<t)[2^j+min(b_j, min_(i in J,i<=j)2^(j-i)K)].
                                                                    (AB8)

The fresh coefficientK/2^i decreases withi. Hence among selected indices
i<=j, only the last selected index matters. This yields a short DAG
dynamic program: sentinel-1 means no fresh index; a nodei is the last
fresh index. The arc i->k, i<k<=t, contributes the known segment sum
for j=i,...,k-1, using min(b_j,2^(j-i)K); sentinel segments use b_j.
Each nonsentinel node costs one request. Dynamic programming over request
count and last index computes the minimum C(J) for every request count
in O(t^3) integer arithmetic (a straightforward implementation), and
recovers an attaining fixed subsetJ. Select the least request count
achieving a predetermined target conductor; break ties lexicographically.

Every table, target and selected batch depends only onN and prior fixed
requests. Actual input data are never inspected. Acquire the anchor and
the selected fresh gaps by AB2's hard-cap matching kernel with
m>=6R/K. The real total scan bill of this batch is bounded by

    N (1+|J|) * O(log^2(2+R/K)),                            (AB9)

with every zero-boundary scan included. Its ordinary worst moves obey the
same bound, because each nonzero pass is matching. The endpoint has the
EXACT retained semigroup conductor in AB8, so its next hard-radius bound
is proved for all original inputs. Repeating fixed target contractions
and finally requesting1 is a complete input-independent legal schedule.

This is an executable improvement-selection compiler over the naive
refresh-all batch, and can choose a strict subset whenever inherited gaps
already supply useful Ap¨¦ry representatives. The current proof gives no
uniform growing factor savings over the established digital whole-word
upper bound; the difficult claim is precisely such a bound on the optimal
selected batch count together with the helper depth R/K.

## AB6. Independent checks

New scratch-agent-oct27-algebra-global-aged-digital-check.py initially
checks600 arbitrary triangular tables,281,200 represented residues,707
refreshes, and1,200 independent Dijkstra Ap¨¦ry computations, over bases
B=2,...,7 and t<=4 (K<=2500). These test AB1--AB3 using actual numeric
generators; the carry-closed AB6--AB8 and optimizer are checked below in
the same new script. No old audit or validator is called.

Further independent verification of AB6--AB8:540 mixed-age dyadic tables
through t=9 were checked against exact Dijkstra Ap¨¦ry minima. Every
carry-closed digit minimum equaled the actual minimum, and61,320 exhaustive
refresh subsets agreed exactly with the DAG optimizer for every request
count, including lexicographic ties. The audit is
scratch-agent-oct27-algebra-global-aged-digital-audit.json. These finite
checks support the all-size normal-form and DAG proofs; they are not a
full asymptotic cost theorem.

## AB7. Signed-digit certificate uses positive held gaps

The AB6--AB8 binary envelope describes a dictionary of only PLUS gaps. A
new fixed refresh may acquire a paired dictionary

    p_i=K+2^i,  m_i=K-2^i,  0<=i<t.

Both are positive actual gap requests (m_(t-1)=K/2 is an anchor). Negative
DIGITS in a residue representation use the positive m_i, not a negative
gap or subtraction from the semigroup. Carry normalization can choose a
non-adjacent signed binary expansion. Every integer0<=r<K has such an
expansion

    r=sum_(i=0)^t epsilon_i2^i, epsilon_i in{-1,0,1},
    number nonzero <=ceil((t+1)/2).

One proof scans the least bits: if the number is odd, chooseepsilon=1
when its residue mod4 is1, andepsilon=-1 when it is3; the quotient then
has a zero next digit. The exceptional top digit2^t=K is supplied by the
held anchor and costs no nonanchor request. Replacing+2^i byp_i and
-2^i bym_i yields a POSITIVE held sum congruent tor moduloK, with value

    r+K[weight - epsilon_t].

Thus the genuine Ap¨¦ry maximum is at most

    (K-1)+K ceil((t+1)/2),
    conductor <= K ceil((t+1)/2).                         (AB10)

This gives about a factor2 conductor improvement over the plus-only
dictionary, at twice as many nonanchor requests. It does not change the
final asymptotic order by itself. Its utility is mixed-age selection:
one can retain old PLUS/MINUS representatives, compute exact weighted
nonadjacent-digit paths, and refresh only candidates that lower the
actual residue distances. A naive bound that charges each minus gap as
a currentK irrespective of its acquisition age would be invalid.

More generally, a fixed radixB signed digit table with actual positive
requestsK+cB^i for signed digitsc in a centered complete residue system
is legitimate wheneverK>|c|B^i. Every acquisition must still be paid by
its real hard-cap kernel. The signed expansion is solely a certificate
of retained positive gap order.

## AB8. Exact Ap¨¦ry update for a new residue gap, with old prefix reused

Fix a genuinely held anchorK and its current EXACT Ap¨¦ry tableA[r], with
A[0]=0 and A[r] congruent r modK. Suppose a new actual acquired gapg has
residueu=g modK, and let q=K/gcd(K,u) (q=1 ifu=0). The updated table is

    A_new[r]=min_(0<=j<q) [A[(r-ju)modK]+jg].              (AB11)

Proof: every new positive representation is an old semigroup member plus
j copies ofg. Ifj>=q, replacingq copies by(qg/K) anchor coins weakly
improves its residual representation without changing value or residue;
so a minimum hasj<q. Conversely all candidates inAB11 are real positive
sums. This is one exact simultaneous cyclic min-plus convolution, not a
separate state chosen per residue. The actual new conductor is
max_r A_new[r]-K+1. Thus every old retained gap automatically contributes
to the next choice and is never reacquired merely to reset a phase.

For fixedN, an implementable deterministic compiler can maintainA exactly
and evaluate every candidate1<=g<N viaAB11, paying its predicted hard-cap
kernel costw_R(g)=O(log^2(2+R/g)). Choose the lexicographically first gap
maximizing [oldconductor-newconductor]/w_R(g), or a finite batch minimizing
total predicted bill for a prescribed next hard cap. These are finite
integer/rational computations; no actual input key is inspected. Execute
the selected complete acquisition on the same actual input, updateA by
AB11, and preserve all prior held orders. If current conductorR is used
as the hard cap, HM1 pays every kernel and its scans. The fallback gap1
ensures termination even if a ratio choice has zero improvement.

For a prescribed complete finite sequence selected this way, the honest
worst TOTAL bound is the sum over actual requests

    C N sum_g [1+log^2(2+R_before/g)],                     (AB12)

whereR_before is the ACTUAL retained-semigroup conductor before that
request, and vacuous/held requests are omitted. This is not a claimed
improvement unless the deterministic numerical sum is uniformly bounded
better than the old baseline. The finite optimization only chooses which
legal word to execute; it cannot charge the preprocessing computation as
zero if total algorithm construction time is included. For the Shellsort
fixed-word model, preprocessing may depend onN and is outside key fees.

A sharper active construction should choose batches whose AB11 updates
produce a growing total conductor decrease per paid kernel. Unlike the
fresh digital phase proof, AB11 preserves the full exact old Ap¨¦ry table,
including mixed ages and all positive representations across phases.
