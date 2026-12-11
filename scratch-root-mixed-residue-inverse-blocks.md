# Inverse blocks with arbitrary gap residues and an explicit separation gate

2026-10-11. Root independent continuation. This removes the common
residue-1 assumption of300 at the cost of an explicit scale-separation
condition. The construction uses one original finite input. It is not a
lower bound for arbitrary inserted mixing passes or all Shellsort words.
No Lean verification or literature-priority claim is made.

## 1. General statement

Fix an integer period r>=2 and positive gaps q_0<...<q_(L-1). Write

    g_j=gcd(q_j,r), m_j=r/g_j,
    D_0=0, D_(j+1)=D_j+(m_j-1)q_j.

Suppose every effective stage satisfies

    q_j>2D_j whenever m_j>1.                             (MB1)

Stages with m_j=1 are identity passes and can be omitted; let L count
the remaining stages. Set D=D_L>0. For N>=16LD there is an explicit
r-sorted permutation of N distinct ranks such that the chronological
word q_(L-1),...,q_0 makes

    W >= (N/4) sum_j(m_j-1).                             (MB2)

The construction is also r^2-sorted. Extra passes whose gaps are
multiples of r are inert everywhere. Extra passes whose gaps exceed2D
are inert everywhere on the numerical source and its finite history.
No claim is made about inserting other gaps.

For fixed r and a fixed finite word, this particular source family has
exact limiting move density sum_j(m_j-1)/2 as N tends to infinity.
This does not assert that this density is the worst possible one.

## 2. A block reversal on every residue cycle, without coprimality

For a step q put g=gcd(q,r), m=r/g, h=q/g. For any integer i let
u=i mod g and define

    s=h^(-1)*((i-u)/g) mod m,
    T_q(i)=i+q(m-1-2s).                                 (MB3)

When m=1 use T_q(i)=i. The inverse h^(-1) exists modulo m. Along a
q-chain u is fixed and s increases by1 modulo m. Thus T_q reverses
disjoint blocks of m consecutive q-chain positions. Its destination
phase is m-1-s, so T_q is an involution. It commutes with translation
r: (i-u)/g changes by m and hence s does not change.

Begin with X_0(i)=i on all integers and set

    X_(j+1)=X_j composed with T_(q_j).                    (MB4)

Each X_j is a bijection satisfying X_j(i+r)=X_j(i)+r, hence is
r-sorted. It has the uniform displacement bound

    |X_j(i)-i|<=D_j.                                    (MB5)

This follows by composing the previous displacement bound with the
at-most(m_j-1)q_j position displacement in MB3. Under MB1,
X_j(i+q_j)-X_j(i)>=q_j-2D_j>0. Therefore X_j is q_j-sorted.
Its composition with the block reversal is sorted back to X_j by one
complete q_j insertion pass, costing choose(m_j,2) per reversed block.
The infinite interior density is (m_j-1)/2, at every stage of the same
history. Nothing in this argument requires a common residue or a
divisibility relation between different gaps.

## 3. A finite displacement-envelope locality lemma

Restrict X_L to positions0,...,N-1, keeping its numerical values until
the end of the analysis. The initial array satisfies |x_i-i|<=D.
Every complete gap pass preserves this same bound. Indeed on each
gap-chain the sorted values of an input bounded coordinatewise between
i-D and i+D remain between those two already sorted sequences: sorting
order statistics is monotone in each coordinate. Thus every actual
finite intermediate array satisfies

    |x_i-i|<=D.                                         (MB6)

Every reference state X_j also satisfies MB6. In either array an
inversion can only have physical distance below2D. A token initially
at i, with value z, also satisfies |z-i|<=D and, after its pass, is
at a position within D of z. Its physical displacement is at most2D.
The final position is determined by its earlier-larger/later-smaller
counts in its gap-chain; all those endpoints are within2D of i.

Consequently, if actual and reference inputs agree on[B,N-B), their
completed q sorts agree on

    [B+4D,N-B-4D).                                      (MB7)

For a reference output token in this smaller interval, its input site
is within2D, and every position determining its displacement is within
another2D. They all lie in the old agreement interval, giving the same
actual output position and value. On the infinite reference the token
has only finitely many inversions; its finite count formula is valid.

## 4. Actual finite lower bound, including all boundary losses

Before the kth chronological pass the agreement margin is at most
B=4D(k-1). A full reversed block has span(m_j-1)q_j<=D. Every block
meeting the old agreement interval with an additional D margin is
wholly inside it. Those complete blocks cover at least

    N-2B-2(m_j-1)q_j

positions. Counting their original inversions in the finite array gives

    W_(q_j)>=(m_j-1)/2 * [N-2B-2(m_j-1)q_j].             (MB8)

The bracket is at least N-(8L-6)D and is therefore at least N/2 when
N>=16LD. This proves MB2, pass by pass, on the same finite source.
Increasing rank-standardization leaves every cost and order relation
unchanged and produces a usual permutation of0,...,N-1.

The exact asymptotic source density follows as well. Complete interior
blocks give the lower with an O(LD) boundary. Reference inversions have
the specified density, and all possible discrepancies involve only
O(LD) boundary positions with partners within2D. For a fixed word this
is an O(LD^2) quantity independent of N. Hence the finite cost divided
by N converges to sum_j(m_j-1)/2.

For extra large-gap passes, MB6 gives x_(i+h)-x_i>=h-2D>0 when h>2D,
so they are literally inert. For extra r-multiple passes, retained
r-sortedness proves inertness. Both kinds leave the same histories
and the same lower intact; extra comparisons can only add cost.

## 5. Arbitrary residue mixing at a sparse scale spacing

A simple sufficient condition for MB1 is

    q_(j+1)>=2r q_j.                                    (MB9)

Indeed sum_(i<j)q_i<q_j/(2r-1), so
2D_j<=2(r-1)sum_(i<j)q_i<q_j. This works for all gap residues.
If gcd(q_j,r)=1 for all j, every stage has m_j=r and contributes the
same linear-in-r density. If gaps share divisors with r, their exact
cycle length m_j accounts for the reduced contribution instead.

Suppose the effective gaps are coprime to r and their successive
ratios lie in[2r,Cr] for a fixed C>2, ending in gap1 in chronological
order. Let Q be the largest gap. Then L=Theta(log Q/log r), and
D<2rQ. Under N>=32LrQ, MB2 gives

    W=Omega(Nr log Q/log r)                              (MB10)

on a Fix(r^2) input. One may add arbitrarily many higher gaps exceeding
2D and arbitrary r-multiple gaps. If Q is chosen of order N divided
by a sufficiently large multiple of r log N, then log Q=Theta(log N)
for polylogarithmic r, giving the familiar obstruction to the proposed
cheap local merger at r^2~logN/loglogN, now with arbitrary coprime
residue mixing. This is a conditional theorem about the stated entire
effective word, not a license to discard unaccounted passes of a word.

## 6. Exactly what remains open

The displacement estimate is deliberately quantitative. MB1 need not
hold when successive scales have bounded ratio while r grows. Then a
reversed-block preimage can fail the next required sortedness. Likewise,
inserting one useful gap outside the two inert categories can alter
the constructed source and invalidate its later restoration.

Thus changing residues alone cannot rescue a sufficiently separated
column of this type. Densely interleaved useful gaps remain a genuine
escape, as do schedules not based on completed child mergers. The
unrestricted optimum is still unresolved. The next question is whether
those dense passes admit a new actual-state upper bound or necessarily
incur compatible costs, rather than assuming they are removable.
