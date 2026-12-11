# Cofinite retained images: exact all-length rank transfer and cycle prices

2026-10-15. Root alone. Reuses306's actual marked-rank whole-word fees,
341's normalized slack/cycle necessity, and420's retained additive image.
The new bridge is an exact finite automaton for ALL finite input lengths
with explicit terminal phases, a sufficient as well as necessary cycle
price, and a finite comparison boundary. Max-plus paths and cycle duality
are standard tools; no priority claim. Not Lean-verified.

## Scope: a full actual suffix, with its entrance explicitly conditional

Let A be a fixed nonempty finite set of positive retained gaps, with
gcd(A)=1, q=min A. Let S=<A> be its positive additive closure. Entry
permutations must hold every gap in A, equivalently S. Fix ANY finite
word Q=(g_1,...,g_t) of positive gaps, arbitrary order and repetitions.
It need not end in1; a final1 gives a complete sorting suffix. A gap>=N
is interpreted as a vacuous pass when discussing all finite lengths.

For each N let M_W(N) and M_C(N) be the separate maxima of actual total
moves and standard insertion key comparisons over ALL such entries.
They need not have the same maximizing input. Initial acquisition of A
is NOT included or free. This theorem is conditional on the held class,
not a full-word cost bound from arbitrary original input.

## A normalized finite ideal graph for arbitrary cofinite S

At a rank cut, q-sortedness makes the lower ranks prefixes in the q
physical residue chains. Their counts a=(a_0,...,a_(q-1)) are nonnegative.
The smaller-rank physical set is

    B(a)={r+qk:0<=r<q,0<=k<a_r}.

It is an A-ideal exactly when, for every h in A and0<=r<q,

    a_((r+h) mod q) <= a_r+floor((r+h)/q).          (1)

This checks ALL finite physical predecessor arcs, including row wrap.
Subtracting min a preserves the inequalities. Let V be all nonnegative
integer solutions of(1) with min a=0. For the Apéry representatives
w_s=min((S union{0}) intersect(s+qZ)), all finite since gcd A=1, set

    H=ceil(max_s w_s/q).

Choose a zero coordinate r of a. The retained w_(u-r mod q) order
implies a_u<=floor((r+w_(u-r mod q))/q)<=H. Thus

    V subset {0,...,H}^q, min a=0,                 (2)

a finite set independent of N. Neither small state count nor an efficient
algorithm for growing q is claimed. A gcd>1 retained set does NOT meet
this theorem: relative offsets between its components can be unbounded.

An edge of color r increases a_r by1 when(1) remains valid, then removes
the new common minimum delta. Every legal rank revelation gives such
edges. Conversely every path lifts to increasing unnormalized counts.
All states are reachable from0 by filling B(a) in increasing physical
order. From a, fill its remaining sites to q equal counts T=max a in
increasing physical order to return to normalized0. Both are legal
ideal paths, so the graph is strongly connected. A closed path of length
ell increments each color ell/q times; ell is a multiple of q. There is
a q-cycle at0 from colors0,1,...,q-1, so its period is exactly q.

## Edge fees execute the SAME whole suffix

For a legal edge(a,r), initialize B=B(a), z=r+q*a_r. For every g in Q:

    b=#{u in B:u<z, u congruent z mod g},
    moveFee=floor(z/g)-b,
    comparisonFee=moveFee+1{b>0},
    zNew=(z mod g)+g*#{u in B:u congruent z mod g},
    BNew=T_g(B).

Continue this pair through Q. These are306's smaller-endpoint insertion
fees and exact marked position update. Every actual move is charged ONCE
to its smaller rank; every key comparison to the inserted rank. They are
not all-threshold crossing counts and contain no rank-distance factor.

Let G(a,r) be the TOTAL move fee. Adding c full q-rows of lower keys
puts a frozen all-LOW prefix of length cq before the translated old
configuration. All compare-exchanges touching that prefix or the all-HIGH
tail are inert. On reindexing, the actual binary tail processes and
marker positions agree, hence G is exactly translation invariant.

The mixed/marked initial window lies inside[0,q(H+1)); no new LOW token
or marker can leave its right endpoint under complete min/max passes.
Thus G is computed by a finite actual orbit, including its background,
with no limit or periodic-to-finite assumption.

## Exact finite-length optimum is one matrix entry, not a sum of stages

Put F_uv=max G(a,r) over edges u=a to v; absent edges have weight minus
infinity. Matrix multiplication is max-plus. Write

    e^(r)=(1,...,1,0,...,0), with r leading ones, 0<=r<q.

For EVERY N=qL+r>=0,

    M_W(N)=(F^(max-plus N))_(0,e^(r)).            (3)

Indeed a complete finite input ends at raw counts L+e^(r). Any length-N
path ending at normalized e^(r) has these raw counts, since its total
count is N. All earlier counts are bounded by that endpoint coordinate
by coordinate because they only increase. Thus capacity constraints are
automatic: the path is exactly a rank assignment on the N real sites.
Conversely every A-sorted ordinary permutation gives one such path and
has its exact Q fee as the path weight. No different worst rank, stage,
word or input is selected along the way. A maximizing path reconstructs
an actual ordinary finite permutation, not a periodic surrogate.

For N=0 use the empty path. For q=1 the graph has the single normalized
state, and the formulas reduce to the already sorted class.

## Exact comparisons require a bounded absolute-prefix state

Comparison fees are not initially translation invariant: adding a LOW
prefix can turn a chain-root termination into one failed comparison.
Let K=ceil(max_j g_j/q), taking K=0 for an empty Q. Augment a normalized
state by c=min(raw common minimum,K). On an edge with normalization
increment delta, update c to min(c+delta,K).

For c<K, execute the preceding marked simulation with c full q-rows
of LOW prefix. For c=K every marked key has at least one smaller key
earlier on EVERY g_j-chain throughout Q: the frozen prefix length Kq
is at least every g_j. Its comparison edge fee is exactly G(a,r)+t.
Thus the augmented graph has at most(K+1)|V| states and gives the
EXACT finite comparison analogue of(3), with endpoint

    (e^(r),min(L,K)).                             (4)

This explicitly retains the record boundary; it does not set C=W+scans.
The implementation computes moves and comparisons on separate matrices.

## Cycle price is the optimal normalized-state potential coefficient

Let

    rho=max_(directed cycles Gamma) sum_(e in Gamma)G_e/|Gamma|.

It is finite, nonnegative, rational, and attained on a simple cycle.
The following are equivalent for a real lambda:

  (i) every cycle mean is at most lambda;
  (ii) some real state function P satisfies
           G(u,v)<=lambda+P(v)-P(u) on EVERY edge.

Necessity is the341 telescope. For sufficiency, give edges reduced
weight G-lambda. No cycle has positive total. Define P(v) as the maximum
reduced weight of a path from0 to v. Removing cycles cannot lower its
weight, so a finite simple path attains the maximum. Appending any edge
proves the desired inequality. In particular lambda=rho is feasible,
and no smaller price is feasible. This is independent of the degree or
formula class used to describe P.

Telescoping on the ACTUAL finite path gives

    M_W(N)<=rho*N+P(e^(N mod q))-P(0).            (5)

For N divisible by q the endpoint term is0, so M_W(N)<=rho*N exactly.
There is also a UNIFORM all-length upper, with no hidden potential
oscillation: append fewer than q increasing largest keys to round N
up to a multiple of q. This preserves every retained order and every
Q move (the added high tail is inert). Therefore

    M_W(N)<=rho*q*ceil(N/q)<=rho*(N+q-1).         (5a)

Equivalently, a terminal e^(r) can return to0 by its q-r remaining
root colors at zero MOVE fee. This does not give the same zero fee for
comparisons. In particular(8) below gives the useful uniform upper
M_C(N)<=(rho+t)N+rho*(q-1). Computing or bounding rho for GROWING
parameters is still an essential task, not supplied by state finiteness.
To prove the converse asymptotically for ALL lengths, choose an attaining
simple cycle of length ell<=|V| at state a, with T=max a<=H. Reach a by
the B(a) prefix and return by filling its holes to T. Their combined
length is qT. Repeat the cycle as often as possible, fill the remaining
length with q-cycles at0, then add the r ascending root colors to reach
e^(r). All these are legal rank paths on the required N actual sites.
Since all edge fees are nonnegative, this also yields the explicit bound

    rho*N-rho*(qH+q-1+|V|) <= M_W(N).            (6)

When N is too small for the bridge, the lower bound is nonpositive and
remains valid. Therefore, for FIXED A,Q,

    M_W(N)=rho*N+O_(A,Q)(1).                     (7)

This closes necessity AND sufficiency of the normalized-state cycle
price as a conditional leading coefficient. It is not just one cycle
obstruction or a Bellman function defined independently for each N.

For comparisons, at all actual stages the retained q-order persists.
Each g-chain visits q/gcd(q,g) old q-residues, each an increasing
subsequence; each can supply at most one prefix MIN record. Summing
over g chains gives R_g<=lcm(q,g), also valid for empty chains if g>=N.
The exact C_g=W_g+N-R_g then implies, with D=sum_j lcm(q,g_j),

    M_W(N)+tN-D <= M_C(N) <= M_W(N)+tN,
    M_C(N)=(rho+t)N+O_(A,Q)(1).                  (8)

The comparison maximum is separate from the move maximum; these bounds
do not assume their attainers coincide. The augmented graph(4) is used
when exact finite records, rather than leading coefficients, are needed.

## A complete conditional suffix with a genuinely longer critical cycle

For A={4,5}, Q=(3,2,1), the base graph has56 states/140 edges. An exact
all-edge rational dual and a tight20-edge actual rank cycle certify

    rho=7/5, cycle length20, cycle move fee28.

The comparison graph has112 states. Let v_N be the entire longest-path
vector from the actual initial state after N ranks, including minus
infinity in unreachable cells. Exact finite calculation gives

    v^W_30=v^W_10+28,
    v^C_30=v^C_10+88.                            (9)

These are equalities on EVERY state, not a fit to terminal values.
Max-plus evolution commutes with adding a constant, so(9) proves the
same20-step recurrence for all N>=10. The20 terminal base values reduce
to a5-step scalar table: for N=10+5a+b, a>=0,0<=b<5,

    M_W(N)=7a+(12,13,14,16,18)_b,
    M_C(N)=22a+(32,37,42,46,50)_b.                (10)

Thus this entire sorting suffix has exact conditional asymptotic
densities7/5 for moves and22/5 for comparisons. Reversing its first two
gaps to Q=(2,3,1) instead has certified move density2 and comparison
density5. This compares distinct worst-input optima, not pointwise
dominance on a common input. A 20-edge cycle cannot be replaced by
checking only4-edge common translations: the maximum fee among ALL
closed4-edge paths at ALL56 states is5, a mean of5/4<7/5. Thus even
checking every one-turn circulation misses the actual optimal price.

The table and recurrence are finite certificates for this FIXED anchored
problem; the preceding theorem is the all-parameter proof of the graph
interface. They do not extrapolate a universal density from small q.

## Resource limits, main-goal connection, and unfinished obligations

The new safe module returns UNKNOWN without a price/value at declared
state/frontier/operation limits. Exact cycle prices are self-certified
by BOTH an all-edge rational potential and a tight directed cycle.
The verifier compares against literal insertion on ordinary finite
inputs, independent unnormalized rank DP, and finite comparison records.
Frozen earlier drivers are not run or modified.

Audit:14 cofinite graphs,2839 normalized states/10346 edges, including
the6/10/15 case with no coprime generator pair. Complete bounded-box
enumeration independently checks every normalized state in all14 graphs.
There are21389 literal numeric edge/translation checks,13 exact cycle
and all-edge dual certificates,52 finite repeated-cycle originals,
331 independent unnormalized rank maxima/34257 states,520 tropical
power checks,108 full ordinary-entry maxima over24208 entries,
2 full-vector periodicity certificates,102 exact formula checks,
6 large-length powers,7 explicit UNKNOWN limits and3 invalid models.
The6/10/15 graph's cycle-price limit is honestly UNKNOWN, not a value.
Integer/rational bit costs and exponentially growing state size remain
part of any implementation complexity; this is a bounded exact oracle.

For growing A_N or Q_N, |V|,H,P's endpoint oscillation and the record
constant D can grow rapidly. Neither the O(1) in(7)/(8) nor the bridge
in(6) may be treated as uniform in N. Formula(3)/(4) remains exact for
each chosen parameter set; a spectral limit alone is insufficient when
the actual input length is shorter than the bridging/occupation scale.

An actual prefix imposing A still has its actual input-dependent fee.
For a full word(P,Q), the conditional maximum of Q cannot be added as
an attained fee to an independently worst P input. A useful global
upper must pay acquisition and control these graph potentials uniformly
along the real hierarchy; a lower must exhibit admissible finite paths
of the actual N, not merely a high cycle mean at another scale.

This provides a faithful finite transport/occupation object for the
rank x residue interface. It does not establish an Abel--Carleson bound,
control all divisor atoms across scales, finish block stitching, choose
one optimal deterministic word, or close the unrestricted matching gap.
It is a worst-entry construction, not a uniform-random-INPUT law; the
secondary expected TOTAL problem remains separate and open.
