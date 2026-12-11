# Growing translate filters: uniform mean payments and a quantitative support obstruction

2026-10-28. This derives a size-dependent consequence from the EXPLICIT
finite-S proof, rather than substituting S_N into an asymptotic constant
depending on S. It also pays the lower-temperature phase with constants
independent of S_N. Neither result is an unrestricted minimax theorem.

## GS1. A two-regime law with a uniform complete mean guarantee

For each N choose any finite integer set S_N in advance. Write B=|S_N|,
M=max({|s|:s in S_N} union{0}), ell=bitlength(B+M+3),

    H_S=2^(480+48ell), r=2M+5,
    K=2^16, H0=2^272.

Start h=floor((N-1)/2) and keep the actual PN calendar
h_next=floor(Kh/(K+1))-2. While h>=H0, choose an odd q in J(h), execute
q,q-2, and advance. At h>=H_S, choose uniformly among candidates satisfying
gcd(p+s,q+s)^3<=h for EVERY s in S_N, where p is the previous anchor;
the first anchor has no check. At H0<=h<H_S, use the full unfiltered
uniform odd band. Finally execute the real gap1 (empty word for N1).

The phase change does NOT end the sorting prefix. It only disables the
filter. All gaps continue to decrease strictly under the same calendar.
This avoids charging a final insertion at the possibly growing H_S.

F2 in the finite-shift proof bounds the filtered rejection fraction by
2^-14 uniformly in S_N at h>=H_S. The conditional actual-state drift
therefore holds with delta=1/4096,noise=2^87. Below H_S the original SN
drift is stronger, so the SAME constants hold on both sides of the switch.
With A=2^100 and alpha=1-2/K,

    1-delta+noise/A=1-2^-13<=alpha².

The actual checkpoint invariant E_WORD Q<=A N h² therefore crosses the
switch without a reset or a new input law. Each pair's moves, comparisons
and scans are paid as before; exit occurs only below the FIXED H0.
The no-pair finite base is N<=2H0. Consequently

    sup_x E_WORD TOTAL(w,x)<=2^329 N bitlength(N)     (GS1)

for EVERY N and EVERY preselected S_N, with the SAME absolute constant.
The bound counts sorting execution; evaluating a possibly large set of
gcd checks during offline generation is separate and is not declared free
as a word-generation complexity assertion.

There are Theta(logN) pairs with Theta(N) scans per pair, so an exact
uniform-INPUT mean minimizing word from this finite conditional support
has mean TOTAL Theta(NlogN), uniformly in S_N. Efficient synthesis is
not claimed. Every support word retains the structural all-input upper
2^550 N^(3/2) and fixed-d upper2^279 d N bitlength(N), because the true
termination cutoff is H0 and all paired gaps obey the same geometry.

## GS2. An exact finite-N gate for the SAME-source lower

Define D as the largest power of two not exceeding
sqrt(N/(1024Kr)). The lower-source proof applies whenever

    D>=H_S,
    equivalently N>=1024Kr H_S².                    (GS2)

The equivalence is exact since H_S is itself a power of two. This is a
computable integer condition, not a nonuniform 'sufficiently large N'.
Under GS2 set a=r-2=2M+3. The previous proof constructs a target at the
first temperature h<=64KrD, where h>32KrD>=H_S. Thus the target and
EVERY earlier stage still use the full set of filters. Their legal
coset-candidate estimates F4--7 apply unchanged, including negative
shifts and even translated gcds. Their constants were already explicit
in B,M,ell and are all implied by D>=H_S.

In particular anchors in q=-a modD can survive the whole filtered prefix;
the target is c-a for a predetermined multiple c of rD. On the SAME
once-ranked original

    Y_i=i-(c/r)((-i)modD)+(c/r)(D-1)/2,

every earlier anchor and companion, and the target anchor, is inert in
moves. The charged companion c-r pays at least ND/(16r). Its later
completion through the switch and unfiltered low phase cannot remove
that already paid fee. It belongs to a genuine complete support word
by the nonempty-selection theorem and the actual final1.

Since D>=sqrt(N)/(64sqrt(Kr)), this gives the UNIFORM numerical lower

    max_(supported w) max_x W(w,x)
       >= ND/(16r)
       >= N^(3/2)/(1024 sqrt(K) r^(3/2)),            (GS3)

whenever GS2 holds. Comparisons and TOTAL obey the same lower. There
is no hidden constant depending on S_N in GS3. The upper remains
O(N^(3/2)); matching lower order for growing M is NOT claimed.

## GS3. Polylogarithmically growing sets, and a polynomial range

For integer shifts with |s|<=M there are at most2M+1 distinct choices.
Also 2^ell<=2(B+M+3), so

    H_S<=2^528(B+M+3)^48<=2^528(3M+4)^48.

The right side of GS2 is therefore bounded by C(M+1)^97 for an ABSOLUTE
constant C (including the fixed K). Consequently:

* If M_N=O((logN)^a) for any fixed a>=0, GS2 holds eventually and GS3
  gives Omega(N^(3/2)/(logN)^(3a/2)) for the support maximum, with the
  usual constant depending only on the stated bound on M_N.
* If M_N<=C0 N^eta for fixed C0 and0<=eta<1/97, GS2 again holds eventually,
  and the support maximum is Omega_(C0)(N^(3/2-3eta/2)).

These bounds exceed Nlog²N asymptotically in the stated regimes. Thus
checking all offsets in a logarithmic or any fixed polylogarithmic range
does not provide a small bound for EVERY supported word. The polynomial
exponent1/97 is a sufficient range from the explicit constants and is
NOT asserted to be a sharp transition for these filters.

If M grows faster or GS2 fails, this argument makes no lower assertion.
It also does not apply to arbitrary time-varying shift sets chosen from
the previous gap history, unless all of their checks can be covered by
a prescribed S_N satisfying the same gate.

## GS4. Growing-order risk with explicit dependence on the filter range

Let L be the number of prefix pairs through the target. The same ORIGINAL
source is fixed independently of all earlier random anchors. The prior
conditional candidate counts give event probability at least

    ((32r+1)D)^(-L).

No independence of conditional anchors is assumed: multiply their
conditional lower probabilities. At p=2L, GS3's paid pass yields

    ||TOTAL(w,x)||_p
       >= N sqrt(D)/(16r sqrt(32r+1))
       >= c N^(5/4)/(K^(1/4) r^(7/4)),              (GS4)

with an absolute c>0. For polylog M, the calendar gives L=Theta_K(logN)
and GS4 grows faster than pNlogN. This excludes that particular uniform
growing-order risk estimate for the two-regime law. It is not a lower
on fixed-order moments or on uniform-INPUT moments of a selected word.

## GS5. Verification and the exact research boundary

The generator implements BOTH phases with exact integer predicates and
continues pairing until H0. The verifier checks15 exact eligibility gates
including immediately below and at the boundary, three growing sets
S_N={0,...,bitlength(N)} at N=2^4096,2^8192,2^16384, and all uniform
contraction constants. It generates80 filtered production prefix pairs,
checks five phase crossings, and generates one complete low-phase word
of26573 pairs plus final1. The80-pair runs are prefixes, not reported
as complete filtered words. Scripted production draws separately confirm
actual rejection above H_S and deliberate acceptance of the same kind
of high-gcd candidate below H_S. All checks pass.

The lower's actual-array interface is the independently executed
finite-shift source audit; this new verifier checks its quantitative
eligibility and the new two-regime generator. No giant physical arrays
or offline minimizing words are claimed to have been executed.

We have not proved that EACH supported word is costly. The minimum over
supported words may still be much smaller than the support maximum.
The unrestricted optimal fixed schedule, actual worst moves/comparisons
and matching asymptotics remain unresolved. The result rules out relying
on these growing but limited-range checks as a support-wide guarantee,
while preserving a uniform mean construction and its correctly paid tail.
