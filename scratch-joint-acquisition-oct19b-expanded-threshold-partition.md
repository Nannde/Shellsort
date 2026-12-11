# Expanded interval partition for the common threshold field

2026-10-19. Exact representation for the live Ferrers transport initial-bank problem. A later explicit balanced-field argument now proves the needed probability lower bound, as explained immediately below. This is not a final Shellsort estimate. No frozen registered file is changed.

**Subsequent closure of the initial-bank interface.** The proof in scratch-joint-acquisition-oct19b-balanced-threshold-initial-bank.md constructs ONE explicit nondecreasing field with logarithmic fee at most 2q. By E1, the probability that this particular field is a compatible transversal is at least exp(-2q). Therefore P_valid>=exp(-2q) and Z>=exp(-2q). The stronger speculative Z>=1 target is unnecessary for the initial estimate and remains unproved. The earlier exploratory paragraphs below record the path to this result; they must not be read as asserting that the initial-bank question is still open.

Let there be q columns with distinct numeric keys L_i<R_i, indexed from 0 to q-1. A threshold field t_i is nondecreasing in i and takes cuts between keys. Its logarithmic fee is

* if t_i<=L_i, log((1+d_i)/(1+m_i)), where d_i counts j>=i with R_j<L_i and m_i counts j>=i with R_j<t_i;
* if t_i>R_i, log((1+e_i)/(1+n_i)), where e_i counts j<=i with L_j>R_i and n_i counts j<=i with L_j>=t_i;
* zero otherwise.

The additional constant cost per erroneous column is at most Cq and is irrelevant to the existence of a linear logarithmic initial bank.

Independently for all columns, sample

    A_i uniformly from {-infinity} union {R_j : j>=i, R_j<L_i},
    B_i uniformly from {+infinity} union {L_j : j<=i, L_j>R_i}.

All 2q samples are independent. Always A_i<L_i<R_i<B_i. For every fixed common threshold field t, exactly

    exp(-fee_log(t)) = Pr[ A_i<t_i<=B_i for every i ].                 (E1)

Indeed, on an HL erroneous column only the A condition is restrictive and it has probability (1+m_i)/(1+d_i). On an LR erroneous column only B is restrictive with probability (1+n_i)/(1+e_i). On a correct column both conditions hold surely. Multiplication is justified by independence across all sampled variables, including A_i and B_i in the same column.

Let F be all nondecreasing cut fields; |F|=binom(3q,q) with the usual 2q+1 cuts. Then

    Z := sum_(t in F) exp(-fee_log(t))
       = E[ number of nondecreasing transversals through (A_i,B_i] ]. (E2)

In particular, if P_valid is the probability that these random intervals admit a nondecreasing transversal, then Z>=P_valid and

    min_t fee_log(t) <= log |F| - log P_valid.                       (E3)

Thus P_valid>=exp(-Cq) proves a linear initial bank. The explicit balanced field now gives C=2; see the closure paragraph above.

The exact feasibility condition is

    A_i < B_j for every i<=j.                                      (E4)

Necessity follows from A_i<t_i<=t_j<=B_j. Sufficiency follows by taking the smallest cut strictly above max_(k<=i) A_k; this is nondecreasing and lies at or below B_i. Sentinel and distinct-key conventions remove boundary ambiguity.

Every violation A_i>=B_j with i<=j lies on an actual forward inversion: L_i>A_i>=B_j>R_j. Therefore the obstruction graph is contained in the transitive relation i<j and L_i>R_j. This observation retains the common-field constraint; separately minimizing the two sides would not imply (E1)--(E4).

The feasibility event is increasing in all coordinates -A_i and B_i. Product-measure positive association is valid, but multiplying the q^2 pairwise constraints only gives a potentially quadratic exponential loss. It does not prove (E3) with a linear loss.

A common global threshold is insufficient: take many rank-disjoint, spatially increasing blocks, each internally reverse ordered and of growing size. Any constant threshold lies inside at most one numeric block, leaving almost every other block entirely on one side with logarithmic fee Theta(block_size log block_size). A varying nondecreasing field can choose one suitable threshold inside each block.

Possible constructive bridge, currently unproved: low-alpha quantiles of A_i and high-alpha quantiles of B_i might admit a common monotone transversal after deleting O(alpha q) difficult columns, with a compatible weighted construction over alpha. A pointwise constant-ratio transversal is false: two difficult columns can share large disjoint predecessor/successor context populations. Any future proof must count the context or integrate its cost, rather than silently impose all local median conditions.

## Exact scope of endpoint-ideal simplifications

The correct L/R endpoints selected by a field form an independent set of the inversion bipartite graph. Conversely any such independent set can be extended to some endpoint dominance ideal: take the lower closure of selected correct L endpoints, which cannot swallow a selected correct R without creating an original inversion edge. This establishes feasibility of the selected correct labels, not an upper bound for the logarithmic fee after extension.

There are two separate losses in replacing the field by its endpoint classification. First, completing an ideal can create extra correct endpoints and thus remove some erroneous competitors. Second, even for a fixed endpoint classification, changing t_i can cross a remote endpoint R_j or L_j and change the denominator at column i without changing any endpoint's classification at its own column. The actual HL denominator counts R_j<t_i, whereas the relaxed error-neighbor count only asks R_j<t_j. For j>=i the latter is an upper bound on the former. The analogous statement holds on the LR side.

For comparison only, the relaxed inversion-graph problem has a linear expected logarithmic fee under a uniform independent set. Conditional on the selected correct L vertices, each allowed R vertex is independently selected correct with probability 1/2; forbidden R vertices are erroneous. At an erroneous L vertex of degree d, its erroneous-neighbor count therefore dominates Binomial(d,1/2). The elementary identity E[1/(1+Binomial(d,1/2))]<=2/(d+1), followed by Jensen, bounds its expected logarithmic deficit by log 2. The mirrored argument handles R. This does not pay the actual field: replacing its denominator by the larger relaxed neighbor count decreases the fee.

The partition representation (E1)--(E4) does retain this remote-endpoint visibility exactly and is not affected by the preceding relaxation.

## Integrating out one side

Let M_j=max_(i<=j) A_i. Since +infinity is always an available B_j, conditioning on all A variables gives the exact positive formula

    P_valid = E_A product_j
      [1 + #{l<=j : L_l>max(R_j,M_j)}] / [1+e_j].                  (E5)

This is a one-sided independent-record representation, not a bound. Directly applying Jensen to its logarithm would suffice if the expected sum of conditional deficits were O(q), but there is no reason for that stronger statement to hold. Reverse-ordered paired columns exhibit prefix maxima biased toward the top of the numeric range; rare low-record envelopes can dominate E5. A proof may therefore require an explicit tilted law with O(q) relative entropy, rather than the original-law average of log conditional probability.

## Additional scope corrections

Uniform endpoint ideals by themselves do not determine the actual fee, even if restricted to ideals containing exactly q endpoints. For a reverse-paired input, the same median classification can be realized by a common constant threshold with linear fee or by a lower-envelope threshold realization with q log q fee. Any argument using ideals must optimize or randomize their actual threshold extension.

Selecting one independent endpoint from every column, sorting the selected endpoints, and assigning its i-th order statistic to physical column i is a rejected candidate. For q=2m, put the m high intervals first and the m low intervals last, using

    L_first=q,...,q+m-1, R_first=q+m,...,2q-1,
    L_last=0,...,m-1,    R_last=m,...,q-1.

A linear number of the first physical columns receive thresholds below m, where they expose none of their m low right competitors. Expected fee is Omega(q log q). The candidate must not be treated as an initial-bank construction; its discovery script records this rejection explicitly.

## Monotone conflict repair, without an entropy claim

Suppose i<=j violates E4, with A_i=R_k>=B_j=L_l. Both choices are finite. Then L_i>R_k>=L_l>R_j. Replace just

    A_i <- R_j,     B_j <- L_i.

Both replacements lie in the original domains: j>=i and R_j<L_i for A_i, while i<=j and L_i>R_j for B_j. The lower bound strictly decreases and the upper bound strictly increases. Hence every pairwise feasibility condition weakly improves and the selected bad pair becomes good. There are finitely many possible bound vectors, so repeating this operation terminates at a feasible vector.

This does NOT establish a probability or partition-function lower bound. The removed choices R_k,L_l carry information. An injection into feasible configurations plus a monotone threshold path would have to recover that information with only O(q) additional bits. Merely recording all repair steps may use much more, and is not an accepted substitute.

A stronger unproved counting target is Z>=1 in E2. Its numerator counts triples (A,B,t) with a compatible monotone path, while its denominator counts all (A,B). An injection from arbitrary configurations to compatible triples would suffice and would prove min fee_log<=log binom(3q,q). The repair above supplies a valid monotone operation but no such injection yet.

## A proved random-order forest bound

The following auxiliary fact is independent of the unresolved interval-to-forest connection. On any directed graph on n vertices without self-neighbors, independently let each vertex v choose a parent uniformly from its d_v outneighbors and one additional absorbing root. Then

    Pr[the chosen functional digraph is a rooted forest] >= exp(-n).

Proof: sample an independent uniformly random order pi of the n vertices. Conditional on pi, the probability that every selected nonroot parent is earlier than its child is

    product_v (1+K_v(pi))/(1+d_v),

where K_v counts earlier outneighbors. This event implies a rooted forest. In the relative order of v and its d_v neighbors, K_v is uniform on 0,...,d_v, regardless of dependence between different K_v. Therefore

    E_pi log[(1+K_v)/(1+d_v)]
      = log((d_v+1)!)/(d_v+1) - log(d_v+1) >= -1.

Jensen gives an average conditional probability at least exp(-n). Since every order-compatible choice is a forest, the claimed forest lower bound follows. No independence of the K_v is used.

The same argument supports directed heterogeneous neighbor sets and root options at every vertex. It has not been compiled into E4: merely selecting lower and upper witness parents along a forest does not guarantee a common monotone threshold field. The separate balanced-field proof closes the initial-bank question without needing this connection.
