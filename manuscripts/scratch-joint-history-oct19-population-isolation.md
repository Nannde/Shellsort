# A real isolated late bank defeats a population-only harmonic bank

2026-10-19. This continues joint-history research; it is a boundary for
one proposed credit and is not a Shellsort upper bound. No frozen artifact
or registered verifier is changed. The proof below is all-size and uses
one actual numeric input throughout.

Let G_m be the low-bit reflected Gray list, with

    G_1=(0),
    G_(2q)=(2G_q, 2 reverse(G_q)+1).

An aligned forward crossbar uses cyclic shifts G_m; an aligned reverse
crossbar uses reverse(G_m). The project's canonical crossbar uses shifts
1+G_m. All shifts are modulo the bank size.

For a pair of input populations put

    Psi(L,R)=sum_{a in L,b in R,a>b} 1/(a-b),

with ordinary compressed ranks 0,...,2m-1. The additive candidate
W<=C(m+Psi) would distinguish the cheap all-inverted population from the
alternating hard population. Nevertheless it is false for every constant
C, even though the same m+Psi would be adequate for a single-active-row
star. The issue is actual acquisition of an arbitrary late population.

## Both time orientations have an actual logarithmic hard family

Let F_m be the following aligned forward input. F_1=([1],[0]). Given
F_q=(L,R), put its low-rank copy on source-even/sink-even coordinates,
and its high-rank copy, with 2q added, on source-odd/sink-odd coordinates.
The first q rounds run these two exact F_q children. Their populations
are completely separated, so afterwards the sole active late bank sends
high-child sources to low-child sinks. Its first perfect matching has q
successes and then it is permanently sorted. Consequently

    f(1)=1,  f(2q)=2f(q)+q,
    f(m)=m(1+(log_2 m)/2).

Now build B_m, a reverse-oriented input. For m=2q, use a low F_q copy on
source-even/sink-odd and a high F_q copy on source-odd/sink-even. The
second sink embedding is translated by one local coordinate, so that the
first q reverse rounds, whose shifts are 1+2G_q, run the two actual
aligned F_q children. Again the separated populations make the late bank
cost exactly q. Thus B_m has exactly f(m) successes as well. This is a
direct numeric construction, with no freely chosen intermediate outputs.

## Acquire B_q from a parent with only three global rank runs

Take the canonical parent bank size m=2q. Write B_q=(L,R), using ranks
0,...,2q-1. Define one parent input by

    parent_source[2i]       = i,
    parent_source[2i+1]     = 3q+i,
    parent_sink[2(i+1)]     = q+L[i],
    parent_sink[2(i+1)+1]   = q+R[i],

where the displayed parent coordinates are modulo 2q. The initial source
population is precisely [0,q) union [3q,4q), and the sink population is
[q,3q). Thus its numeric source/sink type word has just three runs.

The first q parent rounds have odd shifts. Source-even/sink-odd is
entirely ordered and inert. Source-odd/sink-even is entirely inverted;
its first matching makes exactly q swaps, installs the arbitrary q+L
values at the odd sources, and leaves only high values in even sinks.
Every remaining early round is inert. In the late rounds the even-source
direction remains inert, while odd sources and odd sinks execute the
one prescribed B_q input. Their local shifts are 1+reverse(G_q); the
one-coordinate sink translation in the display removes that 1 exactly.

Therefore the SAME parent's complete fee is

    W_parent = q+f(q) = 2q+(q/2) log_2 q
             = m+(m/4) log_2(m/2).

On the other hand its initial population bank is independent of all
physical permutations:

    Psi_parent=sum_{i=1}^q sum_{j=0}^{2q-1} 1/(i+j).

There are at most min(d,q) summands of denominator d. Hence

    Psi_parent <= q+q sum_{d=q+1}^{3q-1} 1/d
               <= q(1+log 3) < 3q = O(m).

It follows that W_parent/(m+Psi_parent) tends to infinity. A potential
that is a function only of the initial source/sink rank type, with O(m)
value on this three-run type, cannot pay the actual mixed Gray history.
The same construction exhibits why acquisition must retain the output
arrangement: one early perfect matching can install an arbitrary hard
late population from a globally simple rank type.

## Independent literal calibration and remaining work

The companion `scratch-joint-history-oct19-population-isolation.py`
constructs F, B and the parent directly and executes every actual cyclic
comparator. For q=1,2,...,256 through powers of two, both orientations
agree with f(q), every parent has exactly q early successes, and its late
fee is f(q). Examples (parent m,W) are (32,64), (128,320), (512,1536).
These checks calibrate coordinate translations; the recurrence and the
displayed actual populations prove the all-size statement.

This excludes the harmonic population-only candidate, not mixed Gray
O(m log m), and not a signed state potential which retains endpoint
order and charges acquisition. Research continues on that whole-history
fee; this counterexample is not a stopping result.
