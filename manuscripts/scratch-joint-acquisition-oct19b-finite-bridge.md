# Finite canonical-head bridge: exact factor and affine reflection

2026-10-19. Joint constructive continuation with root. This records the
finite ghost correction accurately. It is not a final Shellsort cost
bound, does not reset an arbitrary earlier prefix to a uniform prior,
and does not alter a frozen note or registration.

Fix K>=2, Q=K+1, and a length-N permutation x holding K and Q. Its
numeric rank word r_0,...,r_(N-1) records each key's physical residue
modulo K. There are Q canonical labeled heads j=0,...,K, initially at
physical sites j. A service of head j increments its count n_j and
advances its physical head by Q. Its bucket is j+n_j modulo K.
At event t choose a head in prescribed bucket r_t.

Bucket occupancies D_r(t) depend only on the prescribed rank word,
not the choices of head identity. The total number of abstract routes,
allowing HIGH ghosts beyond the actual array, is

    A_total=product_t D_(r_t)(t)=exp(H_K(x)).

The valid finite routes are exactly those with terminal counts

    b_j=floor(N/Q)+1[j<N mod Q].

They enumerate Q-held preimages y with Q_K y=x. Hence, if the FIRST
two passes on uniform original permutations are Q then K, their exact
prefix weight is

    F_(Q,K)(x)=C_Q A(b),
    C_Q=product_(Q-runners R) |R|!,
    A(b)=A_total P_valid.

The ghost-free equality A(b)=A_total is false. For N4,K2,Q3 and
x=[0,2,1,3], A_total=12 while A(b)=4.

## Exact balanced-count reduction

Write N=qQ+r, 0<=r<Q. If every abstract terminal count is q or q+1,
the prescribed final bucket vector forces the extra-count subset to be
exactly one of

    {0,1,...,r-1},  {K,1,...,r-1}                 (r>0).

For r=0 there is just the all-q vector. To see this, shifting every
initial head by q changes the initial bucket vector to one token per
bucket plus one extra at q mod K. Incrementing the chosen subset adds
the cyclic discrete divergence of its initial-bucket counts. The real
rank word's final bucket vector has its sole extra at q+r mod K.
Solving that divergence and imposing total r leaves one selected head
in initial residue0 and all heads in initial residues1,...,r-1. Only
heads0 andK share the initial residue0. Swapping those two head labels
is an exact abstract-process symmetry. Thus

    P_valid=P(all counts balanced)                  if r=0,
    P_valid=P(all counts balanced)/2                if r>0.

## Root's stronger actual-endpoint reflection bound

Put y_j=j+n_j. The closed affine alcove is

    y_0<=y_1<=...<=y_K<=y_0+K.

If a target endpoint violates an internal wall y_i<=y_(i+1), every
route to it first hits y_i=y_(i+1). Swapping these two labels' future
services at that first hit preserves every prescribed bucket and is
an injection into routes to the reflected endpoint. The prefix is
unchanged, so the first-hit time is recoverable and the map injective.

For the wrap wall y_K<=y_0+K, the initial point is already on the wall;
the affine reflection swaps the future service counts of heads0,K.
They initially occupy the same bucket, so this is an exact symmetry.

Folding each violated wall terminates. A convenient coercive function
is ||y-rho||^2 with rho_j=j/2, a strict interior real alcove point.
Every violated internal reflection strictly decreases it; a violated
wrap reflection decreases it by

    2[K-(rho_K-rho_0)](y_K-y_0-K)>0.

Integer violations give a uniform positive decrease. This avoids the
incorrect termination argument using sum n_j^2, which is unchanged
by a wrap reflection.

Reflections preserve endpoint bucket multiplicities and total sum y.
In the alcove, the known terminal buckets consist of one token in each
bucket and one extra in bucket N mod K. Those multiplicities together
with total N force y_j=j+b_j, the real finite endpoint above. Therefore

    A(n)<=A(b) for EVERY abstract endpoint n,
    P_valid>=1/binomial(N+Q-1,Q-1)>=(N+1)^(-(Q-1)).

Consequently the actual two-pass prefix law satisfies the uniform
finite sandwich

    log C_Q+H_K(x)-(Q-1)log(N+1)
        <= log F_(Q,K)(x) <= log C_Q+H_K(x).

This identifies an actual finite bridge reserve rather than silently
dropping the ghost heads. It does not identify the prefix law after
arbitrary further gap acquisitions, or replace weighted legal toggle
fibers by uniform images.

Fresh independent exact token DP in the companion Python file checked
750 actual two-pass histories, K2...6 and N6,9,12,18,24. In every case
the real endpoint coefficient was maximal. A separate sampled check
verified the exact balanced-count factor above. Symmetrized partition
coefficient means need NOT be maximal at the central partition: that
different, stronger assertion has small counterexamples and is unused.

## Generalization: every pair of positive gaps K,Q

The restriction Q=K+1 can be removed entirely. First suppose gcd(K,Q)=1.
Write c=Q mod K and choose c_inv with c_inv*c=1 modulo K (for K=1,
there is just one bucket). Give original head j the INITIAL proof
coordinate

    a_j=(c_inv*j) mod K,
    y_j(t)=a_j+n_j(t).

After this ANALYSIS-ONLY permutation of queue names, every service
increments y_j by exactly ONE and the prescribed service bucket is
c_inv*r_t modulo K. Sort the head labels by a_j; labels in the same
initial phase may be permuted because their abstract dynamics are
identical. The initial y lies in the closed period-K affine alcove.

Every real capacity b_j is q or q+1. Sorting b_j within identical
initial-phase groups makes a_j+b_j globally nondecreasing: successive
distinct integer initial phases differ by at least one. Its total span
is at most K. Thus the real capacity endpoint itself lies in the
alcove, after only these exact initial symmetries.

The same first-hit reflections now apply verbatim, since proof phases
move one unit. They preserve the final transformed bucket multiset and
the total sum of coordinates. Those two data determine at most one
ordered integer vector of span at most K: at any fixed lower cut v,
all residue classes determine their coordinates except the split of
the boundary residue between v and v+K. Each split changes the total
by K. Consecutive cuts' admissible total ranges meet only at the same
boundary vector; empty buckets merely repeat that vector. Hence every
reachable endpoint folds to the real endpoint, up to initial equal-
phase permutations. The coefficient mode inequality follows.

For complete generality put d=gcd(K,Q), K'=K/d, Q'=Q/d. Split heads
and actual positions by residue s modulo d. Each independent class
has Q' heads, K' buckets, coprime step Q', and

    N_s=# {i:0<=i<N, i=s modulo d}

prescribed services. Its normalized real capacities differ by at most
one, exactly as above. Route counts factor over these independent
classes even though their events are interleaved in the rank stream.
Therefore for ANY two positive gaps and ANY actual K,Q-held x,

    A(n)<=A(b) for every abstract endpoint n,

    P_valid >= product_(s=0)^(d-1)
                  binomial(N_s+Q'-1,Q'-1)^(-1)
            >= (N+1)^(-(Q-d)).

For K=Q the correction is exactly zero. For K'=1 the proof is the
ordinary multinomial central-mode argument in the same affine form.
This fully general result makes the finite two-pass weight sandwich
available at every nested dyadic h under ONE arbitrary fixed odd Q,
not only when Q is congruent to1 modulo h.

Beyond the 750 K+1 checks above, fresh exact integer DP checked150
histories Q=L K+1 and240 histories with general coprime pairs including
c>1 and Q<K. Actual real-capacity endpoint coefficients were maximal
in every case. These checks are discovery calibration; the unit-phase
coordinate change, first-hit injections and independent class split
give the all-size argument.

## Exact finite conditional likelihood and the rank-separated limit

Let h divide H. Under the UNIFORM law on actual finite Q-held inputs,
the number with a prescribed H-residue rank word is precisely A_H,
its valid-head-route count. Prescribing only the coarse h-residue rank
word gives A_h. The finite conditional probability is therefore exactly

    P(fine H-word | coarse h-word)=A_H/A_h.

No ghost route or independent count-process law occurs in this formula.
It is also the ratio of actual two-pass prefix weights, since the same
first-Q factor C_Q cancels. Complete H-sort followed by h-sort equals
h-sort when h divides H, so a whole nested divisor prefix has this same
canonical two-pass endpoint map.

For a fixed legal finite x, concatenate k rank-separated copies. The
actual canonical head buckets immediately after copy ell are the
residue counts of [ell*N,ell*N+Q). The next copy's residue rank word is
translated by ell*N too. Thus each copy has exactly the same departure
count sequence, and

    H_(h,Q)(x^[k])=k H_(h,Q)(x).

The finite bridge error is O(Q log(kN)), whereas the exponent is kH.
Consequently

    lim_(k->infinity) (1/k)log A_h(x^[k])=H_(h,Q)(x),

and the actual finite conditional likelihood density is exactly

    lim_(k->infinity) -(1/k)log(A_H(x^[k])/A_h(x^[k]))
       =H_(h,Q)(x)-H_(H,Q)(x).

This resolves the finite ghost issue for the nested service likelihood.
It does NOT supply a successful-move encoding, monotone unsigned
variation, or constant move domination by the likelihood credit.
Known smooth-word expensive histories rule out that unrestricted
constant-coefficient conclusion.
