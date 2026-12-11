# Hall-capacity competition has a linear initial bank

2026-10-19. Live joint/root route using an actual binary Hall capacity. Initial capacity is proved below. No favorable whole-color drift, fixed universal priority, or final Shellsort bound is asserted.

For the Ferrers fixed-role host (i,j), i<=j, fix a numeric cut v. Let P_j(v)=#{h<=j:L_h>=v}, D_j(v)=#{h>j:R_h<v}, including boundary cuts j=-1 and j=q-1. Define

    nu(v)=min_j [P_j(v)+D_j(v)].

The minimum equals the maximum matching size in the binary inverse graph: high source h and low sink j are connected exactly when h<=j. The prefix-high sources plus future-low sinks form a vertex cover at each j; the usual greedy matching/minimum-cut argument for the staircase host gives the converse. Root recorded this identification and the rightmost-minimizer monotonicity separately. Under a real matching containing F_v cross-v successes, every cover count decreases between F_v and 2F_v, hence nu also decreases between F_v and 2F_v. The capacity is measured on the ACTUAL same entry and update.

For source i at A=L_i define d_i=#{j>=i:R_j<A} and

    u_i=log(1+d_i/nu(A)),

with zero when d_i=0 (if d_i>0 then nu>=1). Define the mirrored sink fee using the numeric cut immediately above B=R_i and the number of prefix high sources. Let U be their sum.

## Initial source fee is paid by the smooth signed-clique row

Write n_j(A)=P_j(A)+D_j(A)+1 and

    T_i(A)=sum_(j>=i,R_j<A) 1/n_j(A),
    Xi=sum_i T_i(L_i).

The signed-clique notes prove Xi<=Pi<=2q on a vertically held entry L_i<R_i. We prove

    u_i <= log 2 + T_i(A).                                      HC1

If d_i<=nu(A), the fee is at most log 2. Otherwise let j* attain the capacity minimum. No minimizer can lie before i: for j<i, D_j(A)>=d_i, so its cover count is at least d_i>nu. Thus choose j*>=i.

At the physical cut immediately BEFORE i, the source's own high indicator has not entered, and all d_i low future sinks remain. Its capacity is at least d_i. Move this cut to j*. The capacity changes by +1 when crossing a high source, -1 when crossing a low sink, or 0 otherwise. At the column's own cut these two changes cannot both occur, since L_h<R_h. Every downward step at a low sink j>=i contributes 1/(new capacity+1)=1/n_j(A) to T_i. Upward excursions only increase the accumulated downward harmonic variation. Therefore

    T_i(A) >= H_(d_i+1)-H_nu,

and in particular T_i(A)>=log((d_i+2)/(nu+1)). A safe derivation can start from the cut AT i instead: own R_i>A, own high source contributes one, so its capacity is P_i+d_i>=d_i+1; the first possible downward step is later. Descending to nu gives the displayed harmonic bound exactly.

For integers d>=nu>=1,

    (1+d/nu) <= 2*(d+2)/(nu+1).

Indeed the difference after cross multiplication is nonnegative because d>=nu. Combining with the lower bound on T proves HC1. The distinction between the binary cover capacity and n=capacity+1 is necessary in this harmonic indexing.

Summing HC1 gives

    sum_sources u_i <= q log 2 + Xi <= (log 2+2)q.

The reflected argument uses the sink version of the same smooth signed-clique kernel, whose sum equals Xi by the signed rectangle telescoping. Therefore

    0<=U <= (2 log 2+4)q.                                      HC2

This is one current-entry quantity with actual Hall capacities, rather than independently optimized source/sink states. Its whole-color dynamics remain open.

## Why capacity loss is the remaining issue

For one source's own successful comparison A->B, d can shrink, while the relevant numeric cut itself changes from A to B and so does nu. Other successes can decrease nu(A) without changing this source or its eligible degree, increasing its fee. Although every fixed-cut capacity is monotone, its reciprocal/log deficit can regenerate. A final proof must control these remote capacity deaths jointly with own service; replacing nu by a fixed global median population can lose local components and is not justified.

The exact Hall-cut path and principal-partition matching structure may provide a shared reserve. This note supplies the rigorously linear initial bound only and must not be read as claiming that nu shrink already pays moves.

## Exact-host locality and whole-matching decomposition

At a fixed numeric cut the complete Ferrers binary host is a chain graph: high-source neighborhoods are nested suffixes of the low sinks. All nonisolated vertices therefore belong to ONE component. Indeed for any two inverse edges, their earlier high source connects to their later low sink. It would be incorrect to import a generic bipartite-graph objection in which far nontrivial binary components independently depress or regenerate the global nu; that configuration cannot occur on this complete host. Ordinary inverse components can still be distinct, but at one fixed cut at most one can contain an edge. This structural locality is specific to the full Ferrers host and need not survive sparse support restrictions.

For one actual color let v_k be source k's actual output key. Evaluate at this value on ENTRY:

    d=d_k(v_k),  nu=nu(v_k),
    K=number of entry lower suffix sinks for k whose actual output >=v_k,
    r=nu_entry(v_k)-nu_output(v_k).

Then the actual post-color source fee is exactly log(1+(d-K)/(nu-r)), with zero if d-K=0. A positive surviving degree implies positive post capacity. Its entry-at-v minus post difference is exactly

    log[(nu+d)(nu-r)/(nu*(nu-r+d-K))]
      = log(1+K/(nu+d-K))
        - log(1+r*(d-K)/((nu-r)*(nu+d-K))).                    HC3

The first term is killed-degree credit and the second is capacity regeneration. If nu-r=0, necessarily d-K=0; handle that case using the original fee definition rather than the displayed division. Add the exact own-output service f_k(L_k)-f_k(v_k), then sum over all sources, and add the mirrored sink decomposition to obtain the exact whole-color change of U. This retains full batch rank loss r in [F_v,2F_v]; it does not linearize it into isolated-edge losses.

For an isolated own-source swap A->B, the binary graph at v=B is unchanged by that swap: both A and B satisfy >=B, while neither the old sink B nor new sink A satisfies <B. Its own suffix degree at B is also unchanged because the old sink B was not eligible. Thus its own output fee equals its ENTRY evaluation at B. This useful identity does not imply that the summed own-source service is positive: changing numeric cut can change nu, and the mirrored side or other credits may be essential.

## Canonical binary queue

At fixed v, scan physical columns from left to right. Each high L adds one pending source to a queue; each low R consumes one pending source if available, creating a match, and otherwise stays unmatched. Vertical L_i<R_i ensures the two events do not both occur at one column. The number of consumed sources is the exact maximum matching nu: greedily serving the earliest possible low sink cannot reduce any later matching opportunity in a chain graph. A canonical FIFO choice supplies an actual family of noncrossing-or-nested service arches (their geometric ordering depends on the queue convention); their cardinality, not an ordinary-key FIFO assumption, is what matters.

A real cross-v gate removes one high-source event and one later low-sink event from this binary event sequence. It removes between one and two units of maximum matching, consistent with the physical mincut proof. If one attempts a queue-entropy payment, the same ordinary gate changes the queue at every numeric cut between its two ranks. Independent queues or independently selected optimal matches at each cut cannot be substituted for this coupled update without an additional argument.

## Exact Abel expansion of all source-own service

Use integer ranks a=0,...,2q-1 and cuts v=a or a+1. Put d_i(v)=#{j>=i:R_j<v}, h_i(v)=log(1+d_i(v)/nu(v)), with h=0 at d=0. The source-own sum over ALL entry inverse edges is

    O_L = sum_i sum_(j>=i,R_j<L_i) [h_i(L_i)-h_i(R_j)]
        = sum_a sum_(i:L_i>a) d_i(a+1)*[h_i(a+1)-h_i(a)].       HC4

This is finite summation by parts, counting all eligible sinks at or below atom a. It does not assume favorable per-source or per-edge service.

At a source atom a=L_p, degrees d_i do not change while nu can drop by epsilon in {0,1}. Every surviving source i with L_i>a therefore has nonnegative h increment. If the drop occurs, source p was matching-essential and its own degree satisfies d_p(a)<=nu(a): otherwise a maximum matching after deletion leaves at least one of its more-than-nu neighbors free, and p could be rematched.

**Correction:** the final degree assertion and its rematching argument in the preceding paragraph are FALSE and are withdrawn. A star K_(1,m) has one matching-essential source, capacity one and degree m. Adding the deleted source back restores the matching rank by one, which is fully compatible with essentiality. Only the first two sentences (degree unchanged and surviving-source h increment nonnegative) are valid.

At a sink atom a=R_j, nu grows by epsilon in {0,1}, while d_i grows by one exactly for i<=j. If epsilon=0, every increment is nonnegative. If epsilon=1, writing n=nu(a) and d=d_i(a), its finite increment is

    i<=j: log[n*(n+d+2)/((n+1)*(n+d))],
    i>j:  log[n*(n+d+1)/((n+1)*(n+d))].                        HC5

The first can be negative only when d>n, while the second is negative whenever d>0. New essential sink j has prefix degree at most n+1, by the mirrored rematching argument. Zero-capacity terms are handled from the original h definition; when n=0 no surviving degree is positive.

**Correction:** the claimed prefix-degree bound for an essential sink is also FALSE and withdrawn, by the mirrored star. HC5 itself and its stated signs remain exact. The assertion about n=0 must also be used carefully: nu=0 implies no actual inverse EDGE, so a surviving source may have zero suffix degree, which is the only relevant zero-capacity case in h. It does not assert zero high or low population separately.

The expressions HC4--HC5 are exact. They identify the potentially unfavorable terms as capacity births, particularly sinks to the physical LEFT of a surviving source, rather than a false monotonicity of numeric Hall capacity. A source's individual own sum and an individual gate's two-endpoint own service can both be negative. No all-edge positive inequality is established here.

One possible analytic bookkeeping pairs a capacity rise n->n+1 with its later return n+1->n. For any source that survives the entire excursion, its degree is nondecreasing in the numeric sweep and the later reciprocal-capacity gain dominates the earlier loss. Sources removed inside the excursion require additional accounting. Essential AND nonessential removals may have high degree; the previously suggested low-degree charge is invalid. High-degree stars' real own service must remain in the ledger.

The correct essentiality test is POSITIONAL. Let J be the rightmost old minimizer of the physical cover count. Crossing source L_p subtracts one on the suffix j>=p, so nu drops by one iff J>=p. Crossing sink R_j adds one on the prefix physical cuts <j, so nu rises by one iff J<j. These conditions follow directly from the mincut update and do not impose a degree bound. The monotone Hall path can therefore track birth/death positions even for high-degree stars; whether that supplies a favorable excursion ledger remains open.

## Growing calibration: even all-source own service can be negative

This family concerns HC4, not the complete whole-color change of U. Let t,m be positive integers and put q=1+m+2t. The physical column order is one early source, m low-sink columns, t late high-source columns, then t middle-sink columns. Before rank compression use

    L = [2m+2t] + [2k : 0<=k<m]
        + [2m+2t+2+a : 0<=a<t] + [2m+a : 0<=a<t],
    R = [10m+10t] + [2k+1 : 0<=k<m]
        + [10m+10t+1+a : 0<=a<t] + [2m+t+a : 0<=a<t].

All values are distinct and every column is vertically held. Compressing ranks preserves every assertion. The inverse edges are exactly the early source to all m low sinks and all t middle sinks, and each of the t late high sources to all t middle sinks. Thus E=m+t+t^2.

Write A=2m+2t. At the cut A its capacity is t+1 and its degree is m+t. At low-sink value 2k+1, its degree is k and its capacity is one if k>0; the k=0 fee is zero. At middle-sink value 2m+t+b its degree is m+b and capacity b+1. Consequently its own contribution is exactly

    O_early = (m+t) log[(m+2t+1)/(t+1)] - log(m!)
              - sum_(b=0)^(t-1) log[(m+2b+1)/(b+1)].

The t late sources' combined own contribution is exactly t^2 log 2, by the central-binomial product identity. Hence

    O_L = O_early + t^2 log 2.

For fixed t and m tending to infinity, O_L/m tends to 1-log(t+1). Taking m sufficiently larger than t^2 and then growing t makes O_L/E arbitrarily negative. The literal live checker gives (t,m)=(4,100): O_L=-47.5289686673, E=120; and (8,500): O_L=-548.392267095, E=572.

The mirrored sink own contribution is also explicit:

    O_R = m log 2 + (t+1) sum_(b=0)^(t-1)
                       log[1+(t+1)/(b+2)] - t^2 log 2.

Thus even O_L+O_R, which keeps both exchanged endpoints but discards every remote degree/capacity change, has limiting ratio 1+log 2-log(t+1) as m tends to infinity for fixed t, and can be arbitrarily negative as t grows. This does NOT refute full U dynamics: when the early source falls to a low-sink key, many OTHER low sinks lose their unique inverse edge and their log 2 fee disappears. For (t,m)=(2,20), direct literal colors give U=19.3844045291, sum of actual whole-color decreases 146.336210603, E=26. The remote killed-edge credit is indispensable, rather than a presumed positive own-service sum.

The fresh checker `scratch_joint_acquisition_oct19b_hall_star_calibration.py` verifies the closed forms against literal physical-cut capacities and the actual complete color evaluator. No frozen verifier is involved.
