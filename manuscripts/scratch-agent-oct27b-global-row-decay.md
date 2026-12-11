# Exact row decay reaches a real near-H table

2026-10-27. Positive all-size strengthening of the paid OP construction.
The original true entry remains Fix(H,H+1) at every ordinary finite
length. No first table, free order, altered network, input-dependent
schedule or new global complexity rate is assumed. Every kernel pass
is complete insertion. This independent continuation changes no frozen
file, shared handoff, goal state or registration.

The strongest simple form is RD3a below: for EVERY 3<=t<=h, the actual
maximum residual after row j is at most
floor((H/2-1)/(B-2)^j). Thus the ORIGINAL full OP word always finishes
with a true near-H table, with no growing-B restriction. RD1--3 retain
a somewhat earlier stopping certificate when B is large enough.

## RD1. The actual word and the finite stopping rule

Use the original OP definitions H=2^h, B=2^t, p=B-3, ell=B+3,
3<=t<=h, and a=ceil(log_3 ell). Set

    J0=ceil(h/t),       B>=2J0+1.                         (RD1)

Starting with the actual retained initial multiples
G_(0,v)=2^v(H+1), construct precisely the OP q_(j,v) and residue
r_(j,v) for j=1,...,J0 and v=h-1,...,0. Execute the original literal
kernel 3^(a-1)g,...,3g,g at g=Hq_(j,v)+r_(j,v). This is a prefix of
the original OP program: J0<=ceil(log_p H). All its old real parent
proofs and exact F_g macro endpoints remain valid.

Here is the new conclusion:

    q_(J0,v)=1 for EVERY v=0,...,h-1.                    (RD2)

Thus its ACTUAL ordinary output holds every gap

    g_v=H+(c2^v mod H),    c=(3-B)^(-J0) mod H,
    H<g_v<2H,             v_2(g_v)=v.                    (RD3)

This is a genuine completed near-H coefficient table, obtained from
Fix(H,H+1), including its first acquisition. It strengthens OP's old
uniform H^(1+o(1)) root/output bound to a table of size below 2H.
It does not reduce the proved complete prefix fee below O(nh^2).

## RD2. The exact integer residual recurrence

Write b_(j,v)=q_(j,v)-1>=0 for 0<=v<h, and set out-of-range b to zero.
The actual OP recurrence uses k2>=0 and k_ell>=-1:

    q=max(1,ceil((q_next-k2)/2),
              ceil((q_old+2q_far-k_ell)/ell)).

Its doubled-parent term obeys

    ceil((q_next-k2)/2)-1 <= b_next/2.

When next is absent q_next=0 and the term is nonpositive. When it is
present, ceil((b_next+1)/2)-1=floor(b_next/2), which proves the displayed
bound without discarding an additive ceiling term.

For the odd-parent term put A=b_old+2b_far. If far exists, its numerator
is at most A+4 because k_ell>=-1. Consequently that term minus one is
at most floor((A+3)/(B+3)). If far is absent its bound is even smaller.
For every nonnegative INTEGER A,

    floor((A+3)/(B+3)) <= A/B.                         (RD4)

Indeed if the floor is k>=1, then A>=k(B+3)-3>=kB; if k=0 the result
is immediate. Thus the fully rounded actual recurrence yields

    b_(j,v)<=max{b_(j,v+1)/2,
                 [b_(j-1,v)+2b_(j,v+t)]/B}.            (RD5)

No real-valued recurrence has replaced the actual schedule. RD5 is an
upper envelope of its exact integer q's, and q>=1 is kept throughout.

## RD3. A closed binomial envelope for every actual row

For j>=1,K>=0 define

    T_j(K)=sum_(k=0)^K 2^k binom(j+k-1,k),
    T_0(K)=1,    T_j(-1)=0.

Pascal's identity gives T_j(K)=T_(j-1)(K)+2T_j(K-1), including j=1
with the specified initial condition. For K_v=floor((h-1-v)/t),
induction first on j and then descending v in RD5 proves

    b_(j,v) <= 2^v B^(-j) T_j(K_v).                   (RD6)

The initial b_(0,v)=2^v-1 is at most 2^v. The next-v branch in RD5
uses K_(v+1)<=K_v. The far branch has K_(v+t)=K_v-1 when present,
and its factor 2*2^(v+t)/B becomes 2*2^v. These are exactly the two
terms of the Pascal recurrence after factoring 2^v B^(-j).

The summands z_k=2^k binom(j+k-1,k) satisfy

    z_(k+1)/z_k=2(j+k)/(k+1)<=2j.

Hence T_j(K+1)<=T_j(K)+2j z_K<=(2j+1)T_j(K), so
T_j(K)<=(2j+1)^K. If B>=2j+1, (RD6) implies the simpler uniform bound

    b_(j,v) <= H/(2B^j).                              (RD7)

Here 2^v B^K_v<=2^(h-1)=H/2. Under (RD1), every j<=J0 satisfies
the required B>=2j+1, and B^J0>=H. At row J0 every integer b is at
most 1/2, so every b is zero. This proves (RD2) for all h,t satisfying
(RD1), rather than inferring it from finite tables.

An economical deterministic choice is the smallest integer t>=3 with
2^t>=2ceil(h/t)+1. For h>=3 this exists with t<=h, and
t=log_2 h-log_2 log_2 h+O(1), B=Theta(h/log h), J0=Theta(h/log h).

## RD3a. A simpler universal contraction, with no restriction on B

There is also a scalar consequence of the exact integer recurrence
RD5. Let M=max_v b_(j-1,v), and put Q=M/(B-2). Descending v within
the current row, suppose its already processed higher and far residuals
are at most Q. The next branch in RD5 is at most Q/2, and the odd branch
is at most

    (M+2Q)/B=Q.

Absent higher or far entries are zero and obey the same bound. Thus
the entire row has residuals at most Q. Since they are INTEGERS,

    max_v b_(j,v) <= floor(M/(B-2)),
    max_v b_(j,v) <= floor[(H/2-1)/(B-2)^j].           (RD12)

The last equality of repeated floors is the elementary integer division
identity floor(floor(m/d)/d)=floor(m/d^2). Initially M=H/2-1.
Define the input-independent integer stopping time

    Ju=min{j>=0:(B-2)^j>H/2-1}.                       (RD13)

At Ju every residual vanishes, and RD2--3 follow for ALL t>=3. Since
B-2>B-3=p and H/2-1<H, Ju is no larger than original OP's
ceil(log_p H). In particular the original whole OP construction already
acquired the strong output table; this argument supplies its sharper
previously missing output analysis. No extra physical passes are added.

When the RD1 condition holds, the minimum of Ju and J0 is another
valid fixed stopping time. Every earlier actual row now also obeys

    g_(j,v)<=H[2+(H/2-1)/(B-2)^j],
    V_DEC,j <=(hH^2/4)[2+(H/2-1)/(B-2)^j]^2.          (RD14)

This scalar proof is stronger than merely extrapolating the observed
decay and does not use the finer binomial envelope. The latter retains
information by valuation and can stop a large-B word earlier than this
uniform maximum envelope.

## RD4. Actual ordinary output and complete fee

At the terminal checkpoint c is odd and the true generators in RD3
have one representative of each 2-adic valuation. Their 0/1 sums
cover all H residues, since multiplication by c sends the binary sums
sum epsilon_v 2^v bijectively onto residues modulo H. Thus the true
Apéry maximum is at most sum_v g_v, and the actual conductor satisfies

    C_out <= sum_v g_v-H+1 <(2h-1)H+1.                (RD8)

Every ordinary output has the corresponding uniform hard displacement
bound. More sharply the existing DEC all-theta theorem applies directly
to these ACTUAL held gaps and gives Gaussian proxy

    V_DEC=1/4 sum_v[g_v^2-4^v]
         <=(h-1)H^2+H.                               (RD9)

For the last inequality use c2^v modH<=H-2^v, so
g_v^2-4^v<=(2H-2^v)^2-4^v=4H^2-4H2^v, then sum. This reuses DEC;
the new point is the proven acquisition of its near-H premises.

The same argument at every earlier row, using RD7 instead, supplies

    g_(j,v)<=H[2+H/(2B^j)],
    V_DEC,j <= (hH^2/4)[2+H/(2B^j)]^2.                (RD10)

These are actual chronological output stocks, not independent per-row
numeric inputs or reset reserves. In particular a prescribed earlier
j with B^j>=H^(2-a+epsilon) already provides a PST-strength exponent
a>1, up to the displayed sqrt(h) factor. The paid prefix is shorter
by a constant factor, not a growing loglog factor.

All helpers are still charged. At arbitrary original length n,

    actual passes<=h J0 a,
    W<=floor(n/2) h J0 a,
    scans=sum_(actual z)(n-z)_+<=n h J0 a,
    C<=W+scans,   TOTAL<=3n h J0 a=O(nh^2).           (RD11)

The entry acquisition is external to this conditional prefix and must
also be paid by its outer sorter. In the audit below it is literally
executed and counted separately. No moves/direct-word scans mixture
is used. Every kernel retains exact ordinary F_g as its macro endpoint.

## RD5. Legitimate descending dynamic caps for changed endpoints

The actual original OP values qbar_(j,v), obtained before any numeric
input, may replace a static envelope in EP/RK selection. At each node
require its chosen final representative x to be at most the original
gbar=H qbar+r, and keep H held. Inductively the changed word's true
positive closure contains every original parent: a previously obtained
x<=gbar in the same residue makes gbar=x+kH held. Hence the original
node's real 2gbar and ell*gbar witnesses remain available. Its original
a-pass kernel is always a feasible fallback; RK's actual nonmultiple
replacement is also permitted with its proved positive-closure theorem.

Therefore this dynamic-cap policy is fully feasible and retains RD2--9
as an output certificate. If selection allows smaller representatives
below H, the final gaps only improve this positive cover; DEC may be
applied to the genuinely retained original near-H consequences. The
new analytic caps descend with the row rather than using OP's much
larger static H^(1/t) cap. No new bound on the selected depth sum follows
from feasibility alone. Its desired loglog saving remains open.

## RD6. Fresh reproduction

Run `python scratch-agent-oct27b-global-row-decay.py` in this directory.
The script is standalone and imports no old verifier or construction.
It checks the exact integer OP recurrence, RD5/RD6/RD7, true physical
2/ell parents, every literal 2/3-ready kernel pass, exact F_g macro
endpoints, real final held gaps, the output moment and hard bound, and
an independent residue-Dijkstra output calculation.

Fresh audit: 315 parameter cases through h=256, 191,004 exact residual
nodes; 6,078 ordinary histories, 58,464 real matching passes and 19,488
exact macro endpoints; 11,604 moves, 825,589 key comparisons and 815,896
scans. The separately executed H,H+1 entry costs TOTAL 919,735. The
fresh set includes full length-H^2 histories at h=3,4,5,6, including
bit-reversed column sources and random original inputs. Fixed t=3 is
also tested at every arithmetic h, including cases that fail RD1; all
of those instead use the universal RD13 stopping certificate.
All checks passed. The all-size proof is RD2--3, not these counts.

This proves a stronger acquired table and a sharper chronological output
stock, while preserving the real baseline prefix fee. It does not prove
the missing O(nh^2/(log h)^delta) gate or the final all-schedule optimum.

## RD7. A concrete fully paid dynamic-cap implementation

The separate new `scratch-agent-oct27b-global-dynamic-cap-probe.py`
implements RD5 with the genuine current Apéry vector. For each original
node it searches depths d=1,...,a and finds the smallest representative
g in its residue with g>=H+1, true 2g and 3^d g parents, and g no larger
than that node's original exact OP gap. Either least-depth or least-gap
selection is input independent. It executes the literal d-pass ternary
kernel, omitting only currently positive-held helpers, and updates the
true semigroup after each actually acquired helper.

This instantiates RD5 as an actual word. At h=16,t=4 it uses 130 real
passes, with row counts [46,39,28,17], versus the unpruned original
192-pass bound. At h=14 it uses 99; at h=12 it uses 67. These stronger
caps force a genuine near-H table and may cost more than EP's older
larger output cap. No asymptotic smaller fee is inferred from the counts.

Its new closure update is exact min-plus relaxation on the cyclic
residue orbits of +g, using two complete tours; an independent Dijkstra
recomputation checks the resulting complete output Apéry vectors at
the literal-audit sizes. The finite law remains the complete physical
insertion word, not this arithmetic update.

Fresh dynamic-cap audit: 60 ordinary histories, 798 real matching passes,
648 exact F_g macro endpoints, 109,608 moves, 3,103,834 key comparisons,
2,995,266 scans; the literally executed original H,H+1 acquisition costs
TOTAL 8,182,052 separately. Every true parent, final retained original
gap and output displacement bound passes. The arithmetic probe covers
h=3,...,16 with full saved words/caps. Full results are in
`scratch-agent-oct27b-global-dynamic-cap-audit.json`.
