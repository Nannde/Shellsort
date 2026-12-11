# Parameterized rational-geometric windows: the exact density/conductor tradeoff

2026-10-26 solo continuation. This is a paper-led extension of the
Incerpi--Sedgewick Frobenius pass method and the 2026 Liu--Zang
rational-geometric construction. It is a research interface, not a new
fully reviewed theorem and not the final ALL-schedule answer. No frozen
registration is changed.

Fix coprime A>B>=2, R=A/B, and a rational alpha>0. Let

    h_t=floor(alpha R^t),

retain every h_t and every companion h_t+1 (when distinct and below N),
sort them decreasingly, and append the finite initial repair ending in1.
The companions are deliberately placed at every index; this avoids the
large-B failure of a sparse logarithmic companion law, where a future unit
pair can lie beyond the available window. The word is input-independent.

For a backbone or companion d at index t, put

    kappa=log_A R,       m_t=ceil(log_A h_t).

The exact denominator-clearing/carry proof in the Liu construction applies
with the future pair h_(t+1),h_(t+1)+1, so j=1. Its conductor statement is

    U_d <= C_(A,B) m_t R (d/B^(m_t)+1)
         = O_(A,B)(m_t d^kappa).                    RG1

The hypotheses needed here are genuine: both future members occur before
d, the complete-window condition is handled separately, and adding a
companion is an actual gap, not a free unit correction. Incomplete top
windows use the elementary N^2/d insertion bound.

The pass lemma then gives the two terms

    cost_d(N) <= O(min(N^2/d,
                      C_(A,B) N m_t d^kappa)).       RG2

There are at most two gaps at each index. For D below the top cutoff,

    sum_(d<=D) m_t d^kappa
      = O_(A,B)([log D/(log R)^2] D^kappa).            RG3

This is the density factor that a fixed-ratio argument must retain. The
large-gap side satisfies

    sum_(d>D) N^2/d = O_(A,B)(N^2/[D log R]).          RG4

Balancing gives the explicit all-N upper template

    T(N) = O_(A,B)(
      N^(1+kappa/(1+kappa))
      [log N/(log R)^2]^(1/(1+kappa))
      [1/log R]^(kappa/(1+kappa)) ).                  RG5

For fixed A,B this recovers the usual rational-geometric subquadratic
family, with a transparent constant and no hidden claim that a finite
search extrapolates. For A=B+1 large, kappa~1/(B log B) but the density
factor is ~log N·B^2; the small exponent does not by itself yield N log N.
Even setting the still-uncontrolled C_(A,B) to a constant in this proxy
leaves a bad density tradeoff: suppressing N^kappa requires B growing
roughly as log N/loglog N, which inflates that factor. Thus merely making
the constant uniform would NOT establish a sub-Pratt result from RG5.
One would need a genuinely sharper average multiplier bill or shared
actual fee, not just a better presentation of this same bound.

The same pass-sum accounting also exposes why the earlier finite probes
were deceptive: for R=1.3 at N<=10^6 the measured missing-multiplier sum
is only a few hundred, but fixed-ratio asymptotics eventually contain the
d^kappa factor. No finite worst-case result was promoted from those runs.

The per-pass cost here can include actual comparisons: C_d<=W_d+N-d,
and the additional scans sum to sum_d(N-d)<=N times the pass count.
They cannot be omitted when parameters vary. For fixed A,B this overhead
is O_(A,B)(NlogN). Poonen's fixed-word comparison lower still applies.

## Exact quantities used in the continuation

The semigroup state before d is the positive closure of the already
executed larger gaps. A multiplier k is missing only when kd is absent from
that closure. The pass lemma charges one O(N) unit per missing multiplier;
it does not assert that every pass has constant moves. Parent-ready
compilation can be added, but it changes the word and must be paid through
the same actual refinement argument. This note keeps the descending word
and uses the standard Frobenius interface directly.

The unresolved positive target is a stronger construction whose density
and conductor terms jointly beat RG5, possibly by paying the actual
ordinary history instead of all missing multiples independently. Every
O_(A,B) constant and sufficiently-large threshold in this note is STILL
parameter-dependent; no substitution A=A(N),B=B(N) is authorized by the
fixed-parameter argument. RG5 is a route specification and a warning
about its cost, not a final complexity result.
