# All-parameter true-entry isolation for a two-bank primary subinstance

2026-10-18. Positive realization theorem inside the exact current word.
This is not a global ordinary move bound or a stopping result. It keeps
the same input through all earlier passes and avoids a free last-phase
source substitution.

Let d=2^J>=4 and R=bd+1>d. Complete the REAL child and auxiliary banks
of the new two-bank constructor, and let G be its primary gaps. By the
exact output theorem for the child and the actual auxiliary purchases,
the semigroup held just before primary is EXACTLY

    S_pre=dN0 union {even n>=2R} union {R+kd:k>=0}
                    union {odd n>=3R}.                  (PI1)

In particular G consists of the odd integers in[R,R+d) except R; every
member is a genuine S_pre-hole with actual2g,3g parents already held.

Take finite sets X of EVEN physical sources and Y of ODD physical sinks,
with0 in X, such that EVERY cross difference satisfies

    y-x in G,       for all x inX,y inY.                (PI2)

This is a complete biclique condition, not just a list of proposed path
edges. It implies span(X)<d, span(Y)<d, and every y lies to the right of
every x. Define

    LOW = Y union ((Y-G)\X) union {-h:h in H},
    HIGH= X union ((X+G)\Y),

where H contains the initial d,R and ALL actually compiled earlier gaps.
All h>=d: the child gaps are positive scaled acquisitions, the common R
exceeds d, and the even auxiliary gaps exceed2R. Also0 in X and spanX<d,
so -h<=-d<minX. Every outside HIGH sink exceeds every source minimum
by at least R. Thus these predecessor LOW requirements lie strictly
before all imposed HIGHs and cause no old-order conflict.

Take the downward closure of LOW under S_pre, adding a sufficiently low
common runner baseline to make finite nonnegative counts. This closure
preserves EVERY imposed HIGH. To prove it, consider the possible HIGH h
and LOW l with l-h in S_pre and l>=h:

* X to Y: l-h is inG byPI2, hence is a genuine old hole byPI1.
* X to outside LOW source: l=y-g, so l-h=(y-h)-g is even and less than d,
  since both y-h and g belong to[R,R+d). A positive even old element
  below d cannot exist byPI1, and equality0 would contradict l notinX.
* Outside HIGH sink to Y: h=x+g, so l-h=(l-x)-g has the same even,
  less-than-d conclusion; equality0 contradicts h notinY.
* Outside HIGH sink to outside LOW source: write h=x+g1,l=y-g2. Then
  l-h=(y-x)-g1-g2 < R+d-2R=d-R<0, contradiction.

These four cases exhaust all possibilities. Hence the closure is a true
initial LOW ideal B retaining every earlier gap, with selected sources
HIGH and selected sinks LOW, and with no outside binary inverse edge
incident to a selected endpoint during the primary bank.

The additional predecessor LOWs -h make B union{0} another ideal of ALL
the same old orders: every directly required predecessor of0 is included,
and all its further semigroup predecessors follow by downward closure.
Thus0 is a genuinely legal next numerical-rank key, not an all-HIGH
marked source. BOTH adjacent thresholds are already fixed by the entire
earlier prefix, so running that prefix on the original input really
makes zero shifts at these cuts; no earlier checkpoint is reselected.

Every pair sum of primary gaps is even>=2R and genuinely old-held.
Consequently the true fixed-role isolation theorem prevents outside
activity from later entering the selected inversion component. The
actual lower and upper threshold trajectories on X,Y are precisely the
two chronological greedy matchings on the SAME complete cross graph.
Therefore any proposed alternating marked path satisfying BOTH greedy
certificates GF2, in addition toPI2, is realized by this actual ordinary
initial rankedge under the ENTIRE compiled two-bank word.

The legal finite lower ideal may be completed to distinct-key ordinary
numerical data by placing its marked site next in any linear extension
of the retained positional order. Thus this construction requires no
q-periodic numerical average. It neither says every arbitrary Gray walk
is a real path nor supplies a bound on aggregate ordinary moves.

The fresh two-bank-long-path.py implements exactly this construction,
uses the actual semigroup Apéry vector, checks all earlier orders on
B and B+{0}, and compares EVERY named action of the full word to its
prescribed path. Saved examples q64..1024 confirm its indexing. The
above HIGH/LOW case argument gives all-parameter consistency.

For the live positive record problem this theorem offers controlled
true-entry fibers with which to test a shared Gray encoding. Each
success bit still needs its full decorated recording capacity, and
large pointwise named fees may remain sparse over an ordinary input.
Nothing here is a global lower or upper asymptotic assertion.
