# Arbitrary target-gap charge and a certified binary history budget

This note is strictly about binary inputs unless an explicit numerical lift
is stated. It proves interfaces and a conditional multiband bound. It does
not assert spectral certificates for an AL3-only word, nor for the pinned
mixed-word candidate, and it does not solve the distinct-rank lift.

## 1. One retained residue-one gap pays for any target gap

Let a finite binary array b be sorted at p, with p == 1 (mod d). Let b'
be its complete sort at an arbitrary positive target gap g. Write I_g for
the binary inversion count within g-chains, and Delta I_d=I_d(b)-I_d(b').
Let K be the number of positions that change from 1 to 0. Then

    I_g <= ((d-1)p/g) K + (d/g) Delta I_d.             (G)

In particular K<=floor(N/2). There is no initial d-sortedness assumption,
and g can be an anchor or mixer of any residue.

Use the exact charge-square and source/sink pairing identities proved in
scratch-agent-keyspan-charge-payment-61.md. Pair sources u with sinks v in
each g-chain, write v-u=tg, and set j=tg mod d, 0<=j<d. The retained
semigroup gap s=jp has the same residue as tg. The charge inequality for s
gives

    floor(v/d)-floor(u/d)+c_{v mod d}-c_{u mod d}
      >= (tg-jp)/d.

If j=0, s=0 and the charge inequality is equality; this causes no exception.
The nonnegative quadratic count-change term may be discarded. Sum over
pairs, use sum t=I_g and sum j <= (d-1)K, and rearrange to obtain (G).
For g comparable to p comparable to a scale M, the additive term is O(dN)
and the drop coefficient is O(d/M).

Layer cake also proves the numerical span version

    S_g(A) <= ((d-1)p/g) T(A,Q_g A) + (d/g) Delta S_d.

The T term is half the value L1 change, not the number of numerical shifts.

## 2. A universal binary comparison between I_d and I_1

Let Z_r be the number of zero bits at positions congruent to r modulo d,
and Z=sum Z_r. Count each binary inversion by its zero endpoint:

    I_d = sum_{zero i} floor(i/d) - (1/2)sum_r Z_r(Z_r-1),
    I_1 = sum_{zero i} i - Z(Z-1)/2.

Therefore the exact difference is

    I_d-I_1/d
      = (1-1/d)Z/2 - sum_r r Z_r/d
        - (1/2)(sum_r Z_r^2-Z^2/d).                  (B1)

Cauchy gives sum Z_r^2>=Z^2/d, so

    I_d <= I_1/d + N/2.                              (B2)

This finite comparison holds for every binary array, with arbitrary N and
unequal residue-chain lengths. It provides the missing factor 1/d in the
static spectral interface. It is not a corresponding comparison for the
unweighted inversion counts of general distinct-rank inputs.

## 3. A verifiable full-prefix hypothesis supplying the static capacity

Let the actual retained prefix contain an old anchor m and old generators
g_1,...,g_s, so the present binary array is sorted at every such gap. Choose
nonnegative weights w_j summing to one. Repeated generators may be listed
with multiplicity. Define

    C = sum_j w_j ceil(g_j/m),
    lambda = 2 min_{1<=t<m} sum_j w_j sin^2(pi t g_j/m).

Assume lambda>0. The conditions refer to generators actually retained by
the prefix, not fresh profiles or a separately chosen stage input.

Because m is retained, the zero bits form initial segments of the m-chains.
Let ell_r be those zero heights. The finite predecessor argument gives

    ell_{r+g_j}-ell_r <= ceil(g_j/m).

The residue translation is balanced, so its edge L1 is at most
2m ceil(g_j/m). Thus the weighted edge L1 is at most 2mC. The Fourier
Rayleigh/coarea argument from the existing weighted spectral interface
gives

    sum_r |ell_r-mean(ell)| <= 4mC/lambda.             (H1)

For completeness, the symmetric weighted residue walk has conductance
h>=lambda/2. Coarea bounds median L1 by edge L1/(2h), and mean L1 is at
most twice median L1. These three bounds prove (H1), with no finite-cutoff
alignment assumption.

Let the globally sorted binary array have its Z zeroes first. Its m-chain
heights u_r differ from Z/m by less than one. The number E of zeroes lying
outside that natural physical prefix satisfies

    2E = sum_r |ell_r-u_r| <= 4mC/lambda+m.

Each excess zero can be paired with a missing zero; their physical
displacement is at most N-1. The binary global inversion area is exactly
their total displacement, hence

    I_1 <= N E <= Nm(2C/lambda+1/2).

Combine with (B2):

    I_d <= (Nm/d)(2C/lambda+1/2)+N/2.                 (H2)

This is the strict static binary history interface. If m is comparable to
the current scale M, C=O(1), lambda^{-1}=O(r_M), and d<=M r_M, it gives

    I_d <= O(N M r_M/d),
    (d/M) I_d <= O(N r_M).                           (H3)

## 4. Which existing candidate supplies the hypothesis?

The deterministic interface in
scratch-agent-weighted-band-spectral-upper-61.md is exactly of this kind.
Its old-band weights have C<=4 and its jointly spectral-and-AL3 refined
selection has

    lambda >= 2 exp(-2 sqrt(log log m)).

For r_m comparable to log m/log log m, the reciprocal of this lower bound
is eventually at most r_m, because

    2 sqrt(log log m) <= log log m-log log log m

eventually. Thus that NEW refined family supplies (H3) wherever its full
old-band window is present. Near-top missing windows require the separate
elementary treatment already used in that note.

The implication cannot be imported into the previous AL3-only selection:
the weighted note explicitly constructs a new joint refinement, and does
not assert a spectral gap for an arbitrary AL3-valid choice. Nor does that
selection automatically certify the pinned mixed-word candidate whose
central gaps are all 1 modulo d. That candidate needs its own weighted
spectral certificate, or another proof of (H3). A residue-one restriction
already forces a small character at modulus d, so its gap cannot simply
be copied from the unrestricted sampling argument.

The p/h-only common-period example is excluded by a genuine positive
lambda certificate. If all retained generators have a common divisor
c>1 with m, a nonzero character is trivial on every generator and
lambda=0. Merely gcd=1 is insufficient to give the quantitative
lambda>=Omega(1/r_M) requirement; it only removes that exact obstruction.

## 5. Between-band rescaling on one binary trajectory

Let descending dyadic scales be M_b=M_0/2^b, put w_b=d/M_b, and let V_b
be I_d at the actual start of band b. Complete-pass monotonicity ensures
I_d never increases. Suppose the charge coefficient of each pass in band
b is at most kappa w_b. Let D_b be the sum of its actual I_d drops.
Then D_b<=V_b-V_{b+1}; any intervening uncharged passes only increase
that right-hand drop. With a nonnegative terminal V_{J+1}, summation by
parts gives

    sum_{b=0}^J w_b D_b
      <= w_0 V_0 + sum_{b=1}^J (w_b-w_{b-1}) V_b
      <= w_0 V_0 + (1/2)sum_{b=1}^J w_b V_b.         (R)

If every band-start state has the certified capacity (H3), (R) is
O(N sum_b r_{M_b}). Regular fine residue-one passes add O(N) each via
the earlier p/h charge theorem. A constant number of anchors/mixers add
O(dN) per band via (G), when their gaps and retained p are comparable
to M_b. Consequently the charged binary bands cost

    O(N sum_b r_{M_b}+Nd J),

on this one actual trajectory. Uncertified near-top windows and the
terminal tail are outside this conditional statement. Numerical distinct
rank inputs also remain outside it: threshold integration inserts the
additive value-change T instead of the binary O(N) term.

These qualifications are hypotheses of the bound, not optional caveats.
