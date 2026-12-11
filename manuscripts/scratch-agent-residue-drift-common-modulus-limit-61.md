# Residue-drift protection and its common-modulus limitation

2026-10-11. Independent audit note; the shared manuscript and registered
constructive lower are unchanged. This isolates the exact drift lemma
used by periodic high/low sources and gives a low-comparison-budget prefix
that defeats every growing modulus simultaneously.

## 1. Generic drift lemma

Let N be even and let d|N/2 be divisible by 8. Put a periodic binary
source on positions p=jd+r, 0<=r<d: high at residues r<d/2 and low at
r>=d/2. Let P be ANY finite prefix of complete positive gaps, in any
order and with repetitions. Define

    D(d,P)=sum_(g in P) floor((N-1)/g) dist(g,dZ),

where dist(g,dZ)=min_{z in Z}|g-zd|.

During one complete g-sort, every token remains on one g-chain, so its
net displacement is k g with |k|<=floor((N-1)/g). Its residue change
modulo d is therefore bounded by
floor((N-1)/g)dist(g,dZ) in absolute value. Summing over the actual
chronological prefix gives total signed residue drift at most D; this
requires no matching assumption and remains valid for arbitrary repeated
passes.

If D<d/8, then every token at a prefix-exit position with residue
r in [d/8,3d/8) originated in the high residue half, and every position
with residue r in [5d/8,7d/8) originated in the low half. More precisely,
for any D<d/2 the high-safe interval is

    [D,d/2-D),

and the low-safe interval is

    [d/2+D,d-D).

For D<d/8 each has width d/2-2D. In each physical half there are
N/(2d) copies of the period, so the first-half forced high and
second-half forced low counts are

    M=(N/(2d))(d/2-2D).

They form M^2 binary inversions at prefix exit. This is an actual
retained threshold reserve; it is not a static residue claim.

If every subsequent gap is <beta and the tail includes complete gap 1,
then each successful high/low exchange at physical span g removes exactly
g binary inversions. Hence

    W_tail >= M^2/beta.                          (RD1)

The same identity holds for every elementary insertion exchange,
including chain length greater than two.

## 2. A low-comparison-budget prefix that defeats all moduli

The drift criterion cannot be inferred from a low comparison budget.
Let m>=16 with N>=4m and take the prefix containing each gap

    P_m={m,m+1,...,2m-1}

once, in any order. Every gap is at most N/2 for large N, so
floor((N-1)/g)>=N/(4m).

For any candidate d with 2<=d<=N/2, split two cases.

For every d>=m, the m consecutive gaps represent distinct residues
modulo d. The sum of distances of any m distinct residues to dZ is at
least \(\lfloor m^2/4\rfloor\) (choose the m residues closest to zero
to minimize it). For d<m, partition the interval into complete d-blocks;
the distance sum in one block is at least \(\lfloor d^2/4\rfloor\), so
the same conclusion follows with \(\lfloor m/d\rfloor\) blocks. Since

    floor((N-1)/g) >= N/(4m)       (m<=g<2m, N>=4m),

we obtain, uniformly for 2<=d<=N/2,

    D(d,P_m) >= N/(4m)*floor(m/d)*floor(d^2/4)   (d<m),
    D(d,P_m) >= N/(4m)*floor(m^2/4)              (d>=m).

For m>=16 and N sufficiently large both quantities exceed d. Thus
**every** modulus d in [2,N/2] has D(d,P_m)>d. In particular m may be
ceil(log N), or even a fixed constant at least 16; the prefix comparison
cost remains O(Nm).

Its mandatory comparison budget (the number of gap-chain comparison
opportunities, regardless of success) is at most

    sum_(g=m)^(2m-1)(N-g) < Nm=O(Nm).

Therefore the residue criterion can fail after a prefix whose mandatory
budget is O(Nm); this statement does not upper-bound the prefix's actual
successful moves. In particular it is a cut obstruction, not a complete
schedule cost bound.
This prefix itself need not sort the refined distinct-rank source. For
example, with N=256,m=d=16, the periodic rank refinement still has
1,808 ordinary inversions after the complete prefix gaps 16,...,31.
The prefix only proves that budget smallness does not imply a common
protected modulus.

The even smaller one-gap prefix {1} gives D(d,{1})=N-1 for every d>1,
but its gap-1 pass can have quadratic comparison cost. The consecutive
length-m prefix shows the obstruction without using gap 1; its displayed
O(Nm) figure is only the mandatory comparison budget, not an actual-move
upper bound.

## 3. Exact scope

The drift lemma is valid for arbitrary actual prefixes and repetitions.
The killer prefix does not assert that every rank source becomes cheap or
expensive; it only shows that a proof relying on one modulus with small
D cannot cover arbitrary low-budget schedules. A positive application
must extract a large-gcd gap subword, or carry several moduli jointly.
No universal lower or upper follows from RD1 alone.

## 4. Audit

The accompanying verifier checks net displacement bounds on literal
complete insertion passes, the safe residue intervals, binary inventory
and tail identity, and exact integer lower bounds for the consecutive
length-m killer prefix. It does not enumerate permutations or infer an
asymptotic claim from finite samples.
