# Exact shared parent cones and a smooth-centered common normalization word

2026-10-27 continued global construction. New exact resource accounting
and a new whole tree source class with one shared rough core. This is not
an ALL-input Shellsort asymptotic improvement. No frozen registration,
old audit, shared index or goal artifact is modified. No Lean claim.

## RU1. The smooth-prefix inference must not be used

RC's first k targets 2^j3^(k-j) are smooth. Its collapse targets
2^j(3^d+(-1)^d)/2, d=k-j, are not: d2,3,4,5 supplies odd factors
5,13,41,121. SA/TO with OLD centers M_j=3^(k-j) also have nonsmooth
coarse requests such as5,15,41,123. The suggestion that their complete
compiler supports all lie in one smooth family was checked and withdrawn.
BM4a's O(p log²D) remains a valid upper for those old words.

## RU2. Exact rough-core antichain staircase

For any positive target list G and fixed cutoff L, the seen-only BM
compiler executes EXACTLY

    U_L(G)=union_(g in G) {2^u3^v g<L:u,v>=0}.          RU1

Every request is such a parent. Conversely recursion traverses each
multiplication path until the cutoff; a seen request can be skipped
because its complete ancestor cone was already traversed. Every member
of RU1 is thus executed exactly once. Include target1 for completion.
This formula does not assume an additional positive-semigroup skip.

Factor g uniquely as r2^a3^b, gcd(r,6)=1. For each r delete starts(a,b)
coordinatewise dominated by another start(a',b'), a'<=a,b'<=b. The
remaining antichain has a increasing and b strictly decreasing. Define

    beta_r(A)=min{b:(a,b) remaining, a<=A},
    B_r(A)=max{B>=0:r2^A3^B<L}.

Empty values are +infinity and -1 respectively. The exponent ideal in
column A is EXACTLY beta_r(A)<=B<=B_r(A). Consequently

    T=sum_r sum_A (B_r(A)-beta_r(A)+1)_+,
    H=sum_r sum_(A:beta<=B) r2^A(3^(B_r(A)+1)-3^beta_r(A))/2.   RU2

Only r2^A<L columns need be visited. This uses integer arithmetic, not
floating logarithms. Different rough cores have disjoint gaps. For
finite lengthN and L<=N the EXACT compiled scan bill is NT-H. BM's
same-history core proof therefore gives

    W<=p floor((N-2D)_+/2)+min(R_E(initial),eT),
    C_key<=W+NT-H, scans=NT-H,
    e=min(N,2D), L=min(N,2D).                           RU3

A short static union alone does not prove the required infinite
matching/normalization history. That chronological proof remains a
separate necessary obligation.

## RU3. A new center choice with actual scalar normalization

For fixed k>=1 and fixed prescribed error bound E>=0 choose

    M_j=2*3^(k-j)-1,
    E_j=min(E,floor((M_j-3)/4)), 0<=j<k.

Use SA's odd coefficients ||c_j|-M_j|<=2E_j, or TO's independent
coefficients at EVERY node with the same allowed ranges and its exact
child translation formula. The actual signs/errors/node choices are
unknown to the algorithm. The smallest odd q_j>=M_j/2 is now EXACTLY
q_j=3^(k-j).

After the actually completed higher-level normalization, each physical
2^j-runner has the real map position(2n)=2n, position(2n+1)=2n+c.
It is genuinely2-sorted. The coarse q_j-pass has actual3q_j order since

    |c-1|<=M_j+2E_j+1<=3M_j/2<=3q_j.

If active, its exact scalar update is c->c-2q_j or c->c+2q_j according
to sign(c-1). Since2q_j-M_j=1, for c=M_j+delta, |delta|<=2E_j, the
positive branch gives c'=delta-1, |c'-1|<=2E_j+2. For
c=-M_j-delta the negative branch gives c'=1-delta,
|c'-1|<=2E_j. The inactive case obeys SA's bound2E_j+4. The fixed
descending powers3 strictly below R_j=2E_j+4, ending1, therefore
complete this level. Every pass has actual double/triple parents and
is matching. Equal-and-opposite child translation updates preserve
TO's predetermined parent mean. Induction normalizes the ENTIRE actual
independent-node tree and reaches the increasing root translation.

The ONE common chronological target word is thus

    for j=k-1 down0:
        2^j3^(k-j)
        2^j times descending powers3 strictly below2E_j+4

with final BM target1. Its precompletion count is
p=sum_j[1+ceil(log_3(2E_j+4))]=O_E(k), and every target is smooth.
This is a genuinely DIFFERENT source family from the old centers3^d;
it does not claim that a smooth word cheaply repairs the old AW source.

## RU4. Complete finite word and shared acquisition costs

Use the same respective displacement bounds of SA/TO. For TO,

    D=Tmax+(1/2)sum_j2^j(M_j+2E_j+1)=O_E(3^k)

when Tmax=O_E(3^k); SA's full sum also is O_E(3^k). BM final target1
and smoothness of every earlier target make the support EXACTLY

    U_L={2^a3^b<L:a,b>=0},
    T=P(L)=#{(a,b)>=0:2^a3^b<L}=O((1+log L)²).          RU4

There is no p multiplier. In particular the complete finite history
obeys, for every N and every allowed original node assignment,

    W<=p floor((N-2D)_+/2)+min(R_E(initial),2D P(L)),
    scans=N P(L)-sum_(2^a3^b<L)2^a3^b,
    C_key<=W+scans, L=min(N,2D).                        RU5

It follows uniformly that

    N>=C_E3^k k => W=O_E(Nk),
    scans=O_E(Nk²), C_key=O_E(Nk²).                    RU6

All finite acquisition passes and final completion are charged on this
same fixed word. Choosing k before input as the largest integer with
the prescribed sufficiently large C_E3^k k<=N yields an all-N growing
source family with O(NlogN) moves and O(Nlog²N) comparisons/scans.
Other ordinary inputs still sort, because1 is acquired, but RU6 does
not bound their moves by O(NlogN).

The direct GB word gave N>=C_E9^k/k for O(Nk) TOTAL; general BM gave
N>=C_E3^k k² for O(Nk) moves and O(Nk³) scans. RU6 removes one k
factor from each latter statement on the NEW source class. These are
different actual paid words; one may not combine one word's moves
with another's scan bill.

## RU5. Fresh exact arithmetic and complete-history checks

Run from this directory:

    python scratch-agent-oct27-global-build-rough-union.py

It reads only this task's new mutable literal boundary driver as a
library, without invoking its main or overwriting its existing audit.
No old project verifier is imported. It writes the NEW
scratch-agent-oct27-global-build-rough-union-audit.json.

Completed3200 exact target-list/cutoff comparisons against actual BM
compiled unions and separately materialized parent sets, checking the
count, disjointness and exact gap sum. Integer resource profiles extend
throughk64. At L=2D these include:

|k|old RC union T|old RC rough cores|new shared-center T|
|---|---:|---:|---:|
|4|60|4|31|
|8|184|8|86|
|16|679|16|269|
|32|3028|32|940|
|64|16263|64|3499|

The finite profiles are implementation checks. The all-k arithmetic
proof and asymptotic parent counts are supplied in RU6 below. The new
O(k²) upper follows from the exact single rough core and the proved
chronological word, independently of those tables.

Twenty-four complete ordinary shared-SA/shared-TO histories throughk6
have337152 literal moves and1544 actual parent-order checks. Every
module's entire finite endpoint is compared with direct insertion;
helper core/core fee0, matching boundary budget, original reserve and
exact scans are checked. One shared-TO k6 case has N8281,D2066,p18,
56 compiled passes,W55881,C472440,scans417994, versus directW143553.
Node choices generate inputs but never choose the common schedule.

The remaining all-input work is actual rank-profile concentration or
a paid replacement without completed-barrier losses. The antichain
certificate reveals acquisition resources; it does not make favorable
profiles automatically available on arbitrary original inputs.

## RU6. The old/new support difference has a full asymptotic proof

Write P(X)=#{(a,b)>=0:2^a3^b<X}, for any positive real X; all
implementations evaluate strict inequalities as integers. Counting
columns in the exponent triangle gives, uniformly X>=1,

    P(X)=(ln X)²/(2 ln2 ln3)+O(1+ln X).                 RU7

For proof sum the floor counts over0<=a<lnX/ln2. Replacing each count
by its interval length costs O(1) per column. Replacing the decreasing
linear sum by its triangular integral costs O(lnX+1). This also handles
exact-power boundaries; no irrational equidistribution estimate is used.

For RC, q_d=(3^d+(-1)^d)/2 is odd: for odd d,3^d-1 is2mod4; for
even d,3^d+1 is2mod4. It is not divisible by3. Thus q_d is itself
the {2,3}-rough core. These q_d strictly increase, q_1=1, and all d>=2
give distinct nonunit cores. The one start in core q_d is (k-d,0).
For EVERY k and EVERY cutoffL, the exact RC union formula is

    T_RC=P(L)+sum_(d=2)^k P(L/(2^(k-d)q_d)).            RU8

At L=2D=6*3^k, let j=k-d. Since q_d=3^d/2+O(1),

    ln(L/(2^j q_d))=j ln(3/2)+O(1),

uniformly in d>=2. Inserting RU7 and summing j² proves

    T_RC=[ln²(3/2)/(6 ln2 ln3)] k³+O(k²).             RU9

This is the ACTUAL seen-only compiler count, not just the BM4 sum upper.

For old SA/TO centers3^d, the coarse odd request equals

    (3^d+1)/2             for even d,
    3(3^(d-1)+1)/2        for odd d.

Let r_s=(3^(2s)+1)/2. These are distinct odd cores not divisible by3.
The even/odd pair d=2s,2s+1 has exactly the antichain starts

    (k-2s,0), (k-2s-1,1).

Put b_s=2^(k-2s-1)r_s for a complete pair. Its union is precisely
b_s times all smooth multipliers EXCEPT1, because every positive smooth
integer other than1 is divisible by2 or3. Therefore the exact formula is

    T_old=P(L)+sum_(1<=s,2s<k) [P(L/b_s)-1{b_s<L}]
          +1{k even} P(L/r_(k/2)).                    RU10

All fixed-E standard prescribed D values satisfy ln(2D)=kln3+O_E(1).
Use RU7 and sum (k-2s)²=k³/6+O(k²), obtaining

    T_oldSA_TO=[ln²(3/2)/(12 ln2 ln3)] k³+O_E(k²).     RU11

For the NEW shared-center class, ln(2D)=kln3+O_E(1) as well, but
there is only core1, and final target1 gives

    T_shared=P(2D)=[ln3/(2ln2)] k²+O_E(k).             RU12

RU9/RU11/RU12 establish a genuine factor-k asymptotic reduction of the
ACTUAL compiler support on the newly chosen source class. They do not
claim to reduce the old word's support without changing its centers.

When N>=C_E Dk, L=2D for all sufficiently large k, and every executed
gap is <2D. Hence NT-H=NT[1-O_E(1/k)]. Combining RU12 with RU6 gives
actual scans Theta_E(Nk²). Actual key comparisons are at least the scan
bill and at most it plus W=O_E(Nk), so they too are Theta_E(Nk²).
The compiled source-family construction's moves/scans separation is
therefore real; it must not be reported as an O(Nk) TOTAL algorithm.

The expanded NEW arithmetic verifier checks RU8/RU10 against every
antichain profile through k64, including exact rough-core counts k and
floor(k/2)+1. No all-size claim is inferred from those checks: the parity,
factorization and exponent-triangle arguments above prove the formulas.
These statements concern the specified seen-only compiler. A compiler
that additionally skips all positive-semigroup-held gaps may have a
smaller support; RU9/RU11 are not lower bounds for that different word
or for arbitrary schedules.
