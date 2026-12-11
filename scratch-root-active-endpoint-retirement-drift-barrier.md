# Active endpoint retirement cannot repair the complete-Phi color drift

2026-10-14. Root alone. All-size barrier for the specific potential
Phi+C A, where A counts endpoints of CURRENT available inversions.
Not a general macro cost lower bound; not Lean-verified.

## A legal unique-color active component with isolated outer ranks

Fix m>=2, set M=m^3 and H=2M+m^2+1. In the H-macro graph L_i,R_j
with edges i<=j and color j−i, place m active left slots at coordinates
M+i (0<=i<m) and m active right slots at coordinates M+m(j+1)
(0<=j<m). All m^2 active pairs are available and have pairwise distinct
colors m(j+1)−i, exactly1,...,m^2.

Put m odd/even interleaved active ranks around H:

    L_(M+i) = H−m+2i+1,
    R_(M+m(j+1)) = H−m+2j.

Place M isolated HIGH left keys at coordinates M+m^2+1,...,H−1,
with ranks H+m,...,H+m+M−1. Place M isolated LOW right keys at
coordinates0,...,M−1, with ranks H−M−m,...,H−m−1. Fill the other
left slots with all ranks0,...,H−M−m−1 and the other right slots
with all ranks H+m+M,...,2H−1, each once.

All ranks0,...,2H−1 occur once. Dummy low left keys are below every
other right key; dummy high right keys are above every other left
key. Isolated HIGH left slots lie strictly after every active or
isolated LOW right coordinate; isolated LOW right slots lie strictly
before every active left slot. Therefore every available gate touching
an outside key is ordered forever. The same argument remains true
after active swaps, since active ranks stay in the active slots.

The literal ordinary Shellsort macro process is precisely the complete
m-by-m active min/max process under unique edge colors, with all its
background swaps retained. Initially its inverted edges are the
triangular set (i,j),0<=j<=i<m. Every such active edge has a distinct
macro color, so the next effective COLOR is uniform over these

    E=m(m+1)/2

edges. All other colors are currently inert. They may be restricted
out of the presampled uniform color word by the proved current-state
law; this does not invent an adaptive gap algorithm.

## Suppressed complete-Phi drop

Let A(x) be the number of physical vertices incident with any CURRENT
available inverted edge. It is nonincreasing under every actual pass,
because no available ordered edge can become inverted. Initially A=2m;
all outside keys are permanently inactive.

Consider one active edge (i,j) with i>=j. Its numeric rank interval has
length 2(i−j)+1. Throughout that interval the global threshold count
c_n=max(p_n,q_n) in397 is at least M, because the M isolated HIGH left
keys and M isolated LOW right keys are present on opposite sides of
every active threshold. Hence the complete-Phi drop satisfies

    delta_(i,j) <= [2(i−j)+1]/M.

There is only one successful active edge in each color, so its batch
rebate is zero. Sum all these individual drops at the SAME initial
state. The sum of interval lengths is sum_(r=1)^m r^2, giving

    sum_edges delta_e <= m(m+1)(2m+1)/(6M) <=1,  m>=2.

Thus the sum of fee-minus-Phi-drop over active colors is at least E−1.
This is exactly397's G(x); its positivity comes from unavailable
inversions among the isolated keys, not a violation of the complete
graph identity. Those keys affect the global Phi denominators despite
having no available gate to the active component.

## Exact retirement count under the same color law

With active numerical values2i+1 on the left and2j on the right
(subtracting H−m), the initial active inverse graph is j<=i. If edge
(i,j) swaps:

- its left endpoint retires iff j=0;
- if j=0 and i>0, the OTHER left endpoint i=0 also retires, because
  its only lower right neighbor was R_0;
- its right endpoint retires iff i=m−1;
- if i=m−1 and j<m−1, the OTHER right endpoint j=m−1 also retires,
  because its only higher left neighbor was L_(m−1).

No other endpoint retires. For example any other left i>0 had at least
two inverse neighbors and only one right value changes. Summing these
events over the E equally possible colors counts2m−1 retirements on
each side, hence exactly

    sum_edges [A(x)−A(T_e x)]=4m−2.

The mean retirement is (4m−2)/E=O(1/m), while the mean uncovered
fee is G/E>=1−1/E.

## No fixed active-endpoint coefficient gives one-step payment

For the specific candidate Psi_C=Phi+C A with any fixed C>=0,
the sum of actual fee minus candidate drop over active colors obeys

    sum_edges [1−Psi_C(x)+Psi_C(T_e x)]
      >= E−1−C(4m−2).

This is positive for all sufficiently large m. Dividing by E gives
a strictly positive conditional expected deficit at the INITIAL state,
so Psi_C plus paid moves is not a supermartingale under the actual
uniform macro color word. The ratio of required Phi deficit payment
to available endpoint retirement is at least (E−1)/(4m−2), which
diverges like m/8. Fixed rescalings of Phi do not help: a Phi+B A
with any fixed finite a,B has total Phi payment at most a and the
same O(m) total endpoint retirement against Theta(m^2) color fees.

Adding a constant or a quantity unchanged at this state under all
active colors cannot alter the deficit. A correction with changing
weights, rank/geometry information, or a deferred multistep budget is
not excluded by this calculation.

Crucially, the actual active process here STILL has linear total
expected cost: it is a complete graph with unique edge colors and
2m active vertices, so395/402 bounds E W<2m. The counterexample
disproves a particular local potential, not a linear total macroband
expectation. Large global dummy pools hide the appropriate local
joint cost scale. Even Phi+C A might be a generous initial upper on
some inputs despite failing the demanded conditional drift; no
initial-only comparison is disproved by this argument.

## Independent checks and remaining task

The verifier constructs literal distinct-key arrays, checks the full
available inversion graph on bounded parameters, independently runs
each initially active ordinary insertion color, and measures both
the weighted-inversion Phi drop and active endpoint retirement.
The 1/M denominator bound and interval-square sum are separately
checked, as are growing ratios. All-size impossibility follows from
the explicit embedding and inequalities above, not finite searches.

Main worst-case matching and secondary uniform-INPUT expected TOTAL
NlogN remain OPEN/ACTIVE. The next joint potential must price active
local competition or compensate it across time, without394's
independent threshold/rank overcount or398's changing normalization
shortcut. Current probabilities are over WORDS, not random inputs.

Completed independent audit:four literal embedded input geometries,
34 ordinary active-color transitions with direct weighted-Phi versus
threshold-drop checks and exact retirement counts;88559 separate local
retirement transitions through m80;244 fixed-coefficient divergence
checks. All finite checks passed. The unbounded coefficient requirement
follows from the explicit all-size inequalities, not the finite search.
