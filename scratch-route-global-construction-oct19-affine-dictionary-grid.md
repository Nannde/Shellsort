# A paid growing offset dictionary for an affine acquisition grid

2026-10-19. A new actual-word construction, not an ordinary move improvement.
This keeps all complete passes, one ordinary input, and input-independent choices.

Let q=2^m and B>=1 with 8B<q. Assume a strong entry
sum_x exp(c |position(x)-rank(x)|/q)<=C N, and retained q-order.
First execute every q+a, -2B<=a<=3B, in a fixed order. These are positive.
Every exchange keeps the same exponential displacement cap. The complete-pass
runner inversion estimate W_g<=(4/g) sum_(D>=g/2) D therefore gives CN moves
per request, and the WHOLE dictionary costs O(NB). If true matching is wanted,
replace each request by recursive 2g,3g acquisition: every call has exactly the
direct request output and no more moves, so the same O(NB) bill remains true.
All subsequently held q+a are genuine orders, including q+1.

Set h_t=q/2^t. Choose IN ADVANCE arbitrary integers c_(t,j) in[1,B].
Request g_(t,j)=q+c_(t,j)+h_t 3^j, by increasing t and decreasing j.
Row0 is declared with c_(0,j)=1: q+1+q3^j is in the dictionary closure.
Choose J with 3^(J+1)>=q^2. The missing upper column is above the
conductor q(q-1) of retained q,q+1. Thus it too is actually held.
For an interior requested cell,

  2g_(t,j)=g_(t-1,j) + [q+2c_(t,j)-c_(t-1,j)].

The bracket is a dictionary generator, since its offset is in[2-B,2B-1].
For the other parent, put d=3c_(t,j)-c_(t,j+1), so 3-B<=d<=3B-1.
Choose two integers a,b in[-2B,3B] with a+b=d. Then

  3g_(t,j)=g_(t,j+1)+(q+a)+(q+b).

Consequently EVERY actual grid request is matching. The offsets may vary
independently across the ENTIRE grid: there is no hidden coupling imposed by
the parent certificate. A fixed deterministic table is a legal word; a random
table only defines a candidate distribution and is not a fixed-word theorem.

For a growing exit postcondition, take T with h=h_T>=2B. The retained bottom
cells have residues h2^v+c_v, 0<=v<T, with 1<=c_v<=B; residue1 is retained too.
Greedy descending coins represent every a<q. At each scale a coin is used at
most twice: the next larger coin is at most 2h2^v+B, smaller than three copies
of h2^v+c_v. Initially a<q<3(h2^(T-1)+c_(T-1)). The remainder after the
smallest coin is <h+B and can use at most h+B-1 copies of residue1.
The total coin count is <=2T+h+B-1. Each actual coin lift is q plus its residue,
so Apéry candidates give c(S_exit)<=q(2T+h+B-1).

This is a genuinely paid growing dictionary and a legal matching grid with
independent cell offsets. The honest total bound is still O(N[B+T logq])
moves, plus the original dictionary scans if comparisons are counted. No
expected thinning, unit-only bound, or static conductor estimate is being
promoted to a mixed ordinary fee. The next obligation is to exploit the
independent offset freedom in the actual grid history, or replace the grid
by a cheaper request pattern; the construction alone does not improve the
final asymptotic upper bound.


## A sparse dictionary with large physical spread

The dictionary cost need not equal its PHYSICAL offset width. Choose integers
B>=1 and 1<=K<=q/(8B), and acquire

  D={q+1+K u : -2B<=u<=3B}.

There are 5B+1 requests and every one is at least 3q/4, so the same WHOLE
actual dictionary bound is O(NB), independent of K. It includes q+1.
For each interior grid cell take arbitrary u_(t,j) in[0,B] and set

  c_(t,j)=1+K u_(t,j),   g_(t,j)=q+c_(t,j)+h_t 3^j.

The first parent correction has index 2u_(t,j)-u_(t-1,j) in[-B,2B],
hence belongs to D. The second correction equals

  3g_(t,j)-g_(t,j+1)=2q+2+K(3u_(t,j)-u_(t,j+1)).

Its index lies in[-B,3B], and can be split into two indices in[-2B,3B].
It is therefore a sum of TWO genuine dictionary generators. All requests
remain matching for independently selected indices throughout the grid.
Row0 and the unexecuted upper column are given index0 as before.

Crucially, fix u_(t,0)=0 at every BOTTOM cell; all other indices are free.
The bottom generators are then the ORIGINAL q+1+h_t, so AR3--AR5 give
c(S_exit)<=q(h_T+T), with no B term and no h_T>=2B restriction. The
nonbottom offsets can range across an interval of length K B~q while the
actual initial dictionary bill is only O(NB). This is a legal way to add
large affine perturbations without buying every integer offset.

Neither this amplitude freedom nor the number of possible tables is a fee
proof. In particular, a short table seed does not derandomize a worst-input
expected estimate, and conditional thin-pair counting alone still leaves
large spans. The next objective remains a same-history ordinary fee for a
specific table or a genuine risk bound strong enough to select one table.


## One actual anchor supplies an entire large-spread dictionary

Let R=2^m, Q=R-1, d=2^s with 1<=s<m, and K=R/d. Start at a
strong expdisp-R entry. Execute Q and K (or their exact-output matching
compilations). Their whole actual bill is O(Nd): the Q call costs O(N),
and the K call costs at most (4/K)sum D=O(Nd). Convex displacement
monotonicity preserves the entry bound throughout both calls. The
retained orders include Q,K and therefore R=dK. Every nonnegative
multiple of K is genuinely held without executing it as an extra pass.

Now use h_t=R/2^t, and request

  g_(t,j)=R+K u_(t,j)+h_t 3^j,  0<=u_(t,j)<=d,

with independent predetermined integer indices, increasing t, decreasing j.
Put u_(0,j)=0, u_(t,J+1)=0 and choose 3^(J+1)>=R^2. Every row0 gap is
a multiple of R. The upper column exceeds the conductor of retained Q,K;
indeed c(<Q,K>)=(Q-1)(K-1)<R^2. For interior cells,

  2g_(t,j)-g_(t-1,j)=K[d+2u_(t,j)-u_(t-1,j)] >=0,
  3g_(t,j)-g_(t,j+1)=K[2d+3u_(t,j)-u_(t,j+1)] >=0.

Both corrections are held, including zero in the first identity. This is
an exact parent-ready certificate for the WHOLE ordinary grid. For t<=s
every requested gap is already a multiple of K and is inert. No extra
cost is assigned to these metadata implications.

Fix all bottom indices u_(t,0)=0. The genuinely acquired bottoms are
R+h_t. Modulo Q they have residues1+h_t. Descending dyadic greedy coins,
together with retained residue1 (R itself), give at most h_T+T coins for
each residue a<Q. Each lift is now Q plus its residue, so the same actual
Apéry argument gives c(S_exit)<=Q(h_T+T). This works for h_T down to1;
Q=2^m-1 is itself a bounded-ratio growing subsequence.

After buying K, all nontrivial grid gaps still exceed Q. Thus the old
small physical hard-block source remains inert throughout the grid. On
the other hand, this does not exclude large or interlaced hard sources.
At the legal Q,K entry the known HC bound is H_K<=Nlog(d+O(1)), since
F<=CNR. That is a valid small stock, not an already proved service charge.
All grid gaps are multiples of h_t in row t, so H_(h_t)'s residue word is
unchanged through that row and its predecessors. This observation does
not give monotonicity for the finer/coarser entropy differences.

The honest ordinary bound for this variant remains O(N[d+(T-s)logR]).
The fully paid term Nd and the free large-amplitude index freedom are
real; a reduction of the remaining grid fee is still required before any
final Shellsort exponent may be changed.

## Localized anchor acquisition and the paid large-residue columns

The preceding Nd prefix bound can now be replaced by a true better
actual bill, using root's localized-anchor-acquisition LA1--5. At the
strong R entry, F<=CNR. Matching acquisition of K=R/d costs

    O(N log^2(2+d)),

not Nd: each smooth-multiple pass costs at most min(N/2,F/g), and the
sum over g=K2^a3^b is O(N log^2(2+F/(NK))). The main K checkpoint is
exactly the direct K-sort checkpoint. All parent passes and their
actual moves are included. This does not localize their scan count.

There is also an unconditional paid portion of the grid. In any row,
the columns with c=h_t3^j>=K and c<=O(R) number O(log(2+d)); every
request is matching and hence costs at most N/2. Those with c>>R
cost O(N exp(-c'c/R)) each by the conserved exponential displacement
moment, and their geometric sum costs O(N). Thus the WHOLE actual
large-residue portion, for any fixed table of indices, costs

    O(N (T-s) log(2+d)).

These estimates leave only rows t>s and columns h_t3^j<K unpaid.
For fixed t their number is O(1+t-s); even when T=m the remaining
triangle has O(log^2 K) requests. The honest combined bound is

    O(N[log^2(2+d)+(T-s)log(2+d)])
       + W_actual(small-residue cells),

and the baseline W_actual<=O(N log^2 K) closes only the existing
log-squared order. The actual random-height small-residue fee remains
the necessary improvement; no prefix saving or formal decomposition
is asserted to resolve it.
