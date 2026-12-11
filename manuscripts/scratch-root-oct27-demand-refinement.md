# Demand-driven translated refinement with a shared actual phase reserve

2026-10-27. Solo, unregistered, not Lean verified. This is a positive
compiler for selected gap orders, not a proof of optimal Shellsort order.
It sparsifies the previous complete translated grid without assuming
unexecuted gaps become held. GS's actual reserve argument and §542's
completion are reused explicitly.

## DSR1. Fixed demands and the shared interpolation tree

Fix a finite positive generator set A with minimum h, and let m=2^L
divide h. Put p=h/m. The real entry holds every generator in A; how these
were acquired is paid separately. For each a in A choose a fixed set
T_a subset {1,...,m-1}. The requested orders are a+jp for j in T_a.
All choices depend only on N and the intended word, NEVER on input keys.

For each target j traverse the usual midpoint search tree on [0,m].
Add each encountered midpoint to a set, stopping when the midpoint equals
j. Share repeated midpoints among all requests for this a. At depth k
a midpoint with integer neighbors lo,hi requests g=a+jp and has radius
q=(hi-lo)p/2=h/2^k. Execute nodes by increasing depth, in a deterministic
order within a depth.

Its support orders are g-q=a+lo*p and g+q=a+hi*p. Each is either an earlier
midpoint, or a or a+h. Both a and a+h belong to the actual initial
semigroup because a,h are held. Thus the support is really acquired.
The center q itself need NOT be held. This is why further partial
refinement remains possible while all gaps below h stay missing.

Repeated requests, gaps>=N, and gaps already certified in the retained
positive closure may be omitted. A skip is based only on integer support.
There is no assumption of the whole translated-grid closure after these
omissions: only the demanded gaps and their proven consequences are claimed.

## DSR2. Request count improves from a full grid to shared paths

For t=|T_a|, the number Q_a of distinct requested midpoints satisfies
    Q_a <= sum_(k=1)^L min(2^(k-1),t).
For t=0 the count is0. For t>=1,
    Q_a <= t(2+log_2(m/t)).
Proof: at depth k there are only2^(k-1) nodes in the whole tree, and at
most t visited paths. Sum the smaller count. Split at floor(log2 t)+1
to obtain the displayed bound.

Across bases a, Q<=sum_a Q_a; physical gap duplicates may decrease it.
This is a proved size bound for the compiler, not a sampled rate.
For the three targets {1,m/2+1,m-1}, L>=2 gives exactly3L-3 midpoints:
the lower branch contributes L-1, the two upper extreme paths contribute
2(L-1)-1, and the root contributes1.
At L20 this is57 instead of1,048,575 full-grid internal nodes. This is
an INTEGER PATH count, not an executed sorting-cost measurement at N=2^20.

## DSR3. Actual matching helpers with preserved request checkpoints

At the actual request g, held g-q andg+q imply2g. Standard insertion at g
can still be a long chain. To make execution matching, request
    3^j g in descending order for all j>=0 with3^j g<N,
omitting already certified held gaps. This is a REAL sequence of passes.
For v=3^j g, its2v-order follows from held2g. Its3v-order is either a
previous helper, already held, or vacuous. Every actual helper is matching.

These helpers are multiples of g, remain within its actual g-runners,
and end with g held. Therefore the block output is exactly F_g of its
entry, and its moves are at most the direct g-insertion fee by original
runner inversion descent. Arbitrary later request checkpoints remain
well-defined on the actual output, not on a hypothetical preprocessed input.

The helper also retains the SAME phase radius q:
    3^j g +/- q = (g +/- q) + ((3^j-1)/2)*(2g).
Both orders are genuine retained positive sums. GS2 therefore applies to
every helper:
    W_v <= M_q(before)-M_q(after).
Sum over all bases, all requests and all helpers at depth k:
    W_depth_k + M_(h/2^k)(exit_k)
       <= M_(h/2^k)(entry_k).                         DSR3
No factor t or number of requests multiplies the entry reserve.
If a depth has no executed passes it incurs no reserve or scan charge.
All quantities use one original input and its one compiled history.

## DSR4. Complete actual costs and all-N completion

Let J(N,h) count j>=0 with3^j h<N (zero whenh>=N).
If P is the number of actually executed acquisition helpers, then
    P <= Q J(N,h).
Write S=sum_actual_helpers(N-v). On every ordinary permitted input,
    W_acq <= min(floor(N/2) P,
                  sum_active_depths[M_q(entry)-M_q(exit)]),
    C_acq <= W_acq+S,   scans_acq=S,
    TOTAL_acq <= 2W_acq+2S <=3NP.
When N>h, J=1+floor(log_3((N-1)/h)).
Thus the input-independent coarse total bound is
    O(N (1+log(N/h)) sum_a t_a[1+log(m/t_a)]).
The exact integer count is preferred at endpoints; omit empty target sets.

To obtain a complete sorting word on ANY N:
1. execute an actual fixed prefix U that obtains A;
2. execute the fixed demand compiler;
3. use §542's descending smooth-hole completion for the ACTUALLY
   retained generator set, not the unexecuted full-grid target set.

Every completion pass has true2g/3g parents, and gap1 is included unless
already held. Original prefix, all helpers, completion, comparisons,
records and scans are included in the execution. The program records
these components separately. A conservative original-prefix bound uses
the standard inversion maximum in each actual chain; the prefix is not
assumed linear.

The module leaves every positive gap<h unexecuted and cannot universally
acquire such an order by positive addition. Sparse demand does NOT
supply full dense-tail closure. A following construction must request the
orders it actually needs or rely on a proved image/trajectory property.

## DSR5. Why this is progress, and what it does not prove

Compared with full translated refinement, a handful of future demands
can now be acquired using logarithmically many midpoint requests, while
retaining the one-reserve-per-depth inequality for the same actual input.
This removes the needless exponential grid expansion from that interface.

It does NOT imply that the sum over different centers is small, that this
whole sorter improves Pratt asymptotically, or that its positive-sum
closure can be priced independently of prefix acquisition. A worthwhile
global construction must select demands that reduce later ordinary moves
or comparison costs enough to repay these helpers and scans. The exact
completion makes that question concrete, not solved.

## Independent checks

New scratch_root_oct27_demand_refinement.py implements pure integer
support certificates, direct actual insertion, actual M_q before/after
every helper, and §542-style completion with no frozen driver imports.
It checked:
- ALL138 target subsets for L1,2,3, including empty sets;
- ALL46,080 original inputs of sizes6,7,8 for one fixed certified
  demand/completion word per size;
-270 complete sorting histories through N449, using seeded original
  permutations (not an exhaustive all-input upper certificate);
-2394 actual acquisition passes and568 priced phase occurrences;
-input-independent sparse path counts through L20.

Every prefix is really executed; each helper's retained support is checked
before the pass; each final array is identity; scan counts agree with the
complete constructed word. All-size claims DSR1--4 are the algebraic and
counting proofs above, separate from these finite tests.
Goal remains ACTIVE; no final asymptotic matching claim.

