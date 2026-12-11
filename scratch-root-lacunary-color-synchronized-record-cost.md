# Sparse lacunary macro colors synchronize records and defeat general linear competition

2026-10-14. Root alone. All-size actual Shellsort macro family. Not
Lean-verified. This disproves a linear WORD-mean bound over ALL proper
colored fixed-role graphs and the unrestricted version of411's
competition lower. It does not disprove the FULL-support macro question.

## Input, fixed sparse support and the actual probability law

For p>=1 let n=16^p, N=2n, A=4^(p−1). Fix the legal gap set

    g_j=n+4^j, 0<=j<p.

Execute its p complete standard insertion passes in uniform random
order, sampled before the fixed ordinary distinct-key input

    x_p=(2n−2,2n−4,...,0 |2n−1,2n−3,...,1).

All g_j>n and<N, so their chains have at most two elements; their
literal gates are (i,n+i+a),0<=i<n−a, for offset a=4^j. Each color
is a matching and the graph has fixed left minimum/right maximum
roles. The input remains the SAME evolving array throughout. The
sparse support is fixed independently of the realized input and order.

This randomness is over the p gap ORDERS, not over INPUT permutations.
The macro word need not sort the whole array. Appending a sorting
suffix incurs its own real cost; nothing here supplies a complete
sorting upper bound or average TOTAL theorem.

## Affine interior: successful offsets are exactly increasing records

Use an analytical affine reference on integer side coordinates:

    L_i=−2i+ell, R_j=−2j+r,
    initially ell=2n−2, r=2n−1.

Put s=(r−ell−1)/2, initially0. An offset a is inverted on EVERY
reference pair iff a>s. A successful full diagonal sends

    (ell,r) -> (r−2a,ell+2a),   s -> 2a−s−1.

If the previous largest exposed offset is M>=1, induction gives
M<=s<=2M−1. A new larger offset is at least4M, hence exceeds s and
succeeds. Any non-record offset is at most M/4, hence is below s
and inert. The first offset is positive and succeeds. After a record
a, the new s is again in[a,2a−1]. Thus the reference successful
color count is EXACTLY the number R_p(pi) of increasing records in
the SAME offset permutation pi. No independently random behavior
of different positions or ranks is posited: the bulk exchanges are
perfectly synchronized by the shared color word.

For a uniformly permuted p-element set, the k-th exposed element is
a record with probability1/k, by relative rank symmetry. Hence

    E_WORD R_p=h_p, 1<=R_p<=p.

The proof only needs ratios of consecutive offsets greater than2;
the powers4 provide explicit integer margins. No priority claim for
the classical record expectation is made.

## Exact finite-array orbit when n>=2A

Write L_i=L_i^0+u_i, R_j=R_j^0+v_j relative to the original values.
After the latest record M, EVERY slot satisfies

    1−2M<=u_i<=0, 0<=v_j<=2M−1.

For a new record a>=4M, every available pair has difference at least
2a−1−2(2M−1)>0, so ALL n−a pairs succeed. Their new deviations are
u'_i=1−2a+v_(i+a) and v'_j=2a−1+u_(j−a), with boundary slots unchanged.
These verify the same bounds with M replaced by a; the first record
has the bounds directly from u=v=0.

After record M with previous record M0<=M/4 (M0=0 if first), the
touched left prefix satisfies u_i<=−2M+max(1,2M0), and touched right
suffix v_j>=2M−max(1,2M0). An unprocessed non-record b<=M/4 is thus
ordered whenever either endpoint was touched, using original pair
difference2b−1 and the other endpoint's favorable monotone sign.
Both endpoints untouched would require i>=n−M and j=i+b<M, impossible
when n>=2A>=2M. Thus EVERY non-record pass is inert, even at boundaries.
Induction gives EXACTLY

    W(x,pi)=sum_(record offsets a in pi)(n−a), n>=2A.

Offset4^j is a record iff it precedes every larger offset, probability
1/(p−j). Hence

    E_WORD W=sum_(j=0)^(p−1)(n−4^j)/(p−j)
            =n h_p−sum_(j=0)^(p−1)4^j/(p−j).

For EVERY n>=2 choose p=floor(log_4(n/2))+1, so2A<=n<8A. The last
sum is <4A/3<=2n/3. This gives Theta(n log log n) for every growing
even N=2n. The earlier n=16^p choice gives the stronger n h_p+o(n).

## Uniform core bound as an independent small-array check

At t processed colors, the finite input agrees with the affine
reference at every left AND right coordinate tA<=i<n−tA. Initially
agreement is exact. Each local gate has coordinate distance at most
A, so shrinking the agreement interval by A keeps both endpoints in
the old interval. Its comparison then receives the same numerical
keys in the finite and reference processes. This proves agreement
inductively AFTER the entire actual pass, including boundary exchanges.

For all t<=p, take a common core pA<=i<n−pA−A for left gate starts.
All its gates succeed iff the reference offset is a record. At most
(2p+1)A left starts lie outside this core, including missing partners.
If the core is empty, n<=(2p+1)A and the same bound is trivial.
Thus WORD BY WORD,

    |W(x_p,pi)−n R_p(pi)| <= E_p:=p(2p+1)A.

There is no frozen-background upper or reset of the input. The entire
finite ordinary insertion array was used to establish the core and
bound all remaining gates. Averaging gives

    |E_WORD W−n h_p|<=E_p,
    E_p/n=p(2p+1)/4^(p+1) ->0.

In particular

    E_WORD W = n h_p+o(n)=Theta(N log log N), N=2·16^p.

This is a genuine superlinear successful-shift mean in a legal sparse
macro word law, not just a deterministic exceptional bad order.
All offsets occur once. The word's key comparison count, however, is
fixed for EVERY input and order:

    C=p n−sum_(j=0)^(p−1)4^j=pn−(4^p−1)/3=Theta(N log N).

Thus the move lower itself does not rule out the secondary average
TOTAL NlogN target. This particular band is not a complete sort, and
the probability model remains random WORD rather than random INPUT.

##411's competition loss is asymptotically negligible on the SAME graph

Initially every selected edge at offset a>=1 is inverted. The degree
of left coordinate i is d_i=#{a in {1,4,...,A}:i+a<n}. For the first
n−A left slots d_i=p, while each of the last A degrees is between0
and p. The initial source harmonic price B_p therefore obeys

    (n−A)h_p <=B_p<=n h_p.

For n>=2A the harmonic price and ACTUAL competition loss are EXACT:

    B_p=sum_(j=0)^(p−1)(n−4^j)/(j+1),
    E X_p=sum_(j=0)^(p−1)4^j[1/(p−j)−1/(j+1)]<4A/3.

At least k initial neighbors exist at exactly n−4^(k−1) source slots,
which proves B by expanding h_degree; subtract the exact mean above
and use411. Nonnegativity also follows by pairing j and p−1−j:
the positive coefficient multiplies the larger offset. For n=16^p
the loss is o(n). The less sharp core bound below remains valid on
arrays n>A even if n<2A:

411's exact identity yields

    0<=E X_p=B_p−E W<=E_p=o(n).

Consequently there is NO universal C with
E X >=sum_i h_(d_i(initial))−C(|L|+|R|) over ALL properly colored
fixed-role graphs and inputs. Here that right side is unbounded in
units of N, while actual X=o(N). Any such general linear-mean theorem
would contradict the genuine sparse macro process above.

The harmonic upper is asymptotically attained SIMULTANEOUSLY by
Theta(n) physical source slots because the color priorities correlate
their record events. This is not the forbidden step of adding different
rank maxima. It is ONE fixed numeric input, ONE fixed graph, and ONE
shared actual color permutation, verified wordwise.

## Scope correction for the main next step

411's conditional equality and all sorted-half optimal-cover statements
remain valid. Its general cumulative-loss gate was OPEN for arbitrary
proper-colored graphs; that unrestricted gate is now FALSE. The
complete random-COLOR macro support {0,...,n−1}, the full-support
dyadic band law of387/407, and more restricted graph classes still
require separate analysis. Our constructed graph uses ONLY the
lacunary colors, not all band gaps. Intermediate colors would alter
the affine history; they cannot be discarded as initially inert.

The high-level full-band linear conjecture is therefore NOT refuted
here. A successful linear proof must use properties of the chosen
gap support/order distribution beyond proper coloring, fixed roles,
monotone edge depletion and global current-state conditional uniformity.
The sparse graph can also appear as a subgraph of a larger process,
but allowing other active colors may suppress its successful moves;
there is no proved monotonic lower under added gap passes.

This directly redirects the main task from a false graph-universal
budget toward schedule-specific density and actual rank/position
compatibility. Arbitrary word optimum and matching worst-case bounds
are still OPEN. The family excludes this particular random sparse
order law from a uniform O(N) macro-MOVE certificate, not all legal
gap schedules, random laws or nontraditional potential functions.

## Independent verification

A standalone C++ reference executes literal standard insertion on
distinct numeric keys for all p! words at selected p, checks the
finite record-cost error wordwise and reports exact integer costs.
An independent Python reference checks the offset update, affine
core at every prefix, exact source degrees, harmonic competition
telescopes on small finite instances, and the record distribution.
The all-size result follows from the affine/core induction and
explicit asymptotic parameters, not finite extrapolation.

The exact finite proof checks global deviations and the impossibility
of two untouched endpoints, in addition to the interior core checks.

All new results not Lean-verified. Main matching and secondary
uniform-INPUT expected TOTAL NlogN remain OPEN/ACTIVE; goal unchanged.

Completed independent audit:33 complete C++ ordinary word histories
at n16,256,4096,65536;132 separate Python complete histories and16
exact competition telescopes. The exact global record/color identity
has502 checks;97672 actual source-depletion checks and1081416 affine
core slot checks also verify the weaker boundary law. There are24
larger sampled histories,41919 scalar record transitions,100 exact
parameter-scale checks and999 all-even-length constructor checks.
All checks passed. The all-size conclusions follow from the proved
deviation invariant and record probabilities, not the sampled histories.
