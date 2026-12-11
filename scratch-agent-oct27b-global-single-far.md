# A single higher-valuation donor gives exact B-fold row contraction

2026-10-27. A new actual OP variant, independent of the unchanged-OP
row-decay theorem RD. It proves the full conditional word, all real
parents, an exact integer row contraction and the acquired near-H table.
The proved complete fee remains O(n log^2 H). No asymptotic saving or
final matching bound is asserted; no frozen/shared file is changed.

## SF1. Original entry, coefficients and actual endpoint recurrence

Let H=2^h, h>=3. The ACTUAL entry at any ordinary finite length n holds
H and H+1. Choose 1<=t<=h, B=2^t, ell=B+3, a=ceil(log_3 ell), and
J0=ceil(h/t). The odd integer 3-B is invertible modulo H, including
t=1. Set c_0=1 and c_j=(3-B)^(-j) modulo H.

Initially q_(0,v)=2^v and G_(0,v)=2^v(H+1). These are genuine positive
multiples of the supplied H+1; they are not free near-H orders. For
each row j=1,...,J0 process v from h-1 down to zero. Put

    r=c_j 2^v modH,  r_next=c_j 2^(v+1) modH,
    r_far=c_j 2^(v+t+1) modH,  r_old=c_(j-1)2^v modH,
    k2=(2r-r_next)/H,
    kL=(ell*r-r_old-r_far)/H.

For out-of-range higher indices use r=q=G=0, a zero summand rather
than a new physical order. Define the actual new quotient and gap by

    q_(j,v)=max(1,ceil((q_(j,v+1)-k2)/2),
                  ceil((q_(j-1,v)+q_(j,v+t+1)-kL)/ell)),
    G_(j,v)=H q_(j,v)+r.                              (SF1)

At that request execute the entire real kernel

    3^(a-1)G_(j,v), ..., 3G_(j,v), G_(j,v).             (SF2)

All decisions depend on h,t and preceding arithmetic endpoints, never
on input values. This CHANGES OP's endpoints: OP used two copies of
G_(j,v+t); SF instead uses one actual G_(j,v+t+1). Its word is priced
directly below, without borrowing a direct-pass scan bound.

## SF2. Every parent is actual positive closure

The modular coefficient identity is

    ell*c_j=c_(j-1)+2B*c_j modH.

Thus the k's in SF1 are integers and k2>=0,kL>=-1. For the latter,
ell*r>0, and r_old+r_far<2H, so their integer quotient exceeds -2.
The recurrence guarantees

    2G_(j,v)-G_(j,v+1) in H Z_(>=0),
    ell*G_(j,v)-G_(j-1,v)-G_(j,v+t+1) in H Z_(>=0).

Both referenced current higher endpoints have REALLY completed their
own earlier kernels. The old endpoint is either a genuine initial
multiple or a completed previous-row endpoint. Consequently 2G and
ell*G are truly retained on the actual request entry.

Since ell and 3^a are odd and 3^a>=ell,

    3^a G=ell*G+[(3^a-ell)/2](2G)

is positively held. Each real kernel helper z has true 2z from 2G and
true 3z from its preceding helper or this initial identity. Every full
insertion pass is matching, so W_z<=floor(n/2), scans_z=(n-z)_+ and
C_z<=W_z+scans_z. Every helper is paid. The complete kernel consists
of G-multiples and ends at G; its endpoint is exactly the direct F_G
on the same pre-kernel input, also with unequal original runners.

## SF3. The ceiling residual and exact integer contraction

Let b=q-1 at actual in-range endpoints and put out-of-range residuals
equal to zero. As in RD, the next-parent branch minus one is at most
b_next/2. For the new single far parent put A=b_old+b_far. If far is
present, the odd numerator in SF1 is at most A+3, using kL>=-1.
Its ceiling minus one is therefore at most floor((A+2)/(B+3)).
When far is absent the numerator is still smaller.

For every nonnegative INTEGER A,

    floor((A+2)/(B+3)) <= A/(B+1).                    (SF3)

If the floor is k>=1, A>=k(B+3)-2>=k(B+1), and if it is zero the
bound is immediate. No additive ceiling error was discarded. Hence

    b_(j,v)<=max{b_(j,v+1)/2,
                 [b_(j-1,v)+b_(j,v+t+1)]/(B+1)}.      (SF4)

Let M=max_v b_(j-1,v) and Q=M/B. Descending v, all already processed
current higher/far residuals are at most Q. Then the next branch is
at most Q/2, and the odd branch is at most

    (M+Q)/(B+1)=Q.

Absent terms are zero and the same induction starts at the actual
top valuation. All new residuals are thus at most Q; because they
are integers,

    max_v b_(j,v)<=floor(M/B),
    max_v b_(j,v)<=floor[(H/2-1)/B^j].                 (SF5)

This is the exact B-fold row contraction. It requires no restriction
such as B>=2j+1, and it holds for fixed or growing t. In fact it reaches
the near-H table at min{j:B^j>H/2-1}, which can be slightly earlier
than the convenient J0=ceil(h/t). At J0, every q is exactly 1.

## SF4. Output and complete resources

The actual terminal array holds H and

    g_v=H+(c_(J0)2^v modH)<2H,    v=0,...,h-1.

Their 0/1 positive sums cover all H residues by multiplication of binary
digits by the odd unit c_(J0). Thus the actual conductor is at most
sum_v g_v-H+1<(2h-1)H+1. Reusing the existing DEC theorem on these
genuinely acquired gaps gives the all-theta ordinary Gaussian proxy

    V=1/4 sum_v[g_v^2-4^v] <=(h-1)H^2+H.              (SF6)

At every earlier actual row, the same theorem and SF5 give

    V_j<=(hH^2/4)[2+(H/2-1)/B^j]^2.                  (SF7)

All of these are statements about the real output at that checkpoint.
There is no input reset, free analytical execution or separate-input
maximum. All old orders persist across complete real passes.

At arbitrary original length n the entire conditional prefix has

    passes<=h J0 a,
    W<=floor(n/2)h J0 a,
    scans=sum_(actual z)(n-z)_+<=n h J0 a,
    C<=W+scans,
    TOTAL<=3n h J0 a=O(nh^2).                         (SF8)

The original H,H+1 acquisition remains an outer paid obligation; it is
literally executed and separately counted in the fresh reproduction.
The strong output alone supplies no loglog fee saving.

## SF5. Variable-row compatibility

SF1--5 apply with a different input-independent power of two B_j at
each real row, provided c_j=(3-B_j)^(-1)c_(j-1) modulo H and its far
index is v+log_2 B_j+1. The proof does not use a constant t in any
other place. Therefore

    max_v(q_(j,v)-1)<=floor[(H/2-1)/(product_(i<=j)B_i)]. (SF9)

Once that product exceeds H/2-1, every actual endpoint has quotient1
and SF6 follows. The full fee is at most
3nh sum_j ceil(log_3(B_j+3)); each row's physical helpers are retained.
This is a useful complete-output certificate for the root's separately
implemented variable-base/selector integration; that selector and its
own actual fee must be priced on its own word.

## SF6. Fresh independent reproduction

The companion `scratch-agent-oct27b-global-single-far.py` constructs
constant and variable-base words from scratch. It checks every rounded
recurrence, scalar contraction, exact positive parent, literal matching
insertion pass, exact F_G macro endpoint, final retained table, ordinary
second moment and hard displacement. Independent residue Dijkstra
checks its output semigroup. It imports no former audit or constructor.

Fresh completed audit: 862 parameter words through h=256, with
1,238,644 exact rounded arithmetic nodes; 6,002 ordinary histories,
56,550 real matching insertion passes, 19,170 exact F_G macro endpoints;
167,135 moves, 11,545,570 key comparisons and 11,380,506 scans. The
original H,H+1 acquisition costs TOTAL 12,235,669 separately. Fifteen
independent full output Apéry checks pass. Constant-base cases include
t=1,2,3 and growing t; variable cases include random complete lists of
different bases. All tests completed with exit0.

## SF7. Current joint-depth accounting and the remaining fee obligation

The new script additionally prunes a helper only when it is genuinely
in the current positive semigroup. Every actual surviving helper still
checks its real 2/3 parents. At h=16,t=4 this produces 135 actual passes
from the full 192-pass word, with row counts [47,41,30,17]. At h=14,t=3
it produces 125 from 210; at h=12,t=3 it produces 88 from 144. These
finite actual words retain the proved output table. Their counts are
not extrapolated to an asymptotic saving.

For the variable-base certificate SF9, simply choosing different bases
cannot improve the displayed uniform bound by itself: if their product
exceeds H/2-1, then

    sum_j ceil(log_3(B_j+3)) >= log_3 product_j B_j
                                  > log_3(H/2-1).

This only concerns that all-helpers worst-count formula. It is NOT a
lower bound on actual word cost: true held-helper omissions, a paid
direct endpoint, or a joint same-input move argument can give a smaller
fee and must be analyzed separately. The useful new output contraction
permits those selector/fee routes without a geometric-root-output gap;
it does not supply their missing depth sum.
