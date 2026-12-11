# Actual rank-fragment entropy on the all-local drift-killer word

2026-10-11. New actual-orbit analysis, independent of the registered
scalar-drift obstruction. It applies the exact closed-atom fragmentation
theorem from section 187 and the actual relative-record entropy mechanism
already registered in section 189, rather than a surviving modular stock
certificate. RM1--RM3 below are a finite-coefficient corollary of section
189, not a newly claimed general dense-record mechanism. The new content
is the simultaneous random-band spacing choice, its quantitative
all-local-killer application, the source-class upper, and actual audits.
The saved N=1024 word is audited directly. An admissible mesh refinement
of the same word family has a proved super-N log N actual move lower.
The same source class also has a sub-Pratt actual upper, explaining its
scope. No finite-data asymptotic extrapolation is used.

## Source and exact actual fragments

Use one distinct-rank source

\[
 A_H=(1,3,...,2H-1,0,2,...,2H-2)
\]

followed by identity padding if 2H<N. More generally, allow an ordered
rank-interval direct sum of these atoms and singletons. Every global
complete pass acts autonomously inside the actual atoms.

For an active atom A_h, write h=a q+eta, 0<=eta<q. Section 187 proves
the exact completed output as (a+1) A_eta atoms, a A_(q-eta-1) atoms,
and 2a singletons in their actual ordered rank intervals. Its exact
successful-move cost is q a(a+1)/2. Inactive h<q atoms do not move.
Every output atom has half-size<q. These are actual numerical ranks
and actual laminar rank-interval descendants on the same input.

## Relative record mesh yields an actual expensive prefix

Let q_0=H+1 and let q_1>...>q_R=L be all strict records below H+1
down to a chosen scheduled gap L. Assume

\[
 q_{j-1}-q_j\le\epsilon q_j,
 \quad 0<\epsilon\le1/6,\quad L\ge1/\epsilon.            \tag{RM1}
\]

This condition concerns the gap spacings, not their residues. It includes
inert record decreases; no maximizing input is selected at each record.
The last scheduled record L can be a dyadic anchor of the all-local word.

Immediately before q_j, every actual atom has h<=q_(j-1)-1. An active
one therefore has h=q+eta with 0<=eta<=epsilon q and a=1. Its exact cost
is q. Its fragments consist of two A_eta atoms, one A_(q-eta-1), and
two singletons. Give every A_h atom potential 2h ln(2h), with singleton
potential zero, and add over the actual rank-interval components.

The fraction outside the large A_(q-eta-1) child is

\[
 s=(2\eta+1)/h\le2\epsilon+1/q\le3\epsilon.
\]

There are at most four small pieces. Their normalized entropy is at most
H_bin(s)+s ln4<=s ln(4e/s). Since s ln(4e/s) increases for s<4,

\[
 \frac{\Delta\Phi}{W}
 \le2(h/q)\,3\epsilon\ln\frac{4e}{3\epsilon}
 \le7\epsilon\ln\frac{4e}{3\epsilon}.                  \tag{RM2}
\]

Zero-size children are omitted and only improve this bound. Inactive
components have zero cost and zero potential drop. No numerical same-rank
or binary projection approximation is used in this component entropy.

After the actual L-pass, every remaining atom has h<L. Its total half-mass
does not exceed H, so its potential is at most 2H ln(2L). The initial
potential is 2H ln(2H). Telescoping actual component drops gives

\[
 \boxed{W_{\ge L}(A_H)\ge
 \frac{2H\ln(H/L)}{7\epsilon\ln(4e/(3\epsilon))}.}       \tag{RM3}
\]

This is a prefix successful-move lower, not a reserve divided by a later
gap. Thus it applies even when every scalar modular-drift test is large
and no phase mask is certified at the prefix exit.

## The drift-killer phases can simultaneously have this spacing mesh

For a dyadic M>=256, put J=M/2 and take the original sample size
r=r_M=ceil(max(128,16 ln M/ln ln M)). Sample r distinct positions uniformly
from the J consecutive gaps [M/2,M). List the r+1 numbers of unselected
positions before, between, and after the selected gaps. These form a
uniform weak composition of J-r into r+1 parts: each selected subset
corresponds to exactly one composition.

For any fixed part, the probability it is at least b is

\[
 \frac{\binom{J-b}{r}}{\binom Jr}
 \le(1-b/J)^r\le e^{-rb/J},                            \tag{RM4}
\]

with probability zero if J-b<r. Choose

\[
 b_M=\left\lceil4J\ln(r+1)/r\right\rceil.
\]

The probability of any such large empty part is at most
(r+1)e^(-r b_M/J)<=(r+1)^(-3). On its complement every adjacent selected
gap difference is at most b_M. Adding the deterministic endpoints M/2
and M-1, already present in T_M, makes the same bound hold at both band
boundaries. Adjacent dyadic bands meet at consecutive endpoints M-1,M.

The original drift-killer proof bounds failure of its all-modulus
condition by r(7/8)^r+M(4/sqrt r)^r<1/4+M^(-4).
Adding the mesh failure probability still gives a value below 1.
Consequently a DISTINCT r-element phase set can satisfy BOTH the original
all-modulus drift obstruction and this spacing mesh. Choose one such set
at every scale, for example the lexicographically first satisfying both.
This is an admissible refinement of the same gap-band family, with the
same r_M, deterministic triples, baseline 1,...,255, and descending
deduplication. All all-local drift-killer conclusions and the mandatory
budget Theta(N ln^2 N/ln ln N) remain valid.

The mesh is an added choice condition. The scalar obstruction alone does
not prove it for an arbitrary choice of phase sets or for an unspecified
lexicographically first set satisfying only the old condition. The saved
seeded N=1024 word is tested using its actual spacings below.

## A proved super-N log N move lower at the same mandatory budget

As M grows,

\[
 b_M/M=O((\ln\ln M)^2/\ln M).
\]

Take N dyadic, H=N/2, and a fixed 0<delta<1. Let L be the largest dyadic
power at most N^delta. The word includes this dyadic anchor. Across the
bands between L and H the actual relative record decreases are at most

\[
 \epsilon_N=O_\delta((\ln\ln N)^2/\ln N).
\]

The initial virtual record H+1 to H and the consecutive band endpoints
also obey this bound. Eventually epsilon_N<=1/6 and L>=1/epsilon_N.
The numerator of RM3 is Omega_delta(N ln N), while its denominator is
O_delta((ln ln N)^3/ln N). Hence on the SAME explicit atom input,

\[
 \boxed{W(A_{N/2})=
 \Omega_\delta\!\left(\frac{N\ln^2N}{(\ln\ln N)^3}\right)
 =\omega(N\ln N).}                                    \tag{RM5}
\]

This actual lower comes from paid rank-fragment entropy before L, even
though the word defeats the contiguous local scalar-drift criterion at
every scale. It does not assert a Pratt-scale Omega(N ln^2 N) lower.
The mandatory budget is itself larger than RM5 by two log-log factors;
there is no conclusion that this source defeats the candidate's overall
sub-Pratt upper on this source class.

## An actual upper for the entire closed-atom source class

For ANY phase choices in the all-local word, not just mesh-refined choices,
the word contains every dyadic gap below its top scale. Let the input be
any ordered direct sum of A_h atoms and singletons, with initial half-mass
H_0=sum h<=N/2. At a pass q, every active atom has h<2q. Indeed the preceding
dyadic power p with q<p<=2q has already made max h<p; if that dyad is above
the word's top anchor, the initial h<=N/2<2q supplies the bound instead.
For q>N/2 all atoms are initially inactive, and stay so until smaller gaps.

Thus each active atom has a=1, costs exactly q<=h, and total actual pass
cost is at most the current half-mass, at most H_0. Passes q>H_0 are inert.
Writing B_N=sum_(q in Q)(N-q),

\[
 \boxed{W_Q\le H_0\,|\{q\in Q:q\le H_0\}|
          \le\frac{H_0}{N-H_0}B_N\le B_N.}             \tag{RM6}
\]

Actual key comparisons satisfy C<=B_N+W_Q<=2B_N. Therefore this whole
nonbinary atom/ordered-local-block source class has actual comparison
cost O(N ln^2 N/ln ln N)=o(N ln^2 N) on the candidate family. RM5 and RM6
are compatible actual lower and upper statements with explicit source
scope. RM6 is NOT a universal worst-input upper for the gap word.

## Numerical exploration and independent verifier

`verify_agent_all_local_actual_new_sources_61.py` plus the C++ runner
`scratch_agent_all_local_actual_source_runner_61.cpp` execute 138 actual
distinct-rank sources on the exact saved N=1024 word. They include
reverse-priority prefix-order extensions, positive semigroup masks,
multicolor refinements, cyclic matrix transposes, rational modular
multipliers, and fixed seeded random inputs. Every complete pass verifies
the exact root binary crossing identity, and every final rank array is
identity. Their full profiles are in
`scratch-agent-all-local-new-source-orbits-61.json`.

These new variants did not exceed the previously audited periodic d=512
source's 95342 moves. Representative actual costs are 16827 for the
beta=512 reverse-priority extension, 29007 for its positive semigroup
mask with u=2, 65000 for the two-stream closed atom, 64445 for multiplier
3, and 48028--49708 for eight seeded random inputs. These are finite
source observations, not worst-input upper bounds or asymptotic evidence.

`verify_agent_all_local_relative_mesh_actual_61.py` separately checks the
new entropy inequalities and combined existence bound, constructs
mesh-refined admissible phase sets, and executes the exact actual atom
model on saved and newly constructed complete words. It cross-checks
the saved-word pass-by-pass numerical rank states and uses the C++ runner
for further full numerical orbit checks. To rebuild the numerical runner,
use g++ -O2 -std=c++17 scratch_agent_all_local_actual_source_runner_61.cpp
-o scratch_agent_all_local_actual_source_runner_61.exe, then run the Python
verifier. The asymptotic conclusion RM5 follows from the proof above.

Completed actual-prefix audit:

| N | word | L | exact epsilon | actual prefix moves | value of RM3 lower expression |
|---:|---|---:|---:|---:|---:|
| 1024 | saved original | 256 | 5/128 | 33716 | 572.9844 |
| 1024 | saved original | 128 | 5/128 | 56464 | 1145.9689 |
| 1024 | saved original | 64 | 5/128 | 62576 | 1718.9533 |
| 4096 | mesh-refined | 1024 | 38/1213 | 102544 | 2725.1117 |
| 4096 | mesh-refined | 512 | 38/1213 | 163269 | 5450.2235 |
| 4096 | mesh-refined | 256 | 38/1213 | 192390 | 8175.3352 |
| 16384 | mesh-refined | 4096 | 61/2607 | 435035 | 13749.5962 |
| 16384 | mesh-refined | 2048 | 31/1118 | 643038 | 24013.8509 |
| 16384 | mesh-refined | 1024 | 31/1118 | 737492 | 36020.7764 |

All coefficients use the measured exact rational spacing epsilon before
evaluating the logarithmic expression. The expression values are displayed
numerically for this finite audit; the entropy inequalities are proved
analytically above. The 515 saved-word numerical states equal the actual
fragment-emission states after every complete pass. Six further complete
numerical executions agree with the exact atom model and satisfy RM6.

```text
PASS: actual_atom_class_upper_cases=6, actual_relative_mesh_cases=9,
combined_actual_phase_sets=12, combined_existence_parameters=2041,
full_numerical_atom_orbits=6, relative_mesh_prefix_passes=3451,
saved_full_numerical_state_passes=515
```

The finite audit does not promote the largest tested source cost into a
worst-input claim. In particular, arbitrary original phase choices retain
only the proved source-class upper RM6 and the section-187 baseline lower;
the quantitative asymptotic RM5 requires the simultaneous mesh choice.
