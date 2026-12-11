# A stopped-energy proof: polynomially many preset hard candidates still fail

2026-10-27. Independent consequence of the existing 518 drift theorem.
This refines the finite-candidate lower-route quantifier correction; it
does not provide an ALL-input deterministic upper. Root independently
obtained the same logarithmic family dependence through a p-th-moment
energy clock, which also handles families of input laws. The present
proof uses stopping and fixed dyadic stages for a finite list of inputs.

## SE1. Statement

For ANY finite specified set F of L>=1 ordinary length-n permutations,
there is a legal fixed complete-insertion gap word Q_(n,F) such that

    max_(x in F) TOTAL(Q_(n,F),x)
       =O(n log(n+1) log(L+1)),
    |Q_(n,F)|=O(log(n+1) log(L+1)).                 SE1

Every selected word sorts ALL ordinary length-n inputs because it ends
with actual gap one. Its simultaneous cost bound concerns F only. The
whole word is chosen from the prescribed set before any future execution
input is presented. Exact offline selection can be extremely expensive.

## SE2. A stage stops high-energy candidates and never revives them

Use the 518 pointwise finite-array drift with delta=1/1024 and B=2^51:

    E_(g uniform odd[h,2h)) Q(F_g x)
       <=(1-delta)Q(x)+B n h^2,

for every actual current state and h>=3 with 2h<=n. Actual inverted
exchanges also make Q nonincreasing sample by sample. Set A=2^64, so
A>=2B/delta. At a stage with fixed h, call a current trajectory bad when
Q>A n h^2 and define its stopped high-energy variable

    Y=Q * 1{Q>A n h^2}.

If a trajectory is already good, all its future Y are zero by pointwise
energy monotonicity. If it is bad, the one-step drift gives

    E Y_next <=E Q_next
       <=(1-delta)Q+B n h^2
       <=(1-delta/2)Y.

This conditional inequality follows the SAME original input through the
entire actual random block. No new input law or resampled intermediate
state is introduced.

Suppose stage entry has Q<=4A n h^2 for every candidate. After k
independent actual h-band passes,

    P(candidate still bad)<=4(1-1/2048)^k.          SE2

Let m=ceil(log_2(8L)) and k=2048m. The exact elementary inequality
(1-1/r)^r<=1/2 for integer r>=2 follows from Bernoulli applied to
(1+1/(r-1))^r>=2. Thus the probability that ANY candidate remains bad
is at most 4L*2^(-m)<=1/2. There is a concrete fixed k-gap block making
EVERY candidate satisfy Q<=A n h^2 at its actual block exit.

One can select the lexicographically first such block from the finite
support. The candidate arrays used in selection are the actual outputs
of the already selected prefix. Selection does not change or rerank
those arrays, and the completed word is fixed before execution.

## SE3. Complete schedule, actual fees and finite boundaries

For n>=9 let h_0 be the largest power of two no greater than (n-1)/2.
Then h_0>=4, 2h_0<n and n/h_0<4. Every ordinary original input has
Q<=n(n-1)^2<16n h_0^2<=4A n h_0^2, giving the first stage entry premise.

Execute the chosen stage block at h_0, then h_0/2, ...,4. An exit bound
Q<=A n h^2 gives the required entry bound 4A n(h/2)^2 at the next stage.
There are at most bitlength(n) stages. All sampled gaps are actual
integers less than n. Within a selected block energy remains at most its
entry value 4A n h^2 on EVERY candidate. Thus the genuine complete-pass
footrule bound pays each candidate pointwise:

    W_g<=2sqrt(nQ_entry)/g<=4sqrt(A)n,
    C_g<=W_g+(n-g), scans_g=n-g,
    TOTAL_g<=2W_g+2(n-g)<=[8sqrt(A)+2]n.            SE3

No averaged fee is substituted for a candidate's fee in SE3. At the exit
of the final h=4 block, each candidate has Q<=16A n. The REAL final gap
one insertion therefore pays W_1<=8sqrt(A)n and TOTAL_1=O(n). All arrays
are then globally sorted. For n<=8, use a fixed Pratt word or gap one;
the finite small-size costs fit the same absolute asymptotic bound.
This proves SE1 for every finite n and L, including repeated/nonmonotone
gaps, actual comparisons and root scans.

## SE4. What this forces on a corrected lower construction

Suppose a preset family F_(n) of L_n candidate inputs is intended to
witness a lower f(n) against EVERY fixed sorting word. SE1 forces

    f(n)<=C n log(n+1) log(L_n+1).

In the CB scale n=64K^2 2^(3K), a target f(n)>=c n K^2 therefore
requires log(L_n+1)>=c'K, or L_n>=exp(Omega(K)). Merely selecting one
of K, K^2, or ANY polynomial-in-K preset candidate inputs after inspecting
the word cannot establish that target. The same conclusion for a fixed
family of candidate input laws follows from root's p-th-moment variant.

This is compatible with a genuinely schedule-dependent hard input
construction: its possible source family may have exponentially many
members or more. It excludes another tempting small-family repair of
the invalid universal common-law target. No main worst-case matching
result is claimed.
