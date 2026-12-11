# Same-band disorder has a transport term beyond first entries

2026-10-10. Independent note. Main manuscript unchanged. This supplies an
exact physical-span potential identity and a canonical full-Pratt counter
to charging all positive span variation only to new same-band entries.
It does not disprove a different global polylogarithmic payment theorem.

## A span potential and its exact internal payment

For each original contiguous-rank birth band K, define

\[
 \Psi_K(x)=\sum_{i<j, x_i>x_j, x_i,x_j\in K}(j-i),
 \qquad \Psi=\sum_K\Psi_K.
\tag{T1}
\]

The canonical initial input has Psi=0. A same-band inversion swap of
ranks a>b at positions i<j, distance h=j-i, satisfies

\[
 \boxed{\Delta\Psi=-h(a-b).}
\tag{T2}
\]

To verify it, the swapped pair drops weight h. Each other rank c in K
strictly between b and a drops a further h: if its position is between
i and j, its two inversion distances sum to h and both disappear; if
outside, one inversion transfers from the farther endpoint to the nearer
endpoint. Ranks outside (b,a) give zero net change. Because K is a
contiguous rank interval, there are exactly a-b-1 intermediate ranks.
Other bands do not change their physical positions or pair orientations.

Consequently the total weighted same-band cost of any inverted-swap
execution obeys the exact telescope

\[
 \sum_{\text{same-band swaps }s}h_s(a_s-b_s)
 =\sum_{\text{cross-band swaps }s}\Delta_s\Psi-\Psi_{\rm final},
\tag{T3}
\]

using Psi_initial=0. The last term vanishes if the final word is sorted.
In particular the left side is at most the sum of positive cross-band
increments. This is an upper payment identity, not an entries lower.
It retains both the physical gap and actual within-band rank span.

## Complete cross-band update, including existing-inversion transport

Swap a>b, with different bands A=band(a), C=band(b), at i<j=i+h.
Write c_k=x_k in the pre-swap state. Then

\[
\begin{aligned}
\Delta\Psi={}&
 \sum_{i<k<j,\ c_k\in C,\ c_k<b}(k-i)
 +\sum_{i<k<j,\ c_k\in A,\ c_k>a}(j-k)\\
&-\sum_{i<k<j,\ c_k\in A,\ c_k<a}(k-i)
 -\sum_{i<k<j,\ c_k\in C,\ c_k>b}(j-k)\\
&+h\Big(
 \#\{k<i:c_k\in A,c_k>a\}
 +\#\{k>j:c_k\in C,c_k<b\}\\
&\hspace{27mm}
 -\#\{k>j:c_k\in A,c_k<a\}
 -\#\{k<i:c_k\in C,c_k>b\}\Big).
\end{aligned}
\tag{T4}
\]

The first line is the span-weighted first-entry birth from §139.1.
The second line removes existing same-band inversions inside the jump.
The third/fourth lines transport existing outside inversions: moving an
endpoint away increases its span by h, and moving toward it decreases
the span by h. These terms preserve the pair's rank interval and do not
create a new particle. Omitting them invalidates a span-potential payment.

An alternative compact form records each endpoint's physical index within
its band. Let r_a,r_b be its zero-based relative ranks, rho the number of
A-tokens strictly before i, and sigma the number of C-tokens strictly
before j. Then

\[
\Delta\Psi=h[(\rho-r_a)+(r_b-\sigma)]
 +\sum_{i<k<j,c_k\in A}(j-k)
 +\sum_{i<k<j,c_k\in C}(k-i).
\tag{T5}
\]

This follows from
Psi_K=sum_t t p_t-sum_{r in K}r p(r), where p_t is the t-th increasing
physical position occupied by K and p(r) is the position of its relative
rank r. The band-rank versus physical-order mismatches in (T5) encode the
transport contribution that a semigroup birth count discards.

## An actual canonical powers-of-two Pratt counterexample

Take B=32 and the full descending legal Pratt word

    (27,24,18,16,12,9,8,6,4,3,2,1).

Its canonical initial ranks are

    (16,5,11,6,1,12,8,2,17,18,9,13,22,3,14,4,
     19,20,23,7,26,24,10,15,27,21,29,25,28,30,31,0).

Immediately before the gap-4 swap of positions (13,17), the current word
is

    (0,1,4,2,6,5,11,3,7,8,16,9,14,12,17,18,
     22,10,23,13,26,24,19,20,27,15,29,25,28,30,31,21).

These positions carry ranks (12,10). Rank 12 belongs to the original
gap-8 birth band {11,12,13,14,15}; rank 10 belongs to the original gap-9
birth band {8,9,10}. This is a cross-band swap, and its number of new
same-band entries is zero. In its open interval the ranks are 17,18,22,
none in either endpoint band. Nevertheless, the existing same-band pair
(14,12) changes physical positions from (12,13) to (12,17), increasing
its span from 1 to 5. The full same-band inversion list is

    before: (6,5;4,5), (14,12;12,13), (14,13;12,19),
    after:  (6,5;4,5), (14,12;12,17), (14,13;12,19).

Thus Psi rises from 9 to 13 with zero first-entry births. This is exactly
the +h term from the old inversion whose larger endpoint 14 lies left of
the moving rank 12. The relevant spans 1 and 5 are both holes of the
post-gap-4 semigroup <4,6,9>. The move keeps their residue 1 modulo 4.
Therefore ordinary semigroup closure and residue legality do not prevent
the transport increase.

For every strictly increasing span weight f, the analogous inversion
potential increases by f(5)-f(1), again without a new same-band entry.
Hence a local rule assigning all positive physical-span disorder to the
new entries of that cross swap already fails on this canonical full-Pratt
input. This says nothing against a rule that also pays the transport term.

## An unbounded-amplitude canonical scaling family

The same transport defect can be scaled analytically without computation.
For any integer G>=1, use B=32G and the gap word consisting of the above
Pratt word multiplied by G, followed by an extra final gap 1 if G>1.
This is a legal descending word, but is not the complete Pratt word when
G>1. Before the final unit gap, all born endpoints are multiples of G;
their physical positions are phi(i)=G(i+1)-1, i=0,...,31. Their ranks and
all gap-sort trajectories on this one residue class are the exact B=32
trajectory. Unborn endpoints remain at their original positions by the
strong future-band invariance lemma. Thus the analogous gap-4G cross swap
has zero entries and transports the same old-band pair from span G to 5G,
raising Psi by 4G.

This proves that no gap-independent additive bound on the positive span
increment in terms of that event's first-entry count can hold even for
canonical birth inputs. Its normalized increment divided by the current
gap remains one, so this family does not refute a gap-weighted or global
polylogarithmic upper on unweighted Y.

## Precise remaining gate

Equation (T3) isolates a usable potential interface, but (T4) shows the
required payer is the full signed cross-band torque, including old
same-band inversion transport. A first-entry ledger alone is inadequate
for an increasing physical-span potential. Turning (T3) into a bound on
unweighted sum Y also requires handling decreases in the current target
gap: dividing by the current gap introduces a positive rescaling term
when a residual Psi survives to a smaller stage. Explicitly, let P_j be
Psi after pass j, let D_j be the sum of the signed cross-band increments
(T4) in that pass, and let q_j be its target gap. Then

\[
\sum_{\text{same-band swaps }s}(a_s-b_s)
=\sum_j\frac{D_j}{q_j}
 +\sum_{j<k}P_j\left(\frac1{q_{j+1}}-\frac1{q_j}\right)
 -\frac{P_k}{q_k}.
\tag{T6}
\]

The unweighted sum Y is at most the left side. Formula (T6) follows by
dividing each pass's (T3) balance by q_j and summing; the initial potential
is zero. In a descending schedule its middle sum is nonnegative, and its
last term vanishes for final complete sorting. Dropping the middle sum
would undercount a surviving disorder inventory as physical scales shrink.

No nontrivial polylogarithmic bound relating sum Y to B+sum(Gamma+X) is
proved here. The general Pratt matching/pass bound remains O(B log^2 B),
which gives a trivial O(log^2 B) ratio because sum Gamma=B-1. The new
result is the exact transport identity and a canonical counterexample to
the birth-only span payment, not an improvement of that total bound.

`verify_agent_sameband_span_transport_61.py` checks (T2), (T4), and (T5)
on 10,214 inverted swaps from every permutation of up to five ranks and
every partition into contiguous rank bands. It separately replays the
canonical B=32 Pratt counter and the scaled examples G=2,3,4. All exact
integer checks pass. The unbounded scaling claim is established by the
residue-class trajectory conjugacy, not by those finite examples.
