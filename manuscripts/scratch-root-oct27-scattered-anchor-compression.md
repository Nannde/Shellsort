# Sparse valuation anchors: the output condition closes, acquisition remains paid

2026-10-27. Root candidate companion to IGA. Unregistered, not Lean
verified. IGA has the desired complete conditional price but unproved
output exponent. This alternative has a proved strong output certificate;
its complete acquisition price has not been improved asymptotically.
The two candidates must not borrow each other's missing half.

## SAC1. Explicit retained basis from sparse actual anchors

Let H=2^h and choose anchors0=a_0<a_1<...<a_m=h with widths
r_i=a_(i+1)-a_i. Assume the ACTUAL input holds H and every
f_i=H+2^(a_i), i<m. In particular f_0=H+1 is supplied at the original
Fix(H,H+1) entry. For a_i<=v<a_(i+1), the positive multiple

    g_v=2^(v-a_i)*(H+2^(a_i))

is genuinely held and hasvaluationv. MDR/DEC therefore gives the exact
ordinary Gaussian certificate

    V_SAC=(1/12) sum_(i<m)
                 (H²+2H*2^(a_i))*(4^(r_i)-1).          (SAC1)

This follows by summing (g_v²-4^v)/4 over each segment, not by mixing
different input maxima. In particular if r_i<=r,

    V_SAC <= m H² 4^r/4,
    sigma<= (H/2)*2^r*sqrt(m).                         (SAC2)

Taking r=Theta(log h) gives onlyO(h/log h) anchor requests and
sigma<=H*poly(h). Thus for every fixeda>1 the resulting actual
output meets sigma=O(H^a) at sufficiently largeH. This is strong
enough for PST withsomea<sqrt2. No conductor hypothesis is needed.
The formula works for a short final segment and arbitrary uneven widths.

## SAC2. A literal paid acquisition, with no free anchor

Starting from trueFix(H,H+1), request the chosen f_i in descending
valuation. For each requestedg use this deterministic recursion:
ifg is already in the CURRENT positive semigroup, skip it. Otherwise
first acquire2g, then3g, recheckg, and execute one completeg-pass if
still missing. Each actual acquisition has genuinely held2g,3g parents,
so it is matching and costs at most3n TOTAL. The initial conductor
H(H-1) supplies a finite terminal tail; every recursive edge increasesg,
so the procedure terminates. Exact positive closure updates are arithmetic
certificates, not executed passes or free new generator orders.

Every requested terminal is actually held at the end, at every input
length. If p(h) is the number of actual compiled passes, the all-input
conditional TOTAL is at most3n p(h), and SAC1 applies to the output.
This is a fixed word: only parameters and previously selected arithmetic
gaps choose requests. Actual keys never choose a branch.

A coarse safe count is finite but insufficient: each requested anchor
has at mostO(h²) potential2/3-multiple ancestors below the INITIAL
conductor, so p(h)=O(mh²) without exploiting sharing. No smaller
growing-family bound is inferred from the finite results below. The
desired PST price would require p(h)=O(h²/log h), or another genuine
joint fee with scans included. Independent expensive compilers do not
supply that missing result.

## SAC3. Exact finite sharing and comparison with IGA

`scratch_root_oct27_scattered_seed_probe.py` executes this arithmetic
compiler, retaining ALL shared positive orders and testing both parents
before every added gap. It records the complete actual compiled gap list.
For descending anchors at h6,8,10,12,14 with spacing roughlylog h,
the observed counts are7,14,23,34,52. For example h14 uses terminals
atvaluations13,12,8,4,0; its52 compiled passes include every ancestor,
and the final dyadic certificate is4V=70150946816. These are finite
certificate values. They do NOT prove p(h)=O(h²/log h) or any new
optimal asymptotic order. Ascending order can cost more (71 at h14)
even though the same terminal anchors and SAC1 output bound are held.

This candidate and IGA expose complementary obligations:
* IGA: completeO(nh²/log h) price is proved; requiredoutput exponent open.
* SAC: requiredoutput exponent is proved; cheapcomplete acquisition open.

A successful joint construction must establish both on ONE actual word
and ONE ordinary input history. Combining IGA's pass count with SAC's
unexecuted terminals would be invalid. Work continues on sharing actual
ancestors or proving lower-cost positive representatives across segments.

Subsequent all-size result: the algebra route proved SD3 in
`scratch-agent-oct27-algebra-global-scattered-multiple-dfs-count.md`.
For THIS descending multiple-only,2-first/3-second DFS, with maximal
valuation spacing Delta, the actual pass count is at least
[h²/2-h Delta/2-h]/log_2(3). Thus Delta=o(h), including SAC's logarithmic
spacing, forces Omega(h²) passes. The earlier finite counts are no longer
a reason to expect that compiler to attain PST's fee. SAC1's output
theorem remains valid, and no restriction on all possible acquisitions
or on arbitrary Shellsort schedules follows. Root's shifted/nonmultiple
parent experiment changes the helper grammar and must pay its own bill.
