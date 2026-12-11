# No fixed scaling of component Phi plus endpoint/forest stock pays the color drift

2026-10-14. Root alone. All-size strengthening of404: every fixed
finite nonnegative pair a,C in a CmpPhi+C rho is excluded from the
one-step fee supermartingale. Not Lean-verified. This family has a
PROVED linear true expectation, so it is not a complexity lower.

## A connected component protected by two left and two right anchors

Fix m>=2,M>=m, T=M+m+2. There are T left and T right participants,
with exactly ranks0,...,2T−1:

- two left anchors B_1=2T−2,B_2=2T−1;
- m active left keys A_i=M+3+2i,0<=i<m;
- M high left keys U_t=M+2m+2+t,0<=t<M;
- two right anchors Z_0=0,Z_1=1;
- M low right keys D_s=2+s,0<=s<M;
- m active right keys R_j=M+2+2j,0<=j<m.

Order their physical participant coordinates as B_1,B_2, all D_s,
all A_i, all R_j, all U_t, then Z_0,Z_1. Every left key is compared
with every later right key. This gives available pairs B--all right,
A--R and A--Z, U--Z. A--D,U--D,U--R are missing. All A--R pairs
are available; exactly j<=i are initially inverted. Each available
edge has its own color; a legal macro embedding is given below.

The current inverse graph is connected and EVERY participant active:
both B anchors dominate all rights, both Z anchors are below all
lefts. The initial number of inverse edge colors is

    E=E_m+K, E_m=m(m+1)/2, K=4M+4m+4.

K counts all non-A--R inverse edges. All outside filler keys in the
macro embedding are numerically inert.

## Single-color connectivity, exact retirement and unchanged normalization

Every active color swaps ONE inverse pair. After any such swap, the
untouched B anchor still dominates every remaining active right
key, except a right key which receives the maximum B_2 and retires.
The untouched Z anchor is still below every remaining active left
key, except a left key which receives minimum Z_0 and retires.
The untouched anchors are themselves linked. Thus the surviving
inverse graph stays connected and nonempty after EVERY one-color
transition.

A left participant retires exactly on a swap into Z_0, because its
new value is0. A right participant retires exactly on a swap from
B_2, because its new value is2T−1. No other participant retires.
The color B_2--Z_0 retires both. Summing over all E candidates gives

    sum_e Delta_e rho = sum_e Delta_e A = 2T,

where A is active endpoint count and rho=A−component count. There
are no splits; the component count is1 both before and after.

Removed left minima and right maxima have NO complete cross
inversions and are at the END of their respective sorted Phi indices.
Removing them changes no remaining weight. Consequently for every
candidate color,

    CmpPhi(x)=Phi_full(x),
    CmpPhi(T_e x)=Phi_full(T_e x).

There is no recomputation loss to estimate or assume away. This is
the point that lets the argument handle an arbitrary fixed scale a
on CmpPhi, instead of404's coefficient1-only claim.

## Suppressed Phi payment for the active triangular block

At ANY numeric threshold,397's global c_n=max(p_n,q_n) is at least
M+2. Before active ranks, p_n=T; after active ranks, q_n=T. During
the active interleaving the M high left U_t and two B anchors, and
the M low right D_s and two Z anchors, give p_n,q_n>=M+2.

An active inverse A_i--R_j has rank distance2(i−j)+1, so its exact
single-Phi drop obeys

    delta_(i,j)<= [2(i−j)+1]/(M+2).

Summing these edges yields at most

    S_m=m(m+1)(2m+1)/(6(M+2)).

Every OTHER inverse edge has rank distance<=2T−1, hence drop at most
2T/(M+2)<=4 because M>=m. Therefore the TOTAL Phi drop summed over
ALL effective candidate colors has the rigorous upper

    sum_e Delta_e CmpPhi <= S_m+4K.

Each selected color pays one exchange and has zero batch rebate.
For the candidate Psi=a CmpPhi+C rho, a,C fixed finite nonnegative,

    sum_e [1−Psi(x)+Psi(T_e x)]
      >= E_m−a(S_m+4K)−2C T.

We dropped the nonnegative K fee on the right, so the inequality is
conservative, not an independently maximal fee combination.

## A concrete all-size divergence choice

Take m=s²,M=s³ for integer s>=2. Then E_m is Theta(s^4), while
S_m,K,T are all O(s³). Thus the displayed sum is POSITIVE for
all sufficiently large s, for EVERY fixed finite a,C. Dividing by
the actual number E of active colors gives positive expected
one-step fee-minus-potential-drop at the initial state.

An explicit bound avoids an implicit asymptotic choice: for s>=2,
S_m<=s³, K<=8s³ and T<=2s³. Hence

    sum_e [1−Psi(x)+Psi(T_e x)]
      >= (1/2)s^4−(33a+4C)s³ >0

whenever s>66a+8C. This proves failure of EVERY fixed scaling,
including a>1 which404 explicitly left unexcluded. The same proof
applies to a CmpPhi+C A, since Delta A=Delta rho here. A constant
offset or a term invariant under all these single-color transitions
cannot repair the deficit.

The statement does NOT exclude nonlinear local weights, a changing
coefficient, an internal rank decomposition, deferred multistep
payment or an initial-only expected-cost comparison. It is a one-step
martingale/supermartingale method barrier with specified state variables.

## A proved linear actual expectation on the SAME input

194's conditional harmonic theorem gives a genuine cost upper:
left degrees are T for each B anchor, i+3 for A_i, and2 for U_t.
Thus under the SAME uniform color word,

    E_COLOR W <= 2h_T + sum_(i=0)^(m−1)h_(i+3) + M h_2
              <= 2h_T + m h_(m+2)+(3/2)M.

For m=s²,M=s³ this is O(M)=O(T), even though the fixed-scaling
component Phi candidate has a positive initial deficit near1 per
effective color. This is not inferred from finite Monte Carlo.
It follows from the already proved conditional degree drift applied
to the literal fixed-role graph. No active background is frozen.
The deterministic all-edge fee bound may be quadratic in m; no
general deterministic linear statement is made.

The obstruction is local competition hidden inside a connected
component, not a large total expectation. The two anchors stop
endpoint retirement and component separation from cheaply recognizing
the high/low rank pools. Connectedness and fixed stock multipliers
therefore do not retain the right rank scale for local payment.

## Literal ordinary macro embedding and proof scope

For n=2T participants, assign the ordinal r in the coordinate order
above q_r=2n r²+r, H=q_(n−1)+1. Put each left/right participant at
its own side coordinate q_r. Positive differences are pairwise
distinct: modulo2n determines r−t in1,...,n−1 and then the quotient
determines r+t. Thus every available participant edge gets a unique
legal macro color, and its availability is exactly the coordinate
ordering described above.

Shift participant ranks by H−T. Fill every other left slot with the
lower ranks0,...,H−T−1 and every other right slot with upper ranks
H+T,...,2H−1. Dummies are permanently ordered and inert. Every
standard insertion pass H+d has chains of length at most2. A full
uniform macro color permutation restricts to uniform effective edge
colors, preserving the exact conditional law and all true fees.

The independent verifier recomputes each actual component graph and
Phi after a literal numeric swap, then crosschecks Phi by direct
ranked pairs and threshold sums. It checks all candidate edges at
bounded parameters, retirement/connectivity, the explicit inequality,
and small literal ordinary insertion embeddings. The all-size result
comes from the two-anchor invariants and algebra, not extrapolation.
Main matching bounds and secondary uniform-INPUT expected TOTAL
NlogN remain OPEN/ACTIVE. This family uses WORD randomness and does
not supply a sparse all-N total-time sorting schedule.

Completed audit: six connected parameter states,527 complete numerical
single-color transitions with connectivity/retirement and pair versus
threshold Phi;two literal unique-difference macro embeddings and57
standard insertion transitions. Five larger exact INITIAL threshold
sums confirm positive unit-coefficient deficit at s12 and positive
coefficient2 deficit at s32; their post-component equality uses the
proved anchor invariant, not independent replay of all large post-states.
Thirty explicit fixed-(a,C) choices test the divergence inequality.
All final checks passed. The all-size result is the symbolic bound above.
