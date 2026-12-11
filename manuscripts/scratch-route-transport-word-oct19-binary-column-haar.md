# Sharp square-root-log binary move cost of the full column Pratt word

2026-10-19. Independent positive whole-word result. This concerns all
binary inputs of a single explicit full-sorting word, for every N.
It does not give a new ordinary-distinct-key worst upper, and cannot
be multiplied across numeric rank intervals without paying their
actual passive transport. The unrestricted research continues.
No frozen verifier, registration, or Lean artifact is used.

Let G_N be the standard COLUMN Pratt word: all distinct 2^a3^b<N,
in decreasing a, and in decreasing b within each a. This is the exact
word of section483, including its all-N unequal residue-chain handling.
On binary keys use strict insertion comparisons, so equal keys do not
swap. Let L=ceil(log2 N). Then

    sup_(x in {0,1}^N) W_(G_N)(x) <= (3/2) N sqrt(L).          (BH1)

For N=2^k with odd k, let x_i be LOW iff popcount(i)<k/2. Then

    W_(G_N)(x) >= (1/2)[k*binom(k-1,(k-1)/2)-N+1].           (BH2)

Consequently the binary worst move cost of this fixed whole word is
Theta(N sqrt(log N)) along these powers of two. All comparisons/scans
remain those of G_N, of order N log^2 N. Nothing in BH1-BH2 improves
the current ordinary-key worst upper on its own.

## One binary two-sorted merger costs only its count imbalance

Consider a genuine binary 2-sorted list. Its even-position LOW count
is a, odd-position LOW count b; put e=a-b and

    D=max(e-1,-e)>=0.

Its binary inversion moment is exactly

    M=e(e-1)/2=D(D+1)/2.                                     (BH3)

This follows by subtracting the sorted LOW-prefix position sum from
a(a-1)+b^2. The formula holds for both odd and even list lengths.
The maximum physical distance of any inverted pair is <=2D-1:
if a>b, an inversion runs from an odd HIGH at least 2b+1 to an even
LOW at most 2a-2; if b>a, it runs from an even HIGH at least 2a to an
odd LOW at most 2b-1. When D=0 the list is already globally sorted.

Execute pure-three gaps 3^j<length in descending order. Complete
passes preserve the original 2-order and never increase the binary
inversion moment, hence their current D never exceeds its entry D.
Every active gap therefore satisfies g<=2D_entry-1. At its entry,
2g-order follows from 2-order and 3g-order is already held (or vacuous),
so its inversions form a matching. A binary 2-sorted list has at most
one inverted adjacent pair on each odd g-chain: each chain alternates
two sorted binary subsequences, and the held 3g-order precludes two
successes on that chain. Thus W_g<=g. Summing the geometric active
gaps gives

    W_merger <= sum_(3^j<=2D-1)3^j <=3D.                     (BH4)

Conversely every actual success swaps LOW and HIGH on opposite
parities, so it changes e by exactly 2 in absolute signed amount.
The final sorted list has e_final in {0,1}. Consequently

    W_merger >= |e-e_final|/2 >=D/2.                         (BH5)

No threshold is resampled and no per-gap entry is independently
maximized. BH4-BH5 concern the one actual full binary merger.

## The exact completed binary hierarchy supplies one variance budget

The column word G_N is a completed parity hierarchy. At a node of
length n, its even and odd children have lengths n0=ceil(n/2),
n1=floor(n/2), and are really sorted before their parent pure-three
merger. Their LOW counts a,b are the original node's child counts.
Put m=a+b, p=m/n, and z=a-n0*p. Then

    e=a-b=2z+(n0-n1)p,
    D=max(e-1,-e)<=2|z|.                                    (BH6)

For n0=n1 this is immediate. When n0=n1+1, use 0<=p<=1.
The LOW-indicator variance satisfies the exact decomposition

    n*p*(1-p)-n0*p0*(1-p0)-n1*p1*(1-p1)
        = n*z^2/(n0*n1) >=4z^2/n.                           (BH7)

Sum over the actual unequal-node tree. Leaves have zero variance,
so sum z^2/n<=N/16. There are at most L internal levels and the
sum of node lengths on each level is at most N. Cauchy-Schwarz gives

    sum_nodes |z| <=sqrt[(sum_nodes n)(sum_nodes z^2/n)]
                       <=N sqrt(L)/4.

Sum BH4 over the exact node mergers and use BH6. This yields BH1.
The same original binary mask supplies every node and the entire
telescoping variance budget; child counts are never chosen afresh.

## Majority of the physical bits supplies the matching lower

For N=2^k, k odd, write k-bit physical positions. LOW is the monotone
Boolean majority complement: popcount(i)<k/2. The parity hierarchy
reveals one physical bit per level. At every node, fixing that bit
to 0 gives at least as many LOW keys as fixing it to 1, so e>=0 and
D=max(e-1,0)>=e-1.

At any one level, summing e over its nodes is exactly

    #LOW with this bit 0 - #LOW with this bit 1
        =binom(k-1,(k-1)/2).

There are k levels and N-1 internal nodes. Hence
sum_nodes D>=k*binom(k-1,(k-1)/2)-(N-1). Sum the actual lower BH5
over the same completed hierarchy to obtain BH2. Stirling's formula
gives binom(k-1,(k-1)/2)~N/sqrt(2*pi*k), proving the stated order.

The gain is an actual whole-word binary fee from one common variance
budget, rather than an independent N bound per layer. Ordinary keys
have many interacting threshold masks; this argument alone does not
pay that interaction, and the final global asymptotic question remains
the active research objective.

Fresh independent literal insertion probes enumerated every binary
input of every length 2 through 16, checking both D/2<=W<=3D summed
over the true node tree and 4W^2<=9N^2 ceil(log2N). All passed.
Majority masks for k=3,5,7,9,11,13,15 gave moves
1,7,42,241,1206,5506,24942 and passed BH2. These checks are not
substitutes for the all-size variance and binomial proof.
