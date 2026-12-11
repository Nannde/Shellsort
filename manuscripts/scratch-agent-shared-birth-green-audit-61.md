# Shared birth-rank Green packing: audit, telescoping boundary, and finite diagnostics

2026-10-10. Independent note; shared main text unchanged. The shared-input
theorem is correct for arbitrary gap words, including repeated gaps and
non-descending words. A strict Pratt example identifies its limitations.

## Formal simultaneous-input proof

Fix a block length B and any gap word `h_1,...,h_k`. Let
`S_0={0}`, `S_j=<h_1,...,h_j>`, truncated when counting below B. For each
endpoint u<B define birth time `tau(u)=min{j:u in S_j}`, with tau(0)=0 and
tau(u)=infinity if it never appears. Assign distinct initial ranks in
increasing order of

`(tau(B-1-i), i)`

over physical positions i. Tie order i simply makes the ranks distinct; it
does not create an extra assumption on the gap word.

At the beginning of pass j, put `K_j=|S_{j-1} cap[0,B)|`. The lowest K_j
initial ranks occupy precisely the reflected set

`L_j={i:B-1-i in S_{j-1}}`.

This static binary mask is sorted for every earlier gap h_l: if a later
same-chain position i+h_l is low, then its reflected endpoint
`B-1-i-h_l` belongs to S_{j-1}, so adding h_l shows `B-1-i` belongs too.
Thus no earlier complete gap sort changes this binary threshold word.
Threshold projection commutes with a complete chain sort. Consequently
the *actual* word immediately before pass j has the same low/high mask L_j,
even though its individual ranks may have moved substantially.

Every binary inversion in the target h_j chains is therefore an actual
rank inversion. Reflection bijects those binary pairs with

`(u,v):u notin S_{j-1}, v in S_{j-1}, u-v=a h_j, a>=1, u<B`,

whose number is exactly Gamma_{h_j}(S_{j-1};B). Hence the same input obeys

\[
 \boxed{\kappa_{h_j}\ge\Gamma_{h_j}(S_{j-1};B)\quad\text{for every }j,
 \qquad\sum_j\kappa_{h_j}\ge\sum_j\Gamma_{h_j}.}
 \tag{B1}
\]

K_j=0 or B causes no problem: the binary cut is constant and Gamma is zero.
Repeated gap h_j already lies in S_{j-1}, so it also has Gamma zero.
No assertion is made that the entire rank word is fixed before every pass;
only that pass's selected birth threshold is fixed by all its predecessors.

Copy this one block input into increasing disjoint rank-band blocks of
length B, with any final short block sorted. Cross-block pairs are already
rank ordered under every gap, so no complete gap pass moves a token across
these blocks. Inversions inside each copy remain actual; the lower multiplies
by floor(D/B). This needs no divisibility of D by B.

## Exact creation accounting and quadratic universal upper

For a newly born endpoint u at pass j, define

`m_j(u)=#{a>=1:u-a h_j in S_{j-1}}`.

The creation identity gives

\[
 \sum_j\Gamma_j
 =\sum_{u\in S_k\setminus\{0\},\,u<B}m_{\tau(u)}(u)
 =(B-1-g_k)+\sum_{u\text{ born}}(m_{\tau(u)}(u)-1),
 \tag{B2}
\]

where `g_k=|[1,B)\S_k|`. Every born u has m>=1: any representation using
h_j and old generators may be written `u=v+a h_j`, v old.

Each ordered Green pair `(u,v)` appears at most once because u has only
one birth time. Its endpoints satisfy `0<=v<u<B`. Therefore

\[
 \boxed{B-1-g_k\le\sum_j\Gamma_j\le\binom B2.}
 \tag{B3}
\]

The lower telescopes endpoint counts; the excess in (B2) is the precise
extra multiplicity retained by the certificate. No universal O(B log B)
upper follows: the pure Hibbard single-target result already supplies
Omega(B^(3/2)) Green energy at an appropriate target and cutoff. Thus the
certificate is not killed by a universal linear/near-linear telescope.

## A strict linear telescope for complete descending Pratt gaps

Suppose at each target h, every relevant multiple a h<B with a>=2 is already
in S_before. Then a Green pair cannot have lag a>=2: both its predecessor
and a h would be old, making its upper endpoint old. Only lag 1 remains.
Every new endpoint is then of the form old v+h, and has exactly one Green
predecessor. Hence

`Gamma_h=|S_after\S_before|`,

and the sum is exactly B-1-g_terminal.

This condition holds for complete descending Pratt gaps `2^a3^b<D`, at any
B<=D. For each target h, the literal parents 2h and 3h are Pratt gaps and
were executed earlier whenever they are below B. Every integer a>=2 is
in <2,3>: even a uses 2h; odd a>=3 uses 3h plus 2h multiples. If such a parent
is not below B, it is not needed for a relevant a h<B. This handles the
finite top boundary rather than presuming both parents are always legal.
The final gap 1 gives S_terminal all nonnegative integers. Thus

\[
 \boxed{\sum_j\Gamma_j=B-1\quad\text{for full descending Pratt, all }B\le D.}
 \tag{B4}
\]

This does not say the birth-rank actual orbit costs B-1, or that Pratt is
linear. Many actual inversions are not charged by the one selected birth
cut per pass. Pratt has its known pass/comparison overhead independently.

## Exact finite measurements

`diagnose_agent_shared_birth_green_61.py` computes each Gamma in O(B) per
pass by residue-prefix counts on the old semigroup, updates closure exactly
by an unbounded-coin scan, constructs the one birth-rank input, and runs
standard linear insertion on it. It verifies the per-pass inequality (B1).
No optimizer is used. The JSON output is
`scratch-agent-shared-birth-green-diagnostics-61.json`.

The families are complete descending Pratt, pure Hibbard, and the four-family
dyadic union `(2^j-1,3*2^j-1,2^j+1,2^j)` with legal gaps deduplicated. All
array sizes 2^k for k=6,...,16 were checked.

An additional independent inline exhaustive audit used every legal gap word
of length 0,...,3 for B=2,...,7: 559 cases, including repeats and non-descending
orders. Every per-pass actual inequality (B1) and pair-count upper (B3) passed.

| D | family | passes | sum Gamma | max Gamma | sum/(D log2 D) | birth-input actual moves | actual/(D log2 D) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1,024 | Pratt | 40 | 1,023 | 91 | 0.09990 | 5,141 | 0.50205 |
| 1,024 | Hibbard | 10 | 4,827 | 3,155 | 0.47139 | 8,999 | 0.87881 |
| 1,024 | union | 34 | 2,617 | 874 | 0.25557 | 8,245 | 0.80518 |
| 16,384 | Pratt | 73 | 16,383 | 1,042 | 0.07142 | 145,138 | 0.63275 |
| 16,384 | Hibbard | 14 | 279,737 | 182,019 | 1.21956 | 543,551 | 2.36969 |
| 16,384 | union | 50 | 161,336 | 53,902 | 0.70337 | 599,428 | 2.61330 |
| 65,536 | Pratt | 94 | 65,535 | 3,758 | 0.06250 | 731,009 | 0.69714 |
| 65,536 | Hibbard | 16 | 2,211,148 | 1,428,227 | 2.10872 | 4,299,679 | 4.10049 |
| 65,536 | union | 58 | 1,295,943 | 429,466 | 1.23591 | 4,918,025 | 4.69019 |

At D=65,536, normalized `max Gamma/(D log2 D)` is respectively 0.00358,
1.36206, and 0.40957. The measured birth-input actual totals are substantially
larger than the Green sum in every listed case; in particular the Pratt
orbit is not an exact B-1 move orbit.

The Pratt equality is a proved identity, not an extrapolation. Growth of the
other normalized ratios is diagnostic only; this table by itself does not
prove an asymptotic rate for the shared birth input or for sum Gamma. Existing
same-input Hibbard/union lower theorems remain separate general proofs.

## Consequence for further lower-bound work

The theorem safely shares a physical block across all birth cuts and removes
the disjoint-block constraint for this nested sequence. It still tests only
one changing threshold per pass. A target made cheap by completed 2h/3h
parents has no multiplicity excess in (B2), although its actual execution or
the ancestors' executions may be expensive. Extending the certificate to
several cuts per pass, or packing non-birth rank inversions, needs a new
same-input accounting argument. One must not infer such a theorem merely
from the validity of (B1).
