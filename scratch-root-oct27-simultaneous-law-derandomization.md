# One fixed word with logarithmic overhead for many original input laws

2026-10-27. A positive deterministic selection consequence of the existing
pointwise518 drift. It treats a finite family of laws simultaneously,
including deterministic input families. It does not close the full
worst-case problem. The original uniform-input result remains519.

## ML1. Statement, quantifiers, and available primitives

For every N>=2 and L>=1, and every family of L probability distributions
mu_1,...,mu_L on ordinary permutations S_N, there is a SINGLE legal fixed
complete-insertion word w, sorting every input, such that

    max_l E_(mu_l) TOTAL(w,X)
       =O(N log(N+1) log(L+1)).                    (ML1)

The constant is universal. The word has O(log(N+1)log(L+1)) passes.
It is chosen using the prescribed laws, before the realized input and
before knowing which law supplies it. It may repeat gaps and need not
be decreasing. For finite rational laws the construction below is an
exact computable offline algorithm. No efficient synthesis is claimed.
For arbitrary real laws the finite minimizers establish existence.

Use Q(x)=sum_i(x_i-i)^2. For every ordinary current x and N>=2h,h>=3,
the already proved518 bound, with G_h=odd integers in[h,2h), is

    E_(g uniform G_h) Q(F_gx) <= (1-delta)Q(x)+B N h^2,
    delta=1/1024, B=2^51.                         (ML2)

Every complete pass also satisfies Q(F_gx)<=Q(x) pointwise, and its
actual successful shifts satisfy W_g(x)<=2sqrt(NQ(x))/g. Actual
comparisons obey C_g<=W_g+(N-g)_+, with scans=(N-g)_+. These are real
complete-insertion costs, not comparator-network costs.

## ML2. Raising the common energy to an integer power

Put p=max(1,ceil(log_2 L)), so L<=2^p, and A=2^65. At a common current
prefix define, using the ORIGINAL input laws pushed through that prefix,

    M=sum_(l=1)^L E_(X in mu_l) Q(current(X))^p.

At each temperature h choose the smallest g in G_h minimizing the exact
next M. This uses all prescribed distributions simultaneously; it does
not condition the next gap on a realized input. The pushforward laws
are the actual ones and are never replaced by uniform retained images.

For every x, monotonicity gives

    Q(F_gx)^p <= Q(x)^(p-1) Q(F_gx).

Average over G_h, apply ML2 and sum all original laws. Holder on the
measure of total mass L yields

    M_next <= (1-delta)M
              +B N h^2 L^(1/p) M^((p-1)/p).       (ML3)

For p=1 the last factor is interpreted as1, including M=0; the bound
is simply M_next<=(1-delta)M+B N h^2 L. The chosen minimizing gap is
at most this average. All arithmetic is finite for rational input laws.

In particular, if M<=L(A N h^2)^p, monotonicity of the right side in M
implies

    M_next <=(1-delta+B/A) L(A N h^2)^p
            <=(1-15delta/16) L(A N h^2)^p.         (ML4)

The large constant A satisfies B/A=delta/16 and A>=9.

## ML3. A fully specified integer cooling schedule

Let alpha=1-delta/(8p), H_p=ceil(16p/delta)=16384p. Set
h_0=floor((N-1)/2). While h>=H_p, choose and execute the minimizing
gap from ML2, then replace h by ceil(alpha h). Finally execute gap1.
For N=1 the word is empty. Gaps are always positive and below N because
2h<=N-1 initially and the temperatures strictly decrease in the loop.

If there is no high-temperature iteration, N<=2H_p+2, and plain final
insertion costs O(N^2)=O(Np), as required. Otherwise h_0>=H_p and
N-1<=3h_0, so Q(x)<=N(N-1)^2<=A N h_0^2 on every original input.
The initial M invariant therefore holds for every law.

Bernoulli's inequality gives

    alpha^(2p) >=1-delta/4 >=1-15delta/16.

Since the next temperature is at least alpha h, ML4 preserves

    M_j <= L(A N h_j^2)^p                         (ML5)

through the exact integer rounding. There is no cooling stagnation:
when h>=H_p, ceil(alpha h)<=h-delta h/(16p). Thus the number of loop
iterations is O(p log(N+1)). The first temperature below H_p is the
exit temperature, and ML5 holds there too.

## ML4. Actual fees, all laws, and the final sorting pass

For each individual original law and every loop entry, ML5 and the
power-mean inequality give

    E_(mu_l) sqrt(Q(current(X)))
       <=[E_(mu_l) Q(current(X))^p]^(1/(2p))
       <=L^(1/(2p)) sqrt(A N)h
       <=sqrt(2A N)h.

Since every selected g>=h, its actual mean W is at most2sqrt(2A)N.
Adding comparisons and scans gives a universal O(N) mean TOTAL for
each loop pass, simultaneously for every prescribed law.

At the exit h<H_p, the SAME bound yields final gap1 mean moves at most
2sqrt(2A)N H_p=O(Np). Its comparisons and scans are also paid. Gap1
sorts every ordinary input, including inputs outside all prescribed
supports. Summing the O(p log(N+1)) loop passes and this final bill
proves ML1. No padding, unpaid entry acquisition, or omitted failed
comparisons appear. The high-phase constants are deliberately large;
they are independent of N,L and all input distributions.

One may instead choose Pratt's word when its known worst-case bound is
smaller. Therefore the simultaneous-law mean bound can be stated as

    O(N log(N+1) min{log(L+1),log(N+1)}).           (ML6)

This minimum is an offline choice between two legal complete words;
it does not claim a new unrestricted worst-case improvement.

## ML5. Consequence for a fixed adversary menu

Suppose a prescribed family of L_N input laws has the property that
EVERY fixed word w is expensive on at least one member:

    max_l E_(mu_l) TOTAL(w,X) >= c N (log N)^2.

For a uniform c>0, ML1 forces log(L_N+1)=Omega(log N), hence
L_N>=N^epsilon for some epsilon>0 and all sufficiently large N.
The same conclusion holds for deterministic candidate inputs, by using
point masses. This is stronger than the elementary L_N=Omega(log N)
necessity obtained from averaging all candidates in UL2.

For the known main lower scale N(log N/loglog N)^2, this argument only
forces log(L_N+1)=Omega(log N/(loglog N)^2). It does not prove that a
menu of that size suffices or construct a hard law for a given word.

The lower lane independently obtained the same log L upper for point
inputs by stopped-energy dyadic blocks and a union bound. ML2--4 extend
the conclusion directly to arbitrary finite families of original input
laws with their actual pushforwards. Both arguments rely on the existing
518 theorem; neither turns the logarithmic mean into a worst-case
O(NlogN) fixed schedule for all N! inputs.

Fresh exact calibration in
`verify_root_oct27_simultaneous_law_moments.py/.json` uses20 families,
80 rational original laws and240 weighted ordinary-input atoms. It
checks8280 actual pass moment transfers, Holder and mean-minimum
selection, and executes2280 real chosen passes including final sorting.
The recorded costs are9140 moves,43834 comparisons and37908 scans.
It separately checks64 exact rational cooling-constant cases. Small
temperatures calibrate the transfer identities; they do not replace the
large production cutoff or claim a finite test of the asymptotic result.
