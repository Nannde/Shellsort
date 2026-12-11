# A sub-Pratt word defeats every contiguous local drift test

2026-10-11. Independent proof and verifier; shared manuscript and registered
files unchanged. The construction is a descending gap word with
B_N=Theta(N log^2 N/log log N). For EVERY contiguous local block length m,
the strengthened residue-drift test fails at every cutoff beta<=m/4 and
every admissible even modulus d<=m/2. At larger cutoffs its binary-root
payment certificate is at most m. This obstructs the criterion-based
space-allocation variational lower. It does NOT bound actual worst-input
cost or show that actual reserves fail to survive.

## 1. Local criterion and the goal

For the original descending word Q and a rank block of length m, let

    D_m(d,beta)=sum_(g in Q, g>=beta)
                   floor((m-1)/g) dist(g,d Z).       (AL1)

Gaps g>=m are actual no-ops on an autonomous rank block and have zero
weight in AL1. The strengthened completed-pass sufficient criterion is
D_m(d,beta)<d/4, with d even and 2<=d<=m/2. It supports arbitrary unaligned
m and one actual periodic source in that block. The construction below
makes this SUFFICIENT TEST fail; actual prefix protection may still hold
for reasons not captured by AL1.

The full-length top-half killer alone does not suffice because its gaps
are inert on smaller blocks. We put distinct gap sets in every dyadic
physical band and exploit accumulated small errors to save a log-log
factor in their total count.

## 2. A small distinct gap set kills all smaller moduli at one scale

Fix a dyadic M>=256, H=M/2, and the integer gap interval

    I_M={H,H+1,...,M-1}.

Define

    r_M=ceil(max(128,16 ln M/ln ln M)).               (AL2)

There exists an r_M-element DISTINCT subset G_M of I_M such that

    sum_(g in G_M) dist(g,d Z)>d/4
       for every integer 2<=d<=M/2.                 (AL3)

We prove this by sampling uniformly WITHOUT replacement.

First r_M<=H. For M>=256, ln ln M>=1, so the nonconstant expression in
AL2 is at most 16 ln M. At M=256, 16 ln M+1<M/2, and the difference
M/2-16 ln M-1 increases thereafter. Also 128<=M/2. Thus the prescribed
distinct sample always exists.

For d<r_M, the residue-arc lemma gives at least H/8 members of I_M with
dist(g,d Z)>d/4. Indeed each full period has
d-(2 floor(d/4)+1)>=d/4 such residues, and I_M contains floor(H/d)
complete periods, with floor(H/d)>=H/(2d). The event

    E_d: sum_(g in G_M) dist(g,d Z)<=d/4

requires avoiding every such individual bad gap. Sampling without
replacement therefore gives

    Pr(E_d)<=(7/8)^r_M.                            (AL4)

There are fewer than r_M moduli in this branch.

For d>=r_M, call a sampled gap small if dist(g,d Z)<=d/(2r_M). In one
residue period the number of small residues is at most d/r_M+1<=2d/r_M.
Since H>=d, the number of small members of I_M is at most

    (floor(H/d)+1)(2d/r_M)<=4H/r_M.

Thus their population fraction p_d is at most 4/r_M. If E_d holds, at
least ceil(r_M/2) sample positions are small: more than r_M/2 values
strictly exceeding d/(2r_M) would already have sum greater than d/4.

For any FIXED k sample positions, the chance all are small is

    (number_small)_k/(H)_k <= p_d^k,

where the falling-factorial quotient applies because the sample is
distinct. A union bound over the possible small-position subsets gives

    Pr(E_d)<=2^r_M(4/r_M)^(r_M/2)
             =(4/sqrt(r_M))^r_M.                   (AL5)

There are at most M moduli in this branch. Hence the probability of any
failure of AL3 is at most

    r_M(7/8)^r_M + M(4/sqrt(r_M))^r_M.             (AL6)

This bound is strictly below 1. The first summand is decreasing for
r_M>=128 and is at most 128(7/8)^128<1/4. To bound the second, write
L=ln M and r0=16L/ln L. The function

    f(r)=r((1/2)ln r-ln 4)

is increasing for r>=16, and r_M>=r0>16. Therefore

    f(r_M)>=f(r0)
       =8L(1-ln ln L/ln L)
       >=8(1-1/e)L>5L,

using ln x/x<=1/e with x=ln L>0. Consequently the second summand is less
than M^(-4). This proves the existence of AL3, with DISTINCT gaps; no
repeated inert pass is used to inflate the drift sum.

One may define G_M as the lexicographically first subset satisfying AL3.
The existence proof does not claim that exhaustive construction is fast.
The verifier supplies explicit small-scale sets by seeded finite samples
and checks their entire modulus range exactly.

## 3. Three deterministic gaps cover the larger moduli

Add

    T_M={M/2,3M/4,M-1}.                            (AL7)

For every integer M/2<=d<=M, at least one member has dist(g,d Z)>d/4.
This is a separate elementary statement, not a probability extension.

If d>2M/3, the gap M/2 has distance d-M/2>d/4. If M/2<=d<3M/5, the
gap 3M/4 has nearest multiple d (with a tie at d=M/2), and its distance
3M/4-d>d/4. In the remaining range 3M/5<=d<=2M/3, the gap M-1 lies
between d and 2d. Both candidate distances exceed d/4:

    (M-1-d)-d/4 >= M/6-1>0,
    (2d-M+1)-d/4 >= M/20+1>0.

The first inequality uses M>=256; no small-scale rounding is hidden.
Thus AL7 covers all larger local moduli with only three extra gaps.
Duplicates inside G_M union T_M are removed.

## 4. One descending word works at EVERY local length

For an arbitrary global N>=256, take every dyadic M=2^j<=N with j>=8.
Choose G_M as above, and put

    Q_N = {1,2,...,255} union
          union_(8<=j<=floor(log2 N)) (G_(2^j) union T_(2^j)),

in strictly decreasing order. Every gap lies below N. The phases use
disjoint physical gap bands [M/2,M), apart from the harmless small-band
overlap at M=256 and possible duplicates in each T_M. No repeats or suffix
after 1 occur. Every pass is below all earlier gaps, so semigroup-redundant
pass deletion leaves the word unchanged. A rank-0-at-position-q witness
also proves each pass actually nonredundant, without summing those
separate witnesses into a worst-input lower.

Fix ANY integer local length 4<=m<=N and ANY cutoff beta<=m/4. If m>=256,
take M=2^(floor(log2 m)), so

    M<=m<2M,    beta<=m/4<M/2.

Every gap of G_M union T_M lies in [M/2,M), hence is active on the m-block
and occurs in its prefix before the cutoff. Its local drift weight
floor((m-1)/g) is at least 1.

For d<=M/2, AL3 gives D_m(d,beta)>d/4. For M/2<d<=m/2<M, AL7 gives one
gap whose own weighted contribution exceeds d/4. Thus

    D_m(d,beta)>d/4
       for EVERY admissible even 2<=d<=m/2.         (AL8)

In fact the arithmetic statement covers all integer d in that range.
For m<256, Q_N contains EVERY local gap. Apply the residue-arc lemma to
the full interval {ceil(m/2),...,m-1}. It contains a bad gap for every
integer 2<=d<=floor(m/2), all active and above beta. This proves AL8 for
the small lengths too. Lengths below 4 have no admissible even d.

The proof is independent of the global rank block's offset. In increasing
physical/rank direct sums, complete global sorts restrict exactly to
their within-block chain sorts. Therefore padding or the comparison guard
does not alter AL8, and no global inactive gap has been counted as a
local payer.

## 5. The actual mandatory budget is strictly sub-Pratt

Write A=floor(log2 N). For large j,

    r_(2^j)=Theta(j/ln j).

The finitely many max-128 phases contribute O(A), and

    sum_(j=8)^A r_(2^j)=Theta(A^2/ln A).            (AL9)

For an elementary upper, split at sqrt(A): the smaller indices contribute
O(A), while ln j>=ln A/2 for the rest, giving O(A^2/ln A). For a lower,
the last A/2 indices each contribute Omega(A/ln A). Adding three gaps per
phase and the 255-gap baseline does not change this order.

Since every gap costs at most N,

    B_N(Q_N)=O(N A^2/ln A).

For the lower, use phases 9<=j<=A-1. Their G_M sets are disjoint from one
another and from the small baseline, and each of their gaps is below N/2.
Thus every one pays at least N/2 mandatory comparisons. AL9 on these
phases yields

    B_N(Q_N)=Theta(N log^2 N/log log N)
             =o(N log^2 N).                        (AL10)

This budget belongs to the normalized ACTUAL word. It is not an inventory
count which disappears under preservation simplification.

## 6. Consequence for the local drift variational certificate

For any one allocated local rank block of length m, AL8 rules out every
cutoff beta<=m/4 under the strengthened test. If beta>m/4 instead, even
the largest possible binary root inversion stock is floor(m^2/4). Its
certificate obtained by bounding all remaining crossing gaps by beta
has numerical value at most

    floor(m^2/4)/beta < m.                         (AL11)

Thus every useful local root application of this criterion either fails
its sufficient hypothesis or supplies at most a constant per-position
coefficient. For genuinely space-allocated ordered rank blocks of lengths
m_i with sum_i m_i<=N, their safely additive root certificates sum to at
most N. Adding the mandatory comparison contribution gives only
B_N(Q_N)+O(N) through this particular variational interface.

AL11 is an upper on the supplied numerical LOWER CERTIFICATE, not on the
block's actual moves. A source may retain actual reserve even when AL1
is large, may make many swaps before the cutoff, or may pay additional
child reserves outside this root argument. A common laminar rank flag
can reuse positions and is not a disjoint physical-space allocation.
Likewise moving or nonuniform supports need not be equivalent to an
autonomous contiguous local word. None of those constructions is ruled
out by this theorem.

The universal Poonen comparison lower continues to apply to Q_N. We have
not proved an improved worst-input upper, a matching move lower, or that
this word beats Pratt. The construction is a concrete descending candidate
and a precise obstacle to claiming that low B forces a useful local d,beta
for this drift test at some scale.

## 7. Audit and concrete artifact

Run python verify_agent_all_local_drift_obstruction_61.py. It checks the
sample-size and probability inequalities for 2,041 exact dyadic parameter
scales, generates distinct phase sets at M=256,...,4096, and checks every
phase modulus and every deterministic large-modulus case. On the concrete
N=1024 word it checks ALL local lengths 4,...,1024 and ALL admissible even
moduli, using actual local weights. It also executes same-input pass
nonredundancy witnesses and five guarded local rank-block executions.

All 130,816 local length/modulus tests passed. The concrete word has 515
distinct gaps and exact mandatory budget 346,321. The audit JSON saves its
full gap word and all generated phase sets for independent review. These
finite values are not used to infer asymptotic rates; AL2-AL10 prove them.
