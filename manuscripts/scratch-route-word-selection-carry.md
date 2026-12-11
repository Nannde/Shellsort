# A rank-row carry dual and a deterministic common-word selector

2026-10-16. New unregistered forward research route. Only files with the
`scratch-route-word-selection-` prefix are created. Frozen sources are
imported read-only; no old verifier, registration, Lean source, or guide
is run/read. This provides a strict positive synthesis theorem, including
ALL-length physical-input upper bounds and paid scans. It does not supply
the growing-scale moment bound needed to close the unrestricted
Poonen/Pratt gap, and it does not change the status of the uniform INPUT
secondary result. WORD randomness below is only offline synthesis.

## 1. A grading that selects exactly one carry per q rank revelations

Let S be a genuinely retained cofinite additive semigroup and let q belong
to S. Use the complete normalized q-count rank graph G, as in430/524.
A vertex is a normalized ideal-count vector a with min(a)=0. On an edge
e=(u,v,r), increment a_r, and subtract the new common minimum c_e.
Since the old minimum is zero and exactly one coordinate is incremented,

    c_e belongs to {0,1}.

Put s(a)=sum a_i. The normalization gives the exact identity

    s(v)-s(u)=1-q c_e.                                      (WS1)

Consequently the c=0 subgraph is a DAG, graded by s, and every closed
rank walk of length L has exactly L/q carry edges. This statement is
about the actual common initial rank graph, not a separately chosen
worst input for each pass. There are M carry edges, with M<=|V|: a carry
can leave a state only when it has exactly one zero coordinate, and its
chosen residue must be that coordinate. No equality M=|E|/q is used.

## 2. An exact dual reduction to the carry inequalities

Let f(e) be any exact whole-word rank-edge field on this ONE graph. It
may be signed, provided its real-input interpretation is block additive.
Wholeword moves and the complete signed local-energy/checkpoint objective
under development have this property; key comparisons themselves require
the paid scan transfer in section5 below.

Choose any real baseline b and node potential h such that

    R(e):=f(e)-b+h(u)-h(v)<=0          if c_e=0,
    R(e)<=D                          if c_e=1.              (WS2)

On every closed walk, (WS1), (WS2) give sum f <=(b+D/q)L.
More strongly this is exactly an ordinary all-edge dual, not a relaxation:
define

    rho=b+D/q,       H(a)=h(a)-(D/q)s(a).

Then

    f(e)<=rho+H(v)-H(u)                              ALL e. (WS3)

Conversely, from ANY ordinary dual f(e)<=rho+H(v)-H(u) and ANY baseline b,
take

    h(a)=H(a)+(rho-b)s(a),       D=q(rho-b).                 (WS4)

It satisfies (WS2), and (WS3) recovers the very same H and rho. Negative
D and signed f are allowed. Thus, for each fixed f and b,

    inf_{h: R<=0 on noncarry} [ b+max_{carry e}R(e)/q ]
      = maximum cycle mean of f.                            (WS5)

The equality uses the ordinary finite max-plus dual theorem already
available in430, while (WS1)--(WS4) prove the rank-row reduction directly.
It can retain arbitrary joint checkpoint signs rather than dropping
negative terminal terms or maximizing stages independently.

An explicit safe potential that does not solve the cycle-price problem
is available for every field and b: let h(v) be the maximum weight of any
noncarry DAG path ending at v, with edge weights f-b and free starting
value zero at any vertex. All noncarry inequalities then hold. This costs
linear graph work after the fields are supplied. Its resulting maximum
carry residual need not be optimal; that limitation is explicit.

## 3. Deterministic common-word extraction with carry entropy

Let Omega be a finite distribution on actual input-independent words.
Every word has its own node potential h_w chosen offline; for the SAME
baseline b suppose it pays every noncarry edge of its own exact field:

    R_w(e)=f_w(e)-b+h_w(u)-h_w(v)<=0        on c_e=0.         (WS6)

This potential can be constructed by the DAG rule, combined analytically
from joint energies, or supplied as a verified certificate. It cannot
depend on the actual ordinary input or its rank path.

For lambda>0 assume the following exponential moment for every carry edge:

    E_WORD exp(lambda R_WORD(e)) <= exp(lambda A).           (WS7)

Then there is ONE deterministic word w_*, together with its ONE potential,
whose intrinsic ALL-length rank price satisfies

    rho_(w_*) <= b + A/q + log(M)/(q lambda).                (WS8)

Proof: define the whole candidate's scalar risk

    Z(w)=sum_{carry e} exp(lambda R_w(e)).

By (WS7), E Z<=M exp(lambda A). Conditional expectations on the common
word prefix select a child with conditional risk no larger than that of
its parent. No observed array is used. At a leaf, Z(w_*)<=E Z. Every
carry residual is at most lambda^{-1}log Z(w_*); (WS2) then proves (WS8).
If several prechosen certificates belong to the same word, select one
certificate at that leaf as well. This remains ONE certificate for all
inputs. Repeated gaps and words of different lengths are allowed.

The exact selected mass often gives a stronger certificate than the
initial expectation; both are reported by the implementation. The theorem
needs neither a union over N! permutations nor a finite-N endpoint
potential payment. Its synthesis entropy is the number of carry
constraints, and its cost is per q rank revelations. This is stronger
than simply applying the older whole-input risk lemma unchanged.

The moment condition is for a random WORD applied to one shared graph
edge. A bound on uniform random INPUT does not imply (WS7). Likewise a
different good gap for each actual input does not imply this theorem.

For a first-moment route, one sufficient condition on every carry edge is

    E R<=A,   R-A<=R0,   E (R-A)^2<=V0,

where R0,V0>=0. The one-sided exponential/Bernstein scalar inequality
gives a usable version of (WS8):

    rho_(w_*) <= b + [ A + sqrt(2 V0 log M)
                               +(2/3)R0 log M ]/q.         (WS9)

Proof: apply E exp(lambda(R-A)) <=
exp(lambda^2 V0/[2(1-lambda R0/3)]) and optimize the conservative standard
Bernstein bound. M=1 is covered: there is one carry constraint, and one
word has that residual no greater than its expectation. Correlations
between different carry edges and all passes of the word are allowed.
No independence between edges or checkpoints is introduced.

## 4. Why the selected certificate controls every physical length

For any actual S-held ordinary input x of length N, take q rank-separated
physical direct-sum copies of x. This is a genuine S-held input. Its
normalized rank walk is closed, has qN edges and exactly N carries by
(WS1), and its whole-word move/signed additive objective is q times the
one-copy objective. Summing (WS2) on this ONE closed walk cancels h and
gives

    objective_w(x)<=N [b+D/q].                              (WS10)

This is the real block-copy argument of524, now with the carry budget
and a selected common word. It has no h-oscillation, q-1 endpoint, or
hidden asymptotic bridge constant. It applies when q or the retained
semigroup grows with the target N, provided the asserted graph and
moment certificate have actually been established. Lower/attainment
bridges and graph construction resources remain separate obligations.

One cannot enlarge q and declare a free improvement by 1/q: both the
word-specific h and its carry residual change. (WS4) shows explicitly
that a fixed intrinsic price rho corresponds to D=q(rho-b). The residual
moments in (WS7)/(WS9) must be controlled at the chosen q; a small-q
moment certificate cannot simply be reused at another modulus.

## 5. Every pass and comparison scan is paid in the selection objective

Let B_w(N)=sum_{g in w}(N-g)_+. For the actual standard insertion passes,
the known same-input bounds give

    C_w(x)<=W_w(x)+B_w(N).

Thus for nonnegative alpha,beta,gamma, the genuine objective satisfies

    alpha W+beta C+gamma B
      <=(alpha+beta)W+(beta+gamma)B.                         (WS11)

At one specified target N, feed the selector the shared edge field

    f_w(e)=(alpha+beta) Wedge_w(e)
                  +(beta+gamma) B_w(N)/N.                  (WS12)

Then (WS10) controls the left side of (WS11) by N*rho. The scan term in
(WS12) is exact for this target. Vacuous passes may be deleted from the
selected word after selection, since they change no actual array/cost.
The whole word contains gap1 when full sorting is requested.

To obtain one selected word and one scalar bound simultaneously for all
physical lengths, replace B_w(N)/N in the field by |w|. This pays scans
for every N, including all repetitions. For TOTAL W+C+B use coefficients
2 for both Wedge and scans. No comparison block-additivity is asserted.

An already paid physical prefix P imposing S remains on the SAME original
input: the resulting full bound is

    TOTAL_(P w)(x)<=TOTAL_P(x)+N*rho_total,

or the corresponding weighted variant. Our theorem never takes an
independent maximizing output of P or acquires the retained class for
free. It supplies conditional suffix synthesis; controlling the original
prefix across all growing scales remains essential to the main goal.

## 6. Exact executable selector and independent verification

`scratch-route-word-selection-carry.py` implements:

* the literal carry geometry and noncarry DAG potential;
* arbitrary exact rational signed fields and baselines;
* lossless conversions in both directions between carry and ordinary duals;
* rational finite lotteries, whole-prefix conditional expectations, and
  exact rational geometric masses, without floating-point exponentials;
* all-edge validation of the selected output certificate;
* actual whole-word move fields and target-N or ALL-N scan fees.

If residual denominators have lcm d and rational base theta>1, the exact
risk is sum theta^(d R). Its effective lambda is d log theta. The largest
carry residual is bounded by floor(log_theta Z)/d; integer exponent
rounding is justified by exact rational comparisons. Work/exponent caps
return UNKNOWN with no selected word and no density.

The selector is an offline synthesis algorithm over a finite support.
It is not claimed polynomial for growing q, graph width, word support,
or rational exponent size. Supplied fields require their own real rank
semantics; arbitrary arrays of numbers are accepted only as algebraic
dual inputs. The concrete Shellsort builder provides that semantics by
the existing marked binary orbit, and the new verifier independently
replaces those fees with literal numeric insertion on ordinary sources.

The independent new verifier exited zero. It checks 236 literal normalized
rank edges, 944 literal ordinary marked wholeword fees, 64 lossless
ordinary/carry conversions including negative D, 12 signed field
conversions, 12 whole-prefix conditional expectations, 12 selected full
duals, 3138 ALL small ordinary retained-input costs, 84 small and32 larger
real closed replica bounds, 40 paid original-prefix bounds, 3 UNKNOWN
limits and one invalid dual rejection. The geometries use q=2,3,4 and
the genuinely held nonminimal modulus q=6.

For example, on S=<4,5> the plain DAG selector over words (1),(3,1),
(6,3,1),(3,2,1), with one fixed rational lottery and base16, chooses
(6,3,1) for moves and proves the ALL-N upper 3N/2. The already available
exact optimum for this fixed entrance is 5N/4, so this new simple
construction is a valid less-sharp certificate, not a new optimality
claim. For TOTAL it chooses (1) under the uniform ALL-N scan envelope,
and for target N=7 it selects (6,3,1) and certifies TOTAL<=43. These are
checks of common-word and scan quantifiers, not asymptotic breakthroughs.

## 7. Remaining positive theorem obligation

The new structural gain is exact: noncarry edges are paid by a finite DAG
potential, carry constraints alone govern the intrinsic price, and a
single deterministic fixed word can be extracted with carry entropy
log(M)/(q lambda), preserving the signed whole-history field. This is
available for the parent's general joint rank-energy construction.

To improve the unrestricted Shellsort upper one must now construct a
growing-scale word lottery and analytic noncarry potentials with small
carry moment parameters, pay the actual prefix acquisition, and keep
word scan density small. The main matching goal is still unfinished.
Finite graph runs, merely optimizing h by the exact cycle-price oracle,
or restating (WS7) without proving its bound do not close that obligation.
No new Lean or external verification is claimed.
