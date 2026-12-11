# Finite endpoint closure and a same-word binary/rank cost separation

This supplements scratch-agent-binary-global-moment-weighted-word-61.md.
The static and amortized binary proof depends on the retained weighted
spectral certificate, not on the sampling law that produced the gaps.
It therefore applies to BOTH the original jointly weighted-spectral-and-
AL3 refined family and the registered section-227 nested-coset family.
It does not apply to an arbitrary AL3-only or newly pinned mixed word
without that certificate.

## 1. The exact registered nested-coset certificate

scratch-agent-coset-weighted-spectral-compatibility-61.md proves the same
weighted threshold as the original weighted selection. Its (CS2) controls
the event lambda_w<2delta, with

    delta=exp(-2 sqrt(log log m)).

Its (CS8) globally nested dyadic coset schedule fits (CS1) at every
controlled old window. The finite global selection explicitly imposes
every registered weighted spectral condition, AL3, and the phase mesh
jointly in the constrained-coset experiment. Thus the actual selected
words have the old-anchor/old-generator certificate used by the binary
height bound. There is no promotion from AL3 alone and no appeal to the
unrestricted sampling theorem.

Let M be the physical dyadic scale of the current band [M/2,M), and let
m be the actual retained old anchor used by its spectral certificate.
Only m comparable to M is required here. In the dyadic-anchor version,
M itself is present through the preceding phase's divisible anchor. An
endpoint-anchor convention m=M-1 gives the same capacity by comparability.
No exact doubling of those numerical endpoint anchors is assumed.
In particular the controlled binary band-start state satisfies

    I_1 <= C N M exp(2 sqrt(log log M)).                (1)

The section-242 same-input rank lower uses this section-227 word family,
and its local lower is uniform over the permitted central choices. Both
bounds concern the same finite word at each N.

## 2. Exact elementary binary capacity at an unaligned top

Every complete binary gap-g pass shifts at most

    I_g <= N^2/(4g).                                  (2)

Indeed its g-chains have lengths a or a+1, where N=ag+r and 0<=r<g.
Their maximal binary inversion counts are floor(length^2/4). If a is
even, their sum is

    g a^2/4 + r a/2 = N^2/(4g)-r^2/(4g).

If a is odd, their sum is

    g(a^2-1)/4+r(a+1)/2
      =N^2/(4g)-(g-r)^2/(4g).

Both give (2), including g>N where every chain has length at most one.

For arbitrary physical N, use the exact arbitrary-N construction from
the weighted-family note, with P=2^floor(log2 N) and complete phases at
scales at most P. Let A=log N and let

    b_N=O(sqrt(log log N))

be the greatest required old-window depth. A physical band M=P/2^u lacks a full
old window only when u<=b_N, as proved in the original weighted note.
Every fitting g in [M/2,M) has, by (2),

    I_g <= N^2/(2M) <= N 2^u.

All such near-top bands have O(A/log A) regular gaps plus a constant
number of mandatory anchors. Summing the geometric capacities gives

    W_top <= O(N (A/log A) sum_{u<=b_N}2^u)
           <= O(N (A/log A) exp(O(sqrt(log A))))
           = o(N A^2/log A).                          (3)

Gaps at least N may be omitted because they are vacuous. The proof uses
actual physical N, with no assumption that N is divisible by a gap.
For the dyadic section-227/242 family simply take P=N.

## 3. A present coprime pair closes the finite bottom

Let m_* be the fixed sufficiently large spectral-selection cutoff.
Choose once a fixed dyadic H>=2m_*. The mandatory triple in phase H
already contains H-1 and H/2. For sufficiently large N, both have been
executed before any remaining gap g<H/2. They are coprime because H is
a power of two. Their numerical semigroup contains every integer
distance at least

    c=(H-2)(H/2-1).

Retained sortedness at both gaps therefore rules out every inversion
whose physical distance is at least c. Every subsequent pass preserves
these two sortedness certificates. At any remaining gap g, only pairs
at distance tg<c can invert, so

    I_g <= N floor((c-1)/g) <= N(c-1).

There are finitely many stages with gaps below H/2, since H is fixed and
the finite words use descending deduplication. Hence their entire shift
cost, including the final gap-1 cleanup, is O(N). This uses an already
present mandatory coprime pair; no extra expensive near-cutoff pass is
inserted. The finitely many N below H are absorbed in the eventual
asymptotic constant. The pair argument also applies to the arbitrary-N
construction once phase H fits below P.

## 4. Full binary bound

For each complete binary gap-g pass the exact identity is

    Delta I_1 = g I_g.

It also gives the stronger universal binary static bridge

    I_d <= I_1/d,

by applying a complete d-sort: d I_d=I_1-I_1(output)<=I_1. This removes
the unnecessary N/2 correction from the earlier Cauchy-based interface.

For band amortization use weights 1/M_b at the PHYSICAL dyadic scales
M_b=M_0/2^b, even if the certificate's actual old anchors are M_b-1 or
another comparable number. Every current g is at least M_b/2, so its
inverse coefficient is at most 2/M_b. Write V_b for I_1 at the actual
band start and D_b for its total drop. On one actual trajectory,

    sum_b D_b/M_b
      <= V_0/M_0 + (1/2)sum_{b>=1} V_b/M_b,

with the nonnegative terminal term discarded. Insert the physical-scale
capacity (1). This gives

    W_controlled <= O(N log N exp(2 sqrt(log log N)))
                  = o(B(N)),

where B(N)=Theta(N log^2 N/log log N) is the mandatory pass budget.
Combine with (3) and the O(N) bottom cost:

    max_{binary inputs} W_word = o(B(N)),
    max_{binary inputs} C_word = Theta(B(N)).          (4)

The comparison upper uses C<=B+W. Every nonvacuous insertion stage makes
at least N-g key comparisons, so the mandatory B also gives the lower;
the constant-zero input attains exactly B comparisons and zero shifts.

## 5. Quantitative zero-one cost separation on the section-227/242 words

For the same selected nested-coset words, section 242 supplies one
rank-compressed distinct-key finite input with

    W_word,C_word >= Omega(B(N)d(N)),
    d(N)->infinity.

Therefore

    (worst distinct-rank comparisons)/(worst binary comparisons)
       >= Omega(d(N)).                               (5)

Equation (5) is a same-word cost separation. It concerns actual standard
insertion comparisons and complete passes, rather than a sum of fresh
stage witnesses. It does not contradict a zero-one correctness principle,
and it supplies no distinct-rank O(B) theorem. It does not identify these
constrained selected words with the unconstrained lexicographically first
word or exclude a different schedule with stronger temporal properties.

The new endpoint statements are elementary finite bounds; no finite
random experiment is used to establish their asymptotics. The exact
binary moment identity has its separate exhaustive verifier. The
spectral selection and section-242 rank lower are the already registered
analytic inputs to this consequence.
