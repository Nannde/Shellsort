# Exact linear prefix cost and a conditional whole-word matching theorem

2026-10-10. Independent scratch note; main manuscript unchanged.

**Subsequent result.** The exact tail hypothesis below remains open, but the
leading whole-word coefficient has now been proved without it:
scratch-agent-fourcount-leading-tail-upper-61.md gives a piecewise quadratic
four-count certificate, tail upper \(7k^2/2+k-1\), and full-word upper
\(7k^2/2+5k-2\). Together with the existing lower this proves
\(W_D(Q_k)=7D^2/32+O(D)\) unconditionally. The conditional statement below
records the sharper consequence that would follow from the exact tail upper.

## Exact prefix maximum

Let \(k\ge2,D=4k\), and execute prefix \((2k+1,2k)\) on an arbitrary
permutation. Each pass has only two-token nontrivial chains.
The first pass has \(2k-1\) such chains; the second has \(2k\).
Therefore

\[
                 M_{\rm prefix}\le4k-1.
                 \tag{A1}
\]

This bound is exact. Label input tokens by their initial positions and
assign increasing ranks in the following token order:

\[
 2k,\quad
 [\,2k+1+i,\ i\,]_{i=0}^{2k-2},
 \quad2k-1.
 \tag{A2}
\]

Every first-pass pair \((i,i+2k+1)\) is inverted because token
\(i+2k+1\) precedes token \(i\) in (A2); hence all \(2k-1\) swaps occur.
Afterwards each second-pass pair is inverted by these rank inequalities:

* at physical pair \((0,2k)\), token \(2k\) is below token \(2k+1\);
* at \((i,i+2k)\), \(1\le i\le2k-2\), token \(i-1\) is below token
  \(2k+1+i\);
* at \((2k-1,4k-1)\), token \(2k-2\) is below token \(2k-1\).

All are consecutive or forward relations in (A2). Thus the second pass
also swaps all \(2k\) pairs, proving \(\max M_{\rm prefix}=4k-1\).
This explicit input pays the prefix bound; it is not asserted to maximize
the later tail simultaneously.

## Physical common image and exact tail

By ordinary gap-order preservation, every prefix output is simultaneously
\(2k\)- and \((2k+1)\)-sorted. Conversely every permutation in that common
fixed image is its own prefix output, because both passes are no-ops.
So the output image is exactly

\[
 \mathcal I_k=\operatorname{Fix}(F_{2k})
              \cap\operatorname{Fix}(F_{2k+1}).
\]

For \(x\in\mathcal I_k\), let \(R=\kappa_2(x)\) and
\(S=\operatorname{Inv}(F_2x)=F(F_2x)/2\). The equality follows because
the two parity chains after the gap-2 pass are sorted. The actual
tail \((2,1)\) has exactly \(R+S\) moves.

Define its genuine common-image maximum

\[
                       T_k=\max_{x\in\mathcal I_k}(R+S).
\]

For the full word \(Q_k=(2k+1,2k,2,1)\), therefore,

\[
              T_k\le W_D(Q_k)\le T_k+4k-1.
              \tag{A3}
\]

The lower uses a tail-maximizing common-image input, whose prefix is
no-op; the upper uses the per-input prefix bound. There is no claim that
the separate prefix and tail maxima share an attaining input.

## Conditional leading matching theorem

The proved closed common-image witness in Section 154 gives

\[
       T_k\ge L_k:=\frac{7k^2-3k}{2}.
\]

If the still-open common-image tail upper

\[
 R+S\le L_k\quad\text{for every }x\in\mathcal I_k
 \tag{H}
\]

is established, then \(T_k=L_k\), and (A3) becomes

\[
 \frac{7k^2-3k}{2}
 \le W_{4k}(Q_k)
 \le\frac{7k^2+5k-2}{2}.
 \tag{A4}
\]

Consequently the complete actual four-pass worst case would satisfy

\[
                 W_D(Q_k)=\frac7{32}D^2+O(D).
\]

This leading-coefficient theorem is explicitly conditional on (H).
The prefix bound and the actual attachment (A3) are unconditional.
The equivalent candidate linear cut
\(S\le(R_0-R)+k(k+3)/2\) remains unproved; the square-root graph budget
does not imply it.

## General selected matching-layer attachment

More generally let \(D=2kh\). Execute any distinct offsets \(kh+s\)
with \(0\le s<h\), in descending order; suppose offset \(0\) is included.
Each pass is a matching of \(D-(kh+s)\) two-token chains. For arbitrary
input its entire prefix cost is bounded by

\[
 P_A=\sum_{s\in A}(D-kh-s)\le|A|D/2.
 \tag{A5}
\]

Preservation implies that the output image is exactly the common fixed
image of these gaps. Any genuine joint bound for a continuation on that
image therefore attaches to an actual full-word upper by adding \(P_A\).
This pays entry for this particular known-layer family with \(O(D|A|)\)
moves; it does not pay arbitrary earlier prefixes.

If the next target is \(h\), its exact reward maximum on the selected-gap
common image is \(R_0=3h\binom{k}{2}\), as established by the positive score
construction. Thus when \(k\) grows faster than \(\log D\), this family
already has super-\(D\log D\) actual target cost. Its cheap entry and joint
gain are useful as a concrete actual attachment and conditional block
interface, not as a proposed universal near-linear schedule.
