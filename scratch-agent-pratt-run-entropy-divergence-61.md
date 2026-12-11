# Pratt run entropy diverges: a critical martingale counterexample

2026-10-10. Independent analytic scratch; shared manuscript unchanged.
Uses the exact affine bands proved in
`scratch-agent-pratt-primitive-affine-bands-61.md`.

## Results and scope

Let A_h={u>=1:H(u)=h} be the complete descending Pratt birth band.
For h=p^a, p in {2,3}, let ell be the other prime and r_a the least
ell-power strictly greater than p^a. Let L_{a,c} be the length of
A_{p^a} on its r_a-chain of residue c, with zero lengths retained.
Then

\[
 \boxed{\frac1{p^a}\sum_{c=0}^{r_a-1}
       L_{a,c}\log L_{a,c}\longrightarrow\infty.}   \tag{1}
\]

Here 0 log 0=0. In particular, for the opposite-prime edge inventories
K_2(a) and K_3(a) defined in the preceding note,

\[
 \boxed{K_2(a)/2^a\longrightarrow\infty,
        \qquad K_3(a)/3^a\longrightarrow\infty.}     \tag{2}
\]

This strictly refutes a uniform linear cross-prime band inventory
or a uniform bounded run entropy. A further consequence below is that
the incoming primitive eligible degree is not uniformly O(log u).
No rate of divergence is claimed. These conclusions concern eligible
moves/postbirth interfaces, not simultaneous inversions or total Pratt
comparisons. The complete-band summation below also proves

\[
 \boxed{\frac{E_B}{B\log B}\longrightarrow\infty,}   \tag{13}
\]

strictly refuting the requested O(B log B) static eligible inventory
upper. This is not a lower on actual optimized protected cost or
on actual Pratt moves.

## The exact run transition

Write h_a=p^a, r_a=ell^{b_a}, and m_a=r_a/r_{a-1} for a>=1.
For p=2, m_a is either 1 or 3; for p=3 it is either 2 or 4.
This follows directly from r_{a-1}>h_{a-1}, r_{a-1}<=ell h_{a-1},
and h_a=p h_{a-1}. In both cases genuine jumps m_a>1 occur infinitely
often, since r_a tends to infinity. Also

\[
 1/\ell\le\mu_a:=h_a/r_a<1.                        \tag{3}
\]

Every nonempty r_{a-1}-residue chain is an interval. On passing to
the modulus r_a=m_a r_{a-1}, a chain of length L splits into m_a
phase intervals of lengths L_0,...,L_{m_a-1}. Their sum is L, and
every length is floor(L/m_a) or ceil(L/m_a), including zeros.
The exact affine recursion

\[
 A_{h_a}=\bigsqcup_{t=0}^{p-1}(t r_a+pA_{h_{a-1}})
\]

turns each such phase interval of length L_j into one interval of
length pL_j on an upper r_a-chain: its p copies interleave without
holes. Distinct lower residues modulo r_a map to distinct upper
residues because multiplication by p is invertible modulo r_a.
Hence the exact multiset rule is

\[
 \boxed{L\longmapsto
       (pL_0,\ldots,pL_{m_a-1}).}                  \tag{4}
\]

When m_a=1, this simply doubles the length for p=2. When p=2 and
m_a=3, it splits into three floor/ceiling pieces and doubles each.
For p=3, it splits into two or four pieces and triples each.

## A coupling on uniformly chosen residues

At a=0 choose C_0 uniformly from residues modulo r_0=ell. Since
A_1={1}, its run length L_0 is 1 on one residue and zero elsewhere.
At step a, independently choose J_a uniformly from {0,...,m_a-1}.
If C_{a-1}=c, lift to the lower residue c+J_a r_{a-1} modulo r_a,
and let C_a be p times that residue modulo r_a. The affine translations
are multiples of r_a, so this is precisely the residue of the upper
run. Each C_a is uniform modulo r_a: uniform lifting is uniform, and
multiplication by p is a permutation. This explicitly couples the
actual run distributions at every level.

Let L_a be the length on C_a and let the filtration F_a contain
C_0,J_1,...,J_a. Conditional on F_{a-1}, (4) gives

\[
 \mathbb E[L_a\mid\mathcal F_{a-1}]
       =\frac{p}{m_a}L_{a-1},\qquad
 \mu_a=\frac{p}{m_a}\mu_{a-1}.
\]

Therefore

\[
 \boxed{Z_a:=L_a/\mu_a
 \text{ is a nonnegative martingale},\qquad
 \mathbb E Z_a=1.}                                 \tag{5}
\]

It is integrable at every finite level since each band is finite.
By the standard nonnegative martingale convergence theorem, Z_a
converges almost surely to a finite limit.

## Almost sure absorption

Call a genuine jump active on a path if m_a does not divide L_{a-1}.
At an active jump, every possible phase length satisfies
|L_j-L_{a-1}/m_a|>=1/m_a. The normalized increment is

\[
 Z_a-Z_{a-1}
       =\frac{p}{\mu_a}
          \left(L_j-\frac{L_{a-1}}{m_a}\right).
\]

Since mu_a<1,

\[
 |Z_a-Z_{a-1}|\ge p/m_a\ge
 \begin{cases}2/3,&p=2,\\3/4,&p=3.\end{cases}       \tag{6}
\]

Thus a convergent path has only finitely many active jumps. At every
inactive genuine jump with positive run length, all phase lengths
are equal and L_a=pL_{a-1}/m_a. Since p and ell are distinct primes,
this reduces v_ell(L) by log_ell(m_a)>=1. At a plateau m_a=1,
L_a=pL_{a-1}, so v_ell(L) is unchanged. After the last active jump,
a positive integer run length could not withstand infinitely many
genuine jumps: its finite ell-adic valuation would be exhausted.
Therefore every convergent path must reach zero after finitely many
steps. Zero is absorbing. We have proved

\[
 \boxed{Z_a\longrightarrow0\quad\text{almost surely},
        \qquad\mathbb E Z_a=1\text{ for every }a.}  \tag{7}
\]

The normalized process is critical rather than contractive in mean.
The bounded ratio h_a/r_a does not supply entropy contraction.

## Entropy divergence and the cross-prime inventory

Fix M>1. Since Z_a tends to zero almost surely,
dominated convergence gives E[Z_a 1_{Z_a<=M}] -> 0. Consequently
E[Z_a 1_{Z_a>M}] -> 1. As x log x>=-1/e,

\[
 \liminf_{a\to\infty}\mathbb E[Z_a\log Z_a]
       \ge\log M-1/e.
\]

Letting M tend to infinity proves E[Z_a log Z_a] -> infinity.
Since mu_a stays in [1/ell,1),

\[
 \frac1{h_a}\sum_c L_{a,c}\log L_{a,c}
  =\mathbb E[Z_a\log L_a]
  =\mathbb E[Z_a\log Z_a]+\log\mu_a
       \longrightarrow\infty,                    \tag{8}
\]

which proves (1). These are identities over the uniformly chosen
residue, including the empty chains; the total run mass is h_a.

All opposite-prime eligible gaps are r_a ell^k, k>=0. A run of
length L contributes F_ell(L)=sum_{k>=0}(L-ell^k)_+ edges. For L>=1,

\[
 L\log_\ell L-\frac{\ell}{\ell-1}L
       \le F_\ell(L)
       \le L\log_\ell L+L.                        \tag{9}
\]

For L>=2 this follows from the exact geometric-sum formula in the
preceding note; L=1 is immediate. Summing (9) and using (8) proves
(2). No finite sequence or numerical growth fit is used.

Every such cross-prime edge is primitive. For example H(u)=2^a
forces 3 not to divide u, by exact smooth birth scaling; a gcd of
two endpoints separated by a pure 3-power could only be a 3-power,
so the gcd is 1. The other prime direction is identical.

## Uniform primitive degree O(log u) also fails

Let P_h be the total primitive eligible edge count within the full
band A_h, and let G(h) count all its eligible edges. For h=2^A,
its odd eligible gaps are precisely the pure 3-powers and contribute
K_2(A), all primitive. For any even eligible gap q, the outer affine
split is 2A_{h/2} and r+2A_{h/2}, with r odd. Exactly half its edges
are in each branch. The even branch has gcd at least 2. The odd
branch is primitive: endpoints are odd, and 3 cannot divide an
endpoint with birth 2^A, while their gcd divides the smooth gap.
Thus

\[
 \boxed{P_{2^A}=\tfrac12\bigl(G(2^A)+K_2(A)\bigr).} \tag{10}
\]

The exact full-band formula from the preceding note says
G(2^A)/2^A=sum_{a=1}^A K_2(a)/2^a. By (2) and Cesaro averaging,

\[
 \boxed{\frac{P_{2^A}}{2^A A}\longrightarrow\infty.} \tag{11}
\]

Let p(u) be the incoming primitive eligible degree at endpoint u.
All primitive edges with even gap have odd upper endpoints. There
are exactly h/2 odd endpoints in A_h, and these edges number
(G(h)-K_2(A))/2. Thus some odd endpoint u_A satisfies

\[
 p(u_A)\ge\frac{G(2^A)-K_2(A)}{2^A}
       =\sum_{a=1}^{A-1}\frac{K_2(a)}{2^a}.
\]

This last quantity divided by A tends to infinity, again by Cesaro.
The binary affine digit model also gives

\[
 u_A\le\max A_{2^A}\le2^A(1+3A),\qquad
 \log u_A\le A\log2+\log(1+3A).
\]

Combining these inequalities proves

\[
 \boxed{\frac{p(u_A)}{\log u_A}\longrightarrow\infty.} \tag{12}
\]

These endpoints are coprime to 6, and u_A necessarily tends
to infinity since each fixed endpoint has finite incoming degree.
Thus a pointwise primitive-degree bound C log u is itself false.
An individual band lies in an O(h log h) window, so (11) alone does
not yield (13). The following summation pays for that window factor
by selecting logarithmically many disjoint complete birth bands.

## Complete-band summation: the static O(B log B) target is false

Let h=2^A3^D and M_h=max A_h. From the affine recursion, for a prime
p dividing h and the least other-prime power r>h,

\[
 \frac{M_h}{h}=\frac{M_{h/p}}{h/p}+\frac{(p-1)r}{h}.
\]

Since r<=3h for p=2 and r<=2h for p=3, induction from M_1=1 gives

\[
 M_h\le h\bigl(1+4(A+D)\bigr)
       \le h\bigl(1+4\log_2h\bigr).                \tag{14}
\]

Now fix any R>0. By (2), there is an integer L such that
K_2(a)/2^a>=R and K_3(d)/3^d>=R whenever a,d>=L. The exact normalized
full-band formula therefore yields, uniformly in A,D,

\[
 \frac{G(2^A3^D)}{2^A3^D}
 \ge R\bigl((A-L+1)_++(D-L+1)_+\bigr)
 \ge R(A+D-2L).                                   \tag{15}
\]

For integer B tending to infinity, put t=log_2B and

\[
 X=\frac{B}{2(1+4t)},\qquad
 d_A=\left\lfloor\log_3(X/2^A)\right\rfloor,
 \qquad h_A=2^A3^{d_A},
 \quad 0\le A\le\lfloor\log_2X\rfloor.             \tag{16}
\]

All h_A are distinct Pratt births because their 2-adic valuations
are the different indices A. They satisfy X/3<h_A<=X.
By (14), their entire bands lie below B/2, hence every edge counted
by G(h_A) is present in E_B. Their birth bands are disjoint, so these
counts may be summed without duplication. Since log X/log B tends
to 1, for all sufficiently large B (with the threshold permitted
to depend on R and L),

\[
 \#\{h_A\}\ge t/2,\qquad
 A+d_A\ge\log_3h_A\ge\frac{\log2}{2\log3}t,
 \qquad
 A+d_A-2L\ge\frac{\log2}{4\log3}t.                \tag{17}
\]

Equations (15)--(17) give the explicit lower

\[
 E_B\ge\sum_A G(h_A)
   \ge\frac{R\log2}{24\log3}Xt^2
   =\frac{R\log2}{48\log3}\frac{Bt^2}{1+4t}
   \ge\frac{R}{240\log3}B\log B                  \tag{18}
\]

for t>=1 and B sufficiently large. The constant in the last inequality
does not depend on R. Since R is arbitrary, (18) proves (13) as a
limit, not merely along a subsequence.

All endpoints and their differences in this lower lie below B/2;
the full-Pratt birth gaps agree with the truncated word below B.
Thus (18) is a lower for the precise static inventory in the task.
The established analytic range is now

\[
 B\log B=o(E_B),\qquad
 E_B=O\bigl(B\log B\log\log(B+2)\bigr).            \tag{19}
\]

There is no claimed explicit unbounded factor in the lower, no
matching rate, and no assertion that all eligible edges can be
simultaneously charged as moves on any one input.

## Verification

The companion verifier independently reconstructs full bands by
Pratt semigroup births and checks the exact run law, uniform lifting,
conditional mean identity, active-jump increment lower bound, and
the exact primitive-band formula (10). It also checks the full-band
maximum bound and the distinct selected births used in (16).
The asymptotic statements
are proved above via the martingale, not extrapolated from diagnostics.

Verification passed 15 exact run transitions, 3,371 uniform residue
lifts, 417 active-increment lower checks, nine primitive-band identities,
27 full-band maximum bounds, and four selected-birth shell checks.
The note has 26 balanced display-math delimiter pairs.
