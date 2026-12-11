# Deterministic band nets give a stronger actual lower at the same budget

2026-10-11. Independent continuation of the all-local scalar-drift killer.
The actual closed-atom entropy mechanism is already section 189; it is
not claimed again as a new general mechanism here. The new contribution
is a deterministic spacing net, a one-log-log improvement of its actual
application, and an exact-original-phase-size construction combining
random drift witnesses with a smaller deterministic net.

## Add a net to any valid original phase set

For each dyadic M>=256, let J=M/2 and keep the original

\[
 r=r_M=\lceil\max(128,16\ln M/\ln\ln M)\rceil\le J.
\]

Keep ANY valid original r-element distinct G_M in [J,M) satisfying
sum_(g in G_M) dist(g,dZ)>d/4 for every integer 2<=d<=J. Keep
T_M={J,3M/4,M-1}. Add the deterministic net

\[
 P_M=\{J+\lfloor jJ/r\rfloor:0\le j<r\}.                \tag{DN1}
\]

Its r points are distinct. Its successive differences are at most
ceil(J/r); the final difference to the existing endpoint M-1 is at
most ceil(J/r)-1. Consequently every consecutive gap in the augmented
band has difference at most

\[
 b_M=\lceil J/r\rceil\le2J/r=M/r.                      \tag{DN2}
\]

There are at most r new gaps, with all duplicates removed. The original
all-modulus obstruction is monotone under this addition: its original
G_M remains as a subset. The dyadic bands remain disjoint, all gaps remain
distinct and strictly descending, and the original baseline 1,...,255
remains present. Adjacent bands meet at M-1,M, a difference of one.
The total phase count is at most 2r_M+3 per band, so the actual normalized
mandatory budget stays Theta(N ln^2 N/ln ln N).

This construction applies to any old valid phase choices. It does not
assume their original spacing was good. Arithmetic monotonicity does not
assert monotonicity of actual move cost under inserting a pass; the
actual lower below is derived anew for the augmented word's records.

## Actual quantitative consequence of section 189

Use the same distinct-rank input
A_H=(1,3,...,2H-1,0,2,...,2H-2), with H=N/2 for dyadic N.
Choose L as the largest dyadic power at most N^delta, with fixed
0<delta<1. All original and net passes execute on this one input.

The records between H+1 and L have relative decreases bounded by
epsilon_N=O_delta(ln ln N/ln N): inside each band q>=J and
(q_previous-q)/q<=b_M/J<=2/r_M; the initial sentinel and band-boundary
steps have difference one. The word contains the L anchor.

The finite-prefix corollary of section 189, proved with explicit constants
in `scratch-agent-all-local-relative-mesh-actual-61.md`, gives

\[
 W_{\ge L}(A_H)\ge
 \frac{2H\ln(H/L)}{7\epsilon_N\ln(4e/(3\epsilon_N))},    \tag{DN3}
\]

once epsilon_N<=1/6 and L>=1/epsilon_N, which hold eventually. Its
potential is the entropy of the ACTUAL rank-interval atom fragments.
Every paid complete pass has the exact section-187 atom cost, and the
sum telescopes through that same laminar actual rank flag. No modular
reserve is assumed to survive, and no separate source is selected at
different scales.

The numerator in DN3 is Omega_delta(N ln N), while the denominator is
O_delta((ln ln N)^2/ln N). Therefore

\[
 \boxed{W(A_{N/2})=
 \Omega_\delta\!\left(\frac{N\ln^2N}{(\ln\ln N)^2}\right)
 =\omega(N\ln N).}                                    \tag{DN4}
\]

This improves the earlier random-maximum-spacing application by one
factor ln ln N. Its scope is the net-augmented family. The statement is
an actual successful-move lower, rather than only mandatory comparisons.
It does not prove Omega(N ln^2 N) or a worst-input upper.

## The original exact r slots can already hold a net

The same conclusion is possible with EXACTLY the old r-element phase
size, rather than adding a second r-element set. Put

\[
 s=\lceil3r/4\rceil,\qquad t=r-s=\lfloor r/4\rfloor.
\]

Choose an s-element DISTINCT random subset R_M of [J,M). The original
drift sampling argument, with s in place of r, gives failure probability
at most

\[
 s(7/8)^s+M(4/\sqrt s)^s.                              \tag{DN5}
\]

Here s>=96 and s>=12 ln M/ln ln M. The first term is decreasing for
s>=96 and is less than 1/4: (7/8)^8<1/2 gives
96(7/8)^96<96/4096<1/4. To bound the second, write x=ln M>4 and
f(v)=v((1/2)ln v-ln4), increasing for v>=16. Then

\[
 f(s)\ge f(12x/\ln x)
 =6x\left[1-\frac{\ln\ln x}{\ln x}
             -\frac{\ln(4/3)}{\ln x}\right]
 >\frac94x.                                          \tag{DN6}
\]

Indeed ln ln x/ln x<=1/e<3/8, while ln x>ln4 and
ln(4/3)/ln4<1/4, the latter following from (4/3)^4<4.
The evaluation point 12x/ln x is at least 12e>16, so monotonicity of f
is applicable even when it lies below 96. Thus the second term of DN5
is less than M^(-5/4), and DN5 is strictly below one for every M>=256.
There exists an s-element R_M that already satisfies all the original
small-modulus inequalities by itself.

Now use a t-point deterministic net

\[
 P'_M=\{J+\lfloor jJ/t\rfloor:0\le j<t\}.
\]

Take R_M union P'_M and add arbitrary unused band points until the set
has EXACTLY r elements. This is always possible because J>=r. Overlap
between the sample and net does not require extra slots. Adding the net
and padding preserves the strict drift inequalities supplied by R_M.
The original deterministic T_M is retained separately.

Since r>=128, t=floor(r/4)>=r/5. Also 1<=J/r. Therefore the complete
band spacing is bounded by

\[
 b'_M\le\lceil J/t\rceil
       \le5J/r+1\le6J/r=3M/r.                         \tag{DN7}
\]

Its relative record decreases are at most 6/r_M, the same asymptotic
order as the added-net construction. Hence DN4 holds for this
EXACT-original-r phase family as well. All original all-local scalar-
drift obstruction results and the original Theta(N ln^2 N/ln ln N)
mandatory budget are retained.

This is an existence/construction statement for a new admissible choice
of the original-size phase sets. It does not claim that an arbitrary
previous r-element G_M secretly contains such a net, and it does not
change the frozen saved N=1024 word. For an explicit formal family one
may choose the lexicographically first valid s-subset, add the prescribed
net, and fill unused slots in increasing order. The proof does not claim
that exhaustive lexicographic construction is efficient.

## Source scope and actual upper

The dyadic anchors remain in both constructions. The previously proved
actual upper for any ordered direct sum of closed atoms still applies:
each active h<2q, so each complete pass costs at most the initial
half-mass H_0. Therefore W<=B and C<=2B for this entire source class.
The improved actual lower DN4 is compatible with that sub-Pratt source-
specific upper. Neither result bounds the word's arbitrary-input maximum.

## Independent verifier

`verify_agent_all_local_deterministic_net_actual_61.py` checks the split-
sample probability bound for the exact sample-size parameters, builds
the added-net word using saved valid phase sets, and constructs new
exact-r phase sets with a valid s-subset, net and padding. It verifies
all phase drift inequalities, exact cardinalities, deterministic spacing
and dyadic anchors before running actual numerical rank orbits. The
existing independent C++ runner executes every complete pass; actual
atom-model costs and entropy-prefix bounds are compared against those
numerical executions. Audit data distinguish the old frozen word, the
net-augmented words, and the new exact-r words. Every numerical execution
agrees with the actual atom model and finishes at the identity permutation.

Completed full numerical audits:

| N | construction | distinct word gaps | mandatory B | actual moves on A_(N/2) | actual moves on heterogeneous direct sum |
|---:|---|---:|---:|---:|---:|
| 1024 | added net | 674 | 411133 | 98202 | 43232 |
| 1024 | exact r | 513 | 345973 | 67550 | 43232 |
| 4096 | added net | 1159 | 3339431 | 460834 | 357250 |
| 4096 | exact r | 771 | 2378834 | 246104 | 226632 |
| 16384 | added net | 1670 | 21214044 | 2004196 | 1644658 |
| 16384 | exact r | 1029 | 13692679 | 1054646 | 874136 |

The audit JSON records the exact new words, valid random drift subsets,
grid points, padding, phase spacings, all numerical source costs, and all
18 entropy-prefix checks at L=N/4,N/8,N/16. For example the N=1024 added-
net word has measured epsilon=1/128 through L=256 and L=128, with actual
prefix moves 65476 and 89988; the exact-r word has epsilon=1/37 and costs
34576 and 59088 at those cutoffs. These are finite exact orbit observations.

```text
PASS: actual_atom_class_upper_cases=12, actual_relative_mesh_cases=18,
exact_r_valid_phase_sets=7, full_numerical_atom_orbits=12,
net_augmented_valid_phase_sets=7, relative_mesh_prefix_passes=9361,
split_sample_existence_parameters=2041
```

The frozen original N=1024 word is separately reconstructed from its
saved phase sets and checked unchanged. The source cost 98202 belongs
to its new net-augmented word, and 67550 to the new exact-r word; neither
number is assigned to the old original word. All asymptotic conclusions
follow from DN1--DN7 and the section-189 actual entropy theorem, rather
than finite-data extrapolation.
