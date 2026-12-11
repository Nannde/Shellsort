# Weighted spectral selection forces actual source disagreement through retained inversion edges

2026-10-11. Independent agent 61 analytic result. This is an actual-support interface for one initialized lex-residue source. It uses retained ordered edges, not the sum of positive boundary widths. No manuscript, index, old verifier, or frozen audit is edited. No Lean claim.

## 1. Source and an exact ordered-support interface

Let g>=3, gcd(lambda,g)=1, 1<=lambda<g, and initialize distinct keys x_i in the lexicographic order ((lambda i mod g),i), 0<=i<N. Rank compression is permitted once: comparisons and equality of original tokens are unchanged. Let y be the actual state after a complete prefix containing every gap in lists G_k. Complete sorting preserves previously attained gap-sortedness. Thus y_i<y_(i+v) for every executed old gap v and every i+v<N. Define the actual final disagreement set

    D={i:y_i != x_i}.

For each old gap put

    A_v(x)=#{0<=i<N-v:x_i>x_(i+v)}.

Every such source inversion edge has an endpoint in D: otherwise its two unchanged keys would still be reversed in y. Therefore D is a vertex cover of the ORIGINAL source inversion graph. This assertion uses the actual final state; it does not assume the source survived a pass, identify a width envelope with support, or sum site changes over time.

For nonnegative weights p_v with sum p_v<=1, a physical vertex is incident to at most two v-edges for each v. Counting the covered edges gives the exact deterministic interface

    2|D| >= sum_v p_v A_v(x).                              (AS1)

Arbitrary additional prefix passes, including every mandatory anchor, are allowed. Only retained sortedness is used.

There is also a stronger ordered subsequence interface. For each v-chain C let LIS_x(C) be the maximum number of original keys in strictly increasing physical order. Since the unchanged sites in C must be increasing in y,

    |D| >= N - sum_(v-chains C) LIS_x(C), for EVERY old v.  (AS2)

This is a necessary inequality, not an assertion that separate per-gap minimizing repairs can be combined into one reachable state. AS1 retains weighted edge incidence across all gaps without claiming such compatibility.

## 2. Exact source inversion count and the physical endpoint correction

Write a_v=lambda v mod g in {0,...,g-1}. An adjacent v-edge is reversed precisely when lambda i mod g lies in [g-a_v,g); when a_v=0 the second coordinate increases and no reversal occurs. Every full g-period of starting positions contains exactly a_v reversals because lambda is invertible modulo g. Consequently

    A_v(x)>=a_v floor((N-v)/g)
            >=(N-v)a_v/g-a_v.                            (AS3)

For any subset T of old gaps, use p_v=w_k/|G_k| on v in G_k intersect T and zero elsewhere. Define

    M_T=sum_(v in T) p_v a_v/g.

If N-v>=epsilon N for every retained v in T, AS1-AS3 yield

    |D| >= epsilon N M_T/2-g/2.                           (AS4)

The -g/2 correction is finite and deliberately coarse: sum_T p_v a_v<=g. AS1 and AS3, with the actual N-v for each gap, remain useful without a uniform clearance condition. A gap arbitrarily close to N cannot be charged as though it had N available edges.

## 3. The spectral interface and a padded-window theorem

Use the registered definitions at a dyadic base S>=g:

    t=2 sqrt(ln ln S), delta=exp(-t),
    b=floor(t/(4 ln 2)), Z=sum_(k=0)^b 2^(-k)/(k+1)^2,
    w_k=2^(-k)/((k+1)^2 Z),
    F(u)=sum_k w_k average_(v in G_k) sin^2(pi u v/S),
    G_k subset [2^k S,2^(k+1)S), F(u)>=delta (1<=u<S).

The window must actually be tested and executed before the state y; the fixed cutoff and fitting condition 2^(b+1)S<=P=2^floor(log2 N) are retained. Set C=S mod g and use the admissible nonzero character u=lambda floor(S/g). The exact phase identity is

    uv/S=integer+a_v/g-(lambda C/g)(v/S).

The same elementary bound as the positive-phase-budget note, pi^2<10 and (z-w)^2<=2z^2+2w^2, gives for any T

    F_T(u)<=20 sum_(v in T) p_v(a_v/g)^2+R_T,
    R_T<=160*2^b(lambda C/g)^2.                           (AS5)

Assume the controlled residual condition

    160*2^b(lambda C/g)^2<=delta/2.                        (AS6)

Since 0<=a_v/g<1, its square is at most itself. Applying AS5 to all gaps gives M_all>=delta/40. If, in addition, 2^(b+1)S<=(1-epsilon)N, then AS4 proves

    |D|>=epsilon N delta/80-g/2.                          (AS7)

In particular a half-padded window gives |D|>=N delta/160-g/2. This theorem allows arbitrary regular gap distributions. It proves actual final disagreement, not cumulative traffic.

## 4. Removing physical padding for the registered central-cell selection

For this section require the actual registered central-cell geometry, not merely a distinct set or WS. In band [B,2B), r points occupy the r different cells with endpoints

    c_j=B+floor(jB/r), 0<=j<=r;
    c_j+ceil((c_(j+1)-c_j)/4)<=v_j
       <=c_j+floor(3(c_(j+1)-c_j)/4).

This is exactly C1 of scratch-agent-coset-quasiuniform-long-insertion-61.md, with its phase upper endpoint M=2B. The verifier for the frozen frequency-two word uses the same integer endpoints. No randomness or uniform distribution inside a window is required.

For any 0<epsilon<=1/2, remove gaps v>(1-epsilon)N. Lower bands cannot meet this suffix: their gaps are <B_top<=N/2. In the top band [B_top,2B_top), a cell containing a removed point must have right endpoint greater than (1-epsilon)N>=2B_top(1-epsilon). The integer floor formula shows that at most 2epsilon r_top+2 cells qualify. Hence the TOTAL weighted mass removed is

    tau<=w_b(2epsilon+2/r_top)<=2epsilon+2/r_*,
    r_*=min_k r_k.                                       (AS8)

This bound is a deterministic occupancy statement, not a spectral or actual-mixing theorem. The proof even allows any point in each half-open cell; the central restriction only ensures its selected point lies strictly below the cell's right endpoint.

Above the registered cutoff, use t>=64 and

    r_*>=64 exp(t^2/4)/t^2>=16 exp(t)=16/delta.

For the second inequality, t^2/4-t-2ln t+ln4>=0: ln t<=t and t>=64 give t^2/4-3t+ln4>0. Choose epsilon=delta/16. AS8 gives tau<=delta/4. Each sine-square is at most one, so the retained good-gap energy is at least 3delta/4. Combining this with AS5-AS6 gives

    sum_(good v) p_v(a_v/g)^2>=delta/80,
    M_good>=delta/80.

Now every good gap has N-v>=epsilon N. AS4 proves the main actual-support theorem

    |D| >= N exp(-2t)/2560-g/2.                           (AS9)

Only the original full fitting condition is required. In particular this does not lose the theorem when the spectral top band lies immediately below P=N. The cells and registered r_* lower bound, not an assumed physical padding, supply the endpoint control. For arbitrary distinct regular lists without the central-cell occupancy hypothesis, AS9 is not established; AS1-AS7 remain valid.

## 5. Application to the section260 arithmetic regime

Fix lambda=2, g=2^m-5, M=2^n with m^2<=n<m^2+g and M=5 mod g; q is the registered first central gap, N=mq, 3M/4<=q<M. Suppose an older regular window S=2^j M is actually tested, entirely executed, fitting, and has the registered central geometry. If that window satisfies WS, AS6 holds eventually by the arithmetic sufficient condition B11 of the positive-phase-budget note. More explicitly its fixed-data check uses lambda=2,C0=5 and the sufficient inequality 640*4*25*m^3<=2^m.

The frozen arithmetic bounds give t(S)<2sqrt(m+1), uniformly over fitting j. Therefore AS9 gives

    |D|/N >= exp(-4sqrt(m+1))/2560-g/(2N).                (AS10)

This is much larger, eventually, than the source-specific sparse-support upper used in section260:

    |D|/N<=140 m(ceil(log2 m)+1)(1/g+1/N).

Indeed g grows as 2^m whereas exp(4sqrt(m+1)) is subexponential in m, and N>=3m*2^(m^2)/4 makes g/N negligible even relative to exp(-4sqrt(m+1)). These comparisons are analytic limits, not finite materializations.

Thus a WS-certified central-cell older window in this regime cannot leave the frequency-two lex source with the section260 exponentially sparse ACTUAL disagreement. This statement does not merely rule out a particular width proof: any actual complete prefix retaining such a window must satisfy AS10. It does not assert that every parameter row has a fitting above-cutoff old window. If no such window is tested, no AS9/AS10 conclusion follows.

The actual trajectory in section260 remains valid in its stated uncertified class. The finite-coset note already rejects its zero-coset regular selections as certificates; AS9 adds a different interface for modified selections that DO pass WS, without assuming their changed sites form a boundary band.

## 6. What this resolves and what remains open

The gap between the summed positive width H and the actual final changed set is bridged quantitatively for these central-cell, controlled-residual windows: AS9 concerns the actual same-input state after the full prefix. It gives a lower bound of order N delta^2, which tends to a vanishing fraction of N; it does not prove a positive constant fraction of sites changed.

No bound on the location or rank orientation of changed tokens follows from AS9. In particular |D| being large does not make W_q(y) small, prove a useful ordinary I_d net drop, or establish a full-word cost bound. The source-edit estimate W_q(y)>=W_q(x)-|D|(ceil(N/q)-1) is a lower bound with an error term; inserting a LOWER bound on |D| cannot reverse it into a cost upper bound. The section242 same-input costly certified words also prevent a properties-only O(B) conclusion. A new rank/residue transport or actual-history packing theorem is still needed for those stronger conclusions.

## 7. Audit scope and frozen dependencies

Run python verify_agent_actual_support_spectral_61.py. The audit verifies AS1-AS4 on actual same-source prefixes, the per-gap LIS interface AS2, exact periodic inversion counts, exact rational suffix-cell occupancy, and conditional rational phase-moment implications. Small raw spectral examples execute complete prefixes and numerically check characters; they do not claim to exceed the unspecified fixed cutoff. Registered t>=64 and the section260 eventual separation are proved analytically above. No astronomical arrays, random existence proof, or actual cost-lowering theorem is asserted.

The verifier hashes the manuscript, README, ledger, both requested spectral notes, and the relevant frozen geometry/source/verifier/audit dependencies before and after its work. It writes only its own new audit file; equal pre/post hashes establish the read-only boundary of that run. The audit saves stable frozen dependency hashes and a within-run read-only boolean for the parent-maintained manuscript/indexes; their volatile content hashes are omitted so subsequent parent registration does not invalidate exact reruns.

The completed audit checks 264 actual prefix states, 3,535 original source inversion edges, 770 retained per-gap LIS constraints, 11,320 exact periodic inversion counts, 500 rational physical suffix-cell cases, and 36 rational moment implications. Six small actual full-band spectral prefixes have exact full-band sine energy 1/2 (numerically checked at all characters) and explicit actual disagreement counts; their width-one cells do not meet C1's central-quarter window requirement and they are not claimed above the registered cutoff. Seven high-precision registered-rstar logarithm checks and four exact conditional section260 separation certificates (m=256,512,1024,2048) pass. The cutoff/central-cell theorem and eventual separation come from the analytic proof, not these finite diagnostics.
