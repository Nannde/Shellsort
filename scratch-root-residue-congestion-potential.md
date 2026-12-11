# Recovered static rank-count potentials: a uniform nondivisor comparison improvement

2026-10-11. Root completion and mathematical audit of work by global_potential_61 (gpt-6.1-sol/high). That agent's service stopped with a 403 quota error before writing its note and rerunning the latest verifier. Its saved draft verifier and earlier audit are preserved as provenance, not presented as a matching frozen triple. Root writes this complete proof and a new verifier/audit fork. No Lean verification. The final arbitrary-word optimum remains open.

## 1. A fast exact count map independent of gap magnitude

Start with k-sorted threshold cutoffs a=(a_0,...,a_(k-1)). First assume gcd(k,q)=1. Group q-chain roots s in [0,q-1] by s mod k=t, with s=t+k*l. Let

    V_j=k*a_((t+q*j)mod k)+(t+q*j)mod k-q*j, 0<=j<k.

The chain's exact low-key count is

    c_s=sum_(j=0)^(k-1) ceil((V_j-s)/(k*q)).

For the j-th residue phase, original sites have physical form s+q*j+k*q*u, u>=0. Its cutoff inequality is s+k*q*u<V_j. Since V_j-s> -k*q, each displayed ceiling is nonnegative and counts exactly those u. Summing gives c_s, with no infinite signed-count ambiguity.

As s=t+k*l varies in the finite root range, each summand changes only at the possible breakpoint V_j mod(k*q), when that breakpoint lies inside the root range. All breakpoints are congruent to t mod k. Thus at most k+1 intervals have constant c_s. For every root in such an interval, output colors at positions s+q*v are identical as functions of v modulo k. If the interval contains B roots, its contribution to output color r is

    B * #{0<=v<c_s : v==(r-t)*q^(-1) mod k}.

This is an explicit floor count. Enumerating at most k root residue groups and k+1 intervals per group, with O(k) work per interval, gives O(k^3) arithmetic operations independent of q. With g=gcd(k,q), split the g invariant physical residue classes and apply the coprime formula with dimension k/g and gap q/g: total O(k^3/g^2). Bit cost still depends on numerical operand sizes. This improves the q-dependent transition interface; it is not a worst-cost upper by itself.

## 2. Bounded normalized count graphs and exact gross action

If entry is both k-sorted and p-sorted, its threshold cutoffs satisfy

    a_((r+p)mod k) <= a_r+floor((r+p)/k), 0<=r<k.

Normalize a by subtracting min a from every coordinate. For coprime k,p the inequalities bound all differences, so the reachable normalized lattice is finite. Adding the next rank of original color r means a->a+e_r, allowed exactly when the inequalities remain valid. Normalize again to form a directed graph.

The moves of any fixed local word are traced by the exact count map and the physically smaller keys to the right of the new rank's site. Common translation of all cutoffs shifts physical positions by k and leaves these gross actions unchanged. Therefore every actual finite input projects to this graph with the exact per-rank cumulative fee L(a,r;w), without rank-distance weights or independent stage maxima.

A static integer potential h with denominator D and numerator P satisfying

    D*L(a,r;w) <= P+h(next)-h(a)

on every graph edge proves D*W_w<=P*R+h(terminal)-h(origin) on every length-R input. A tight directed cycle proves the graph rate P/D is sharp. Repeating its original-rank colors, preceded by a reachable prefix and followed by increasing physical missing sites, yields actual finite k/p-sorted inputs with constant boundary deficit. This certificate is finite graph congestion accounting; it does not choose a per-input word or consult future suffix costs.

## 3. The explicit fifteen-state certificate for 3/4-sorted inversion cost

Take k=3,p=4,w=(1). Admissible states satisfy a_1<=a_0+1,a_2<=a_1+1,a_0<=a_2+2. All fifteen normalized states and one potential are listed below. The per-rank gap-1 action is

    G_r(a)=sum_(t>r)(a_t-a_r)_+ + sum_(t<r)(a_t-a_r-1)_+.

For all thirty legal rank edges, direct substitution verifies

    3*G_r(a) <= 4+h(next)-h(a).

| normalized state | h |
|---|---:|
| (0,0,0) | 6 |
| (1,0,0) | 6 |
| (0,1,0) | 4 |
| (0,0,1) | 5 |
| (2,0,0) | 5 |
| (1,1,0) | 6 |
| (1,0,1) | 4 |
| (0,1,1) | 4 |
| (2,1,0) | 4 |
| (2,0,1) | 4 |
| (1,2,0) | 5 |
| (0,1,2) | 0 |
| (2,2,0) | 4 |
| (3,0,1) | 0 |
| (2,3,0) | 0 |

Origin and every finite terminal state, according to R mod3, have h=6. Hence every 3/4-sorted chain has

    W_1<=floor(4R/3).

The tight cycle is (0,0,1)->(0,1,1)->(0,1,2)->(0,0,1), with colors1,2,0 and gross actions1,0,3. Actual finite colorwords [2]+[1,2,0]^t+[0,1] have R=3t+3, are 3/4-sorted, and pay W=4t+2. Thus the asymptotic inversion density is exactly4/3. This is a written finite-edge proof plus an explicit infinite attainer family, rather than extrapolation from small arrays.

## 4. Uniform comparison improvement by a nondivisor four-chain merger

Let chi_n be descending powers of3 less than n, ending in1. On a 4-sorted entry, before every q-pass, original4-sortedness is retained and 3q-sortedness is retained from the preceding pass or vacuous at the top. Each q-chain is therefore locally3/4-sorted. The fifteen-state certificate pays its full gap1 insertion cost. Summing all finite chains gives

    W_q<=4n/3,
    C_q<=W_q+n-q<=7n/3-q.

There are ceil(log_3 n) passes for n>=2, and their gap sum is O(n). Hence for all 4-sorted inputs

    max C_(chi_n) <= (7/3)n log_3 n+O(n).

This word actually sorts every such input. It uses odd nondivisor gaps and does not first complete independent parity sorts.

For a precise benchmark, use the explicit family D_n=(2*chi_(n/2)) followed by chi_n, on even n. The prefix merges the two parity children, each initially2-sorted, then the suffix merges the complete2-sorted output. For any odd q-chain on a2-sorted entry, its two alternating parity subsequences are increasing. There is at most one nonroot minimum record per chain. Thus, writing R_nonroot for those records,

    C_q=W_q+n-q-R_nonroot, 0<=R_nonroot<=q.

Since sum q=O(n), the exact worst comparison count of a two-sorted pure-three merger differs from n*ceil(log_3 n)+its worst moves by O(n). The proven record envelope yields

    beta_C(chi_n;Fix2)
      =(3/2)n log_3 n-(1/2)n log_3(log n)+O(n).

At the parity prefix, every sorted child rank set has a worst2-sorted preimage by increasing relabeling, so prefix maxima and every final2-sorted output are compatible. Therefore the explicit D_n family's actual same-input maxima add exactly, giving

    max_(Fix4) C_(D_n)
      =3n log_3 n-n log_3(log n)+O(n).

Consequently the direct nondivisor chi_n uniform upper strictly improves this explicit divisor benchmark's comparison leading coefficient: at most7/3 versus3, a ratio at most7/9 asymptotically. This does not separate it from all optimized divisor families, does not solve the loglog merger gap, and does not construct Poonen matching words. Its move bound4n/3 per pass is worse than the two-column matching strip's coarse move bound; moves and comparisons are optimized separately.

## 5. Exact local batching obstructions

Additional exact static certificates, with zero terminal corrections and actual periodic attainers, give:

| entry constraints | local word | states | exact asymptotic W/R |
|---|---|---:|---:|
| 3/4-sorted | (2,1) | 15 | 1 |
| 4/9-sorted | (6,3,2,1) | 220 | 2 |
| 4/27-sorted | (18,9,6,3,2,1) | 4060 | 3 |

Each rate equals the number of two-pass strip groups. Thus these stated retained constraints and local group sizes alone cannot improve the strip's move leading coefficient by replacing the summed matching bounds with a better uniform local bound. This does not prove the full strip's temporal maxima are simultaneously attainable, and no general group-size theorem is inferred from the three certificates. Stronger retained history may still help.

## 6. Audit boundary

The new Root verifier is an acknowledged fork of the interrupted agent's latest draft, now run fully against this source. It checks the fast count map against direct physical zero sites, huge gaps, all normalized graph edges and tight cycles, finite actual local insertion runs, actual periodic attainers, uniform direct-four comparison bounds, and two-chain plateau record inequalities. A separate Root direct check of the explicitly printed15-state table uses the displayed G formula and enumerates admissible rank edges independently of the map/graph generator. Prior draft and audit bytes are preserved; their mismatched old/new hashes are not represented as a completed frozen agent certificate.
