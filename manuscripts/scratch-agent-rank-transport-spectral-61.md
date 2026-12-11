# Retained ordered edges force actual rank L1 transport under the weighted certificate

2026-10-11. Independent agent 61 continuation after freezing the actual-support note/verifier/audit. The new theorem concerns the same initialized lex-residue source and its actual complete-prefix state. It gives a lower bound on rank-value transport at physical positions. It gives neither a physical token-displacement bound nor a single-q/full-word cost upper. Main manuscript and all frozen files remain untouched. No Lean verification.

## 1. Definitions and exact retained-edge transport

Fix N, g>=3, gcd(lambda,g)=1 and 1<=lambda<g. Initialize ONCE the permutation x of ranks 0,...,N-1 obtained by ordering sites by (sigma_i,i), sigma_i=lambda i mod g. Let y be the actual permutation after a complete prefix containing all old gaps in the spectral lists. Define

    T_rank(x,y)=sum_(i=0)^(N-1)|x_i-y_i|.

This compares original and current rank VALUES at the same physical sites. Tokens retain their intrinsic ranks throughout. It is not the physical displacement sum over tokens, and it is not the global footrule of y relative to the identity permutation.

For an old gap v, write

    S_v(x)=sum_(0<=i<N-v, x_i>x_(i+v))(x_i-x_(i+v)),

the sum of original adjacent-v inversion rank spans. Complete passes retain previous gap-sortedness, so y_i<y_(i+v). On any original reversed edge,

    x_i-x_(i+v)<=|x_i-y_i|+|x_(i+v)-y_(i+v)|.             (RT1)

Indeed insert y_i-y_(i+v)<0 between the two endpoint changes. For any nonnegative old-gap weights p_v with sum p_v<=1, a site has at most two incident v-edges for each v. Sum RT1 to obtain the exact actual-history interface

    2 T_rank(x,y)>=sum_v p_v S_v(x).                      (RT2)

The inversion edges and their rank spans refer to the original ONE source; their constraints refer to sortedness of the actual ONE current state. Additional complete passes and every mandatory anchor are allowed. No transported token is charged to a separately invented stage input.

## 2. Finite color fibers and a rigorous span correction

Let n_c be the number of sites of original color c. Invertibility of lambda implies n_c belongs to {floor(N/g),ceil(N/g)}. The exact original compressed-rank formula is

    x_i=sum_(c<sigma_i)n_c+floor(i/g).                    (RT3)

The ordinal floor(i/g) is exact, even for an incomplete last period: each color occurs at exactly one physical residue modulo g.

Set a=lambda v mod g, alpha=a/g, L=N-v. A source adjacent-v edge is inverted precisely when sigma_i>=g-a; a=0 gives no inversions. In a full g-period of possible start sites there are exactly a such edges, hence its count A_v obeys

    A_v>=a floor(L/g)>=L alpha-g.                         (RT4)

For an inverted edge the original color difference is g-a. RT3 yields

    x_i-x_(i+v)>=floor(N/g)(g-a)-ceil(v/g)
      >=N(1-alpha)-(g-a)-ceil(v/g).                       (RT5)

Use RT4 on the nonnegative leading coefficient N(1-alpha), and A_v<=L on the correction. This gives the gap-specific finite estimate

    S_v(x)>=LN alpha(1-alpha)
      -Ng(1-alpha)-L[(g-a)+ceil(v/g)].                    (RT6)

The right side may be negative; the inequality remains valid. Nothing assumes a positive per-edge lower correction. In particular no multiplication of RT4 by a potentially negative expression is used. Since L<N, ceil(v/g)<=N/g+1, and 0<=a<g,

    S_v(x)>=LN alpha(1-alpha)-2Ng-N^2/g-N.               (RT7)

RT7 is deliberately coarse and uniform over all old gaps. It explicitly keeps the finite-fiber error, including the i/g ordinal contribution. Replacing the source by the continuum color score N sigma/g would miss these terms.

## 3. Weighted spectrum controls the circular phase product

Use exactly the actual-support note's registered window hypotheses: S>=g is dyadic, old regular lists G_k subset [2^kS,2^(k+1)S),

    t=2sqrt(ln ln S), delta=exp(-t), b=floor(t/(4ln2)),
    w_k=2^(-k)/((k+1)^2 Z), Z=sum_(k=0)^b2^(-k)/(k+1)^2,
    p_v=w_k/|G_k|,
    F(u)=sum_v p_v sin^2(pi u v/S)>=delta (1<=u<S).

The full window is genuinely tested above the registered cutoff and executed before y; 2^(b+1)S<=P=2^floor(log2 N) is imposed. Put C=S mod g and u=lambda floor(S/g), an admissible nonzero tested character. For alpha_v=(lambda v mod g)/g, the exact character identity is

    uv/S=integer+alpha_v-r_v,
    r_v=(lambda C/g)(v/S).

Here a new inequality is needed; alpha^2 from the old width lemma cannot merely be renamed alpha(1-alpha). For 0<=alpha<=1,

    sin^2(pi alpha)<=pi^2 min(alpha,1-alpha)^2
                        <=10 alpha(1-alpha).

Also |sin(pi(alpha-r))|<=|sin(pi alpha)|+pi|r|. Squaring and using (A+B)^2<=2A^2+2B^2 proves

    sin^2(pi(alpha-r))<=20alpha(1-alpha)+20r^2.            (RT8)

For any subset of gaps, its weighted residual term is at most that for the full window, bounded by

    R_round<=160*2^b(lambda C/g)^2<=delta/2.               (RT9)

The last controlled-residual hypothesis is stated explicitly. It is not inferred merely from WS or positive phases.

If every old gap has physical clearance N-v>=epsilon N, RT8-RT9 give sum p_v alpha_v(1-alpha_v)>=delta/40, and RT2/RT7 give the arbitrary-distribution padded theorem

    T_rank(x,y)>=epsilon N^2 delta/80
                         -Ng-N^2/(2g)-N/2.              (RT10)

## 4. Actual rank transport without additional physical padding

Require the registered central-cell geometry and counts used in the frozen actual-support theorem. In each band [B,2B), exactly one regular point lies in each cell with endpoints B+floor(jB/r). Registered central-quarter windows lie strictly inside their cells. Above the fixed cutoff,

    t>=64, r_*>=64 exp(t^2/4)/t^2>=16/delta.

Trim gaps v>(1-epsilon)N, epsilon=delta/16. The exact suffix-cell lemma AS8 of the frozen note proves removed weighted mass tau<=2epsilon+2/r_*<=delta/4. Lower bands cannot enter the suffix; only the top band contributes. This uses its intersection length at most 2epsilon B_top, even if physical N is much larger than 2B_top.

Thus good-gap spectral energy is at least 3delta/4. RT8-RT9 imply

    sum_(good gaps) p_v alpha_v(1-alpha_v)>=delta/80.

Every good gap has L=N-v>=epsilon N. Apply RT7 to the original good edges, whose weights still sum to at most one, and then RT2. The result is the finite actual transport theorem

    T_rank(x,y)>=N^2 exp(-2t)/2560
                           -Ng-N^2/(2g)-N/2.             (RT11)

This is an actual final-state lower bound. It survives the whole executed prefix and arbitrary intervening anchors because retained ordered edges survive. For general distinct old-gap sets without central-cell occupancy, only the padded RT10 and exact RT1-RT9 are established; the missing padding cannot be silently dropped.

## 5. Fitting gives a stronger polynomial corollary in the section260 scales

Use lambda=2, g=2^m-5, M=2^n=5 mod g, N=mq with 3M/4<=q<M, and an older spectral base S=2^jM. Assume such a completed older window actually exists, is tested, has central-cell geometry, satisfies WS, and satisfies controlled residual. The existing arithmetic B11 for fixed lambda=2,C0=5 gives the residual eventually; it is enough that 64000m^3<=2^m with its other stated arithmetic prerequisites.

Fitting alone gives

    2^(b+j+1)<m,
    t<4ln2(b+1)<4ln m,
    exp(-2t)>m^(-8).                                    (RT12)

The floor profile b=floor(t/(4ln2)) supplies the first strict t bound. This does not need the upper restriction on n. Consequently RT11 implies

    T_rank(x,y)/N^2>1/(2560m^8)
                                  -g/N-1/(2g)-1/(2N).    (RT13)

Since g is exponential in m and N>=3m*2^(m^2)/4, the finite correction is o(m^-8). In particular, eventually any such certified actual state has T_rank(x,y)>N^2/(5120m^8).

The same fitting argument strengthens the PREVIOUSLY FROZEN actual-support AS9 directly:

    |{i:y_i!=x_i}|/N>1/(2560m^8)-g/(2N).                 (RT14)

This is a new corollary here; the old note's AS10 and frozen audit are not edited. RT14 is stronger than the exp(-4sqrt(m+1)) arithmetic estimate in that old note. It still tends to a vanishing fraction, and neither RT12 nor RT14 asserts nonvacuity or above-cutoff eligibility of an old window for every parameter row.

## 6. Interpretation and cost boundary

RT11/RT13 quantify compulsory change in the original rank/residue assignment beyond the mere number of changed sites. They do not specify where the transported ranks go, prove a residue-local transport capacity, or bound the remaining q-chain inversion count. The actual current array can even be globally sorted, in which case its footrule and every future q-cost vanish while T_rank(x,y) remains large.

One can relate this endpoint rank transport to paid rank spans: implementing each insertion shift as an adjacent swap along its gap changes position-value L1 by twice the exchanged rank span. Triangle inequality gives total paid span >=T_rank(x,y)/2. Since a rank span is at most N-1, this gives only the weak move lower W_prefix>=T_rank(x,y)/(2(N-1)); it gives no move upper. Successful comparison counts dominate insertion shifts, so the same weak lower is available there. No coefficient converts RT11 into an amortized upper or the ordinary I_d net-drop gate.

An exact finite example separates rank transport from physical token displacement. For x=(2,3,1,0), one complete gap-3 pass gives y=(0,3,1,2): T_rank=4 while the sum of physical distances moved by original tokens is 6. These quantities require different definitions even on actual complete passes.

## 7. Verification and freeze boundary

The new verifier checks exact source ranks/fibers, the individual inverted-edge span inequality, RT4-RT7 including nonpositive lower corrections, actual complete-prefix RT1-RT2, and the rational weighted implication constants. Sine inequalities are numerically audited at a dense finite grid only as diagnostic checks; their analytic proof is RT8. Exact integer certificates validate the conditional polynomial separation at finite m without constructing astronomical inputs or claiming tested-window existence.

Only the new rank-transport note, verifier, and audit are written. The old actual-support triple and other stable dependencies are hashed and recorded before/after; the parent-maintained manuscript, README, and ledger are only compared within each run and their volatile hashes are omitted from the saved audit.

The completed audit passes 5,285 exact source-gap cases and 54,079 original inversion spans, including 614 cases with a nonpositive floor per-edge lower bound; 600 actual prefix states and 20,361 individual retained-edge transport checks; 36 exact weighted-constant cases; 4,141 finite sine-grid diagnostics; and 5,756 exact profile/fitting implications. Four conditional polynomial arithmetic certificates at m=128,256,512,1024 pass for both the rank-transport error and the actual-support separation from section260. These finite rows do not assert that an above-cutoff fitting window exists at those parameters. The analytic theorem supplies the asymptotic conclusion; the actual orbits and integer arithmetic audit its interfaces.
