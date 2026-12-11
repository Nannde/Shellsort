# Sharp worst-case leading costs of the complete dense binary anchor word

2026-10-28. Root completion of the algebra lane's exact binary coefficient
fold BF. This gives matching leading terms for ONE explicit all-N word,
with a single ordinary input attaining them through its whole history.
It does not determine the optimum over all fixed Shellsort schedules.

Dependencies: RG's genuine shared2/3 parents and BF's exact coefficient
fold, in `scratch-agent-oct27-algebra-global-parent-shared-digital-grid.md`
and `scratch-agent-oct28-algebra-global-binary-coefficient-fold-history.md`.
Root independently derived the maximizing coefficients and checked BF's
carry and period-reduction arguments. No priority claim is made for
the gap support or for standard matching-pass comparison identities.

## DL1. The complete fixed word and universal upper

For each N>=2, take s=floor(log_2(N-1)),...,0 in decreasing order.
At row s execute the anchor2^s, followed by2^s+2^j for j=s-1,...,0,
omitting gaps>=N. Call the resulting word R_N. It ends in1 and sorts
every ordinary permutation. It has no input-dependent choices.

Every actual pass has its true doubled and tripled orders already held.
For the nonanchors use RG's positive identities

    2(2^s+2^j)=2^(s+1)+2^(j+1),
    3(2^s+2^j)=(2^(s+1)+2^j)+(2^s+2^(j+1)),

where the top j+1=s term is the held anchor2^(s+1). For anchors the
parents are the previous anchor and the preceding row's3*2^s. Missing
top parents are>=N and vacuous. Thus every pass is genuinely matching:
at most N/2 actual successful shifts occur.

Write p_N=|R_N| and G_N=sum_(g in R_N) g. Direct row counting gives

    p_N=(1/2)(log_2 N)^2+O(log N),
    G_N=O(N log N),
    scans(R_N)=N p_N-G_N.                         (DL1)

Indeed all rows below the largest one are complete, while the largest
row changes the count by only O(log N). Each row's gap sum is at most
(s+2)2^s, whose geometric sum is O(N log N). Hence

    max_x W(R_N,x)<=N p_N/2
                  =(N/4)(log_2 N)^2+O(N log N).   (DL2)

## DL2. One maximizing coefficient field also holds every earlier row

Choose m>=1, P=2^m and d_j=2^j. Put

    z_l=1+floor(2^(l+1)/3),
    gamma_j=2d_j z_(m-j),
    D=(1/2)sum_j gamma_j<=Pm,
    X_i=i+D-sum_j gamma_j bit_j(i mod P).          (DL3)

This is BF's zero-mean integer bijection. At a stageH=2^s, the scalar
coefficient z obeys the exact fold z->z when z<=2^(s-j-1), and
z->2^(s-j)+1-z otherwise. The chosen z_l satisfies

    z_l=2^l+1-z_(l-1),  z_0=1.

Consequently EVERY digit pass at rows m,...,1 is active, with P/2
entry inversions per original period; each intervening anchor also has
P/2. The initial anchorP is inert. There are

    T_m=m(m+3)/2                                  (DL4)

active passes, and their total periodic cost is P*T_m/2.

Crucially this source is compatible with the complete R_N, not only a
suffix starting at P. Since every gamma_j<=2P, adding a power-of-two
offset2^e<P increases at most ONE bit, while all other changed bits
decrease and only help the raw order. Therefore, for K>=2P a dyadic
multiple of P,

    X_(i+K+2^e)-X_i>=K+2^e-2P>0.

For e>=m the offset is a P multiple and is ordered by periodicity.
All anchors>=P are also held. Thus EVERY physical row above P in R_N
is initially sorted on this single source and remains inert. Their
comparisons and scans are still executed and charged.

## DL3. Finite ordinary realization with a sublinear boundary error

Let N0=P floor(N/P). Restrict the ORIGINAL X to0,...,N0-1 and rank it
once. Append an increasing block of the remaining N-N0 larger ranks.
This is one ordinary length-N input x_N. The two physical/rank blocks
remain separate under every complete pass: no inversion crosses their
boundary. The tail is inert, and the low block follows exactly the
restricted word. All higher rows just proved inert remain inert after
rank standardization and this append operation.

On the first N0 sites the original raw displacement is bounded by D.
Complete runner sorting preserves this envelope. The FD physical
locality argument gives exact finite/periodic entry agreement outside
a boundary of width4Dt after t earlier low-block passes. Every relevant
pass is matching, with its possible inverted partner at distance at
most2P. A central interval of complete P-periods therefore gives at
least N0/2-4Dt-3P actual successful shifts at each active pass. If this
number is negative the inequality remains trivially valid.

Summing the T_m active passes, including all their actual named keys,
and allowing the initial inert P-pass in t, yields the safe finite bound

    W(R_N,x_N)>=N T_m/2
                   -4D(T_m+1)^2-4P(T_m+1).       (DL5)

The error is O(P(m+2)^5). No per-pass maximizing input is selected;
BF's single original field supplies all the active entries. Finite raw
and standardized inputs have the same comparison history, so an absolute
rank offset near the boundary does not affect this move count.

For sufficiently large N put K=floor(log_2 N) and

    m=K-ceil(8log_2(K+2)).

Then m>=1, m=log_2 N-O(loglog N), and P<=N/(K+2)^8. In DL5 the
boundary error is O(N/(K+2)^3). Combining with DL2 proves

    max_x W(R_N,x)
       =(N/4)(log_2 N)^2+O(N log N loglog(N+2)).    (DL6)

For the finitely many smaller N the exact word is unchanged; constants
in the asymptotic error absorb that range. The construction works for
every sufficiently large N, not just multiples or a chosen subsequence.

## DL4. Actual key comparisons and scans, not a network surrogate

In a matching complete g-pass, every scanned key makes one initial key
comparison. A successful shifted key makes one additional failed key
comparison exactly when its swapped-to position is not a chain root.
Thus for that ACTUAL pass

    C_g=(N-g)+W_g-r_g,

where r_g is the number of its successful edges with left site<g.
There are at most g such root edges. Summing through R_N gives

    C(R_N,x)=scans(R_N)+W(R_N,x)-r(x),
    0<=r(x)<=G_N=O(N log N).                      (DL7)

Using DL1 and the same hard input x_N from DL5, as well as the universal
upper W<=Np_N/2, yields the matching leading terms

    scans(R_N)=(N/2)(log_2 N)^2+O(N log N),
    max_x C(R_N,x)=(3N/4)(log_2 N)^2
                              +O(N log N loglog(N+2)),
    max_x TOTAL(R_N,x)=(3N/2)(log_2 N)^2
                              +O(N log N loglog(N+2)).          (DL8)

TOTAL means W+C+scans. The lower leading terms hold simultaneously on
the same original input, while the upper terms hold on all inputs.
The original high-row scans are included even though their moves vanish.

## DL5. Scope for the optimal-complexity research

This closes the leading worst costs of the dense B=2 anchor candidate.
It proves that its repeated digit activity can cost quadratically many
logarithmic-scale passes on a single input. MC's once-active power-clock
family was too narrow to control this wider coefficient class.

The result does NOT exclude a better gap family, does not establish a
matching lower for all fixed words, and does not contradict519's
fixed-word uniform-original-input mean bound. The sparse growing-radix
construction also has different scale transitions, so DL8 is not an
automatic lower for it. Any proposed general residual-digit potential
must nevertheless account for BF's real coefficient reactivation rather
than assuming that every digit is permanently retired after one pass.

Fresh independent verification
`verify_root_oct28_dense_binary_leading.py/.json` executes5912 exhaustive
small ordinary histories and four complete finite hard-source histories
at arbitrary lengths4099,8197,32773,65539. The latter execute439 actual
passes, including all earlier inert rows, and record931268 moves,
13147037 comparisons,12216063 scans and294 successful root edges.
The exact C=scans+W-root identity is checked on every real matching
pass; all full outputs are sorted. The displayed finite lower DL5 is
checked separately. No old verifier main or frozen output is rerun.

The algebra lane independently reviewed DL1--8, including the same
original source's higher orders, the finite ordered tail, the boundary
error, and the actual comparison identity. No gap was found in that
review. The all-N asymptotic leading terms follow from the proof above,
not from these small-period examples or the finite sample maxima.
