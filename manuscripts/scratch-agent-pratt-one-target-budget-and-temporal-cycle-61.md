# One-target protected budgets and a temporal rank-cycle obstruction

2026-10-10. Independent analytic scratch; shared manuscript unchanged.
This concerns actual protected restricted-pass costs, not comparison
overhead. It does not assert a constant-fraction realization of the
matching static eligible inventory.

Comparators below are oriented by increasing endpoint coordinate u.
In the reflected physical coordinate i=B-1-u, reverse the internal
ranks as well; this gives the same swap counts and compatibility
statements for the physical protected-band execution.

## A single selected target per birth band has exactly linear scale

For each truncated full-Pratt band K_h=A_h intersect [1,B), write

\[
 T_h(q;B)=\sum_{r\bmod q}\left\lfloor
              |K_h\cap(r+q\mathbb Z)|/2\right\rfloor,
 \qquad
 Z_B=\sum_h\max_{q>h,\ q\text{ Pratt}}T_h(q;B).      \tag{1}
\]

The maximum is zero if no eligible target exists. Every target is
bounded by |K_h|/2. Since bands partition the B-1 nonzero endpoints,

\[
 Z_B\le(B-1)/2.                                    \tag{2}
\]

This upper has the matching lower:

\[
 \boxed{Z_B=\Theta(B).}                             \tag{3}
\]

To prove it, first consider a complete birth band A_h, h>1. Choose
p in {2,3} dividing h, and let r be the least power of the other
prime strictly greater than h. The exact affine recursion is

\[
 A_h=\bigsqcup_{t=0}^{p-1}(tr+pA_{h/p}).
\]

Split A_{h/p} into its chains modulo r. Each nonempty chain is an
interval of length ell. Its p translated/scaled copies interleave
to form one r-chain interval of length p ell, and multiplication
by p permutes residues modulo r. Therefore

\[
 T_h(r)=\sum_{\text{lower runs}}\lfloor p\ell/2\rfloor
 \ge\begin{cases}h/2,&p=2,\\h/3,&p=3.\end{cases}   \tag{4}
\]

For p=2 equality holds. This estimate does not require long runs
or an entropy bound.

Now let t=log_2 B, X=B/[2(1+4t)], and select the distinct smooth
births

\[
 h_a=2^a3^{\lfloor\log_3(X/2^a)\rfloor},
 \qquad 0\le a\le\lfloor\log_2X\rfloor.
\]

They lie in (X/3,X], there are Theta(log B) of them, and the complete
band bound max A_h<=h[1+4log_2 h] puts every selected band below B/2.
For large B, each selected h>1; its chosen r<=3h<=3X is legal below
B. Thus (4) can be used in the truncated inventory without losing
any endpoint, and

\[
 Z_B\ge\tfrac13\sum_a h_a
       \ge cX\log B\ge c'B.                       \tag{5}
\]

Together with the prefix-compatible selected-stage DAG theorem,
this constructs one global birth-compatible input paying a protected
Omega(B) budget. It proves that any architecture selecting only one
target per band has a linear ceiling and cannot by itself attain
E_B=Theta(B log B loglog B).

## Static multi-target DAGs must be replaced by token-lineage orders

For a fixed finite comparator schedule, a complete proposed swap/no-swap
transcript has an exact feasibility criterion. Start with distinct
symbolic tokens at the input wires. At each comparator:

* a proposed swap imposes that the current left token has larger rank
  than the current right token, then exchanges their symbolic wires;
* a proposed no-swap imposes the opposite strict rank order, and
  leaves the symbolic wires unchanged.

The transcript is realizable by distinct input ranks if and only if
the resulting directed strict-order graph on the original tokens is
acyclic. Necessity is immediate. For sufficiency, assign ranks in a
topological order; induction through the comparator schedule realizes
every proposed outcome. This accounts for token transport explicitly.

Pratt protected passes can be represented by their adjacent-chain
comparators: completed parent orders force their actual inversion
sets to be matchings, so the appropriate pass equals these sequential
compare-exchanges. A full transcript may be checked by the criterion
above. A set of desired positive-cost events with unspecified other
outcomes is feasible only if some completion gives an acyclic graph.
The criterion itself is exact, but is not presented as an efficient
optimizer or an asymptotic lower theorem.

For a single target preceded by a no-op prefix, token identities
never move before the target; the earlier selected-stage geometric
DAG argument applies directly. With multiple targets, reversing
static physical edges is insufficient: later inequalities concern
the tokens delivered by earlier swaps. The following actual band
illustrates the distinction without probabilistic assumptions.

## An exact temporal cycle in the complete h=8 band

Label its positions and input tokens by

\[
 (A,B,C,D,E,F,G,H)=(8,17,20,26,29,35,38,47).
\]

The nontrivial eligible passes are 27,18,12,9. Their selected-pass
matching ceilings are 2,4,4,4, respectively. If the first three
passes attain their ceilings, all their comparisons swap, and the
wire token states are exactly

\[
\begin{aligned}
 \text{after }27 &: (F,B,H,D,E,A,G,C),\\
 \text{after }18 &: (D,A,G,F,C,B,H,E),\\
 \text{after }12 &: (G,C,D,H,A,E,F,B).
\end{aligned}                                     \tag{6}
\]

The first pass imposed C>H and A>F; the 18-pass imposed E>C and
B>A. Hence

\[
 E>C>H,\qquad B>A>F.                               \tag{7}
\]

At the last pass the two physical 9-chains carry

\[
 (G,C,H,E),\qquad(D,A,F,B).                         \tag{8}
\]

Their last adjacent edges cannot invert, since H<E and F<B by (7).
Each chain's inversions form a matching, so without its last edge
a length-four chain can contain at most one inversion. Thus the
last pass costs at most two, and

\[
 \boxed{W_{27}=2,\ W_{18}=4,\ W_{12}=4
       \quad\Longrightarrow\quad W_9\le2.}         \tag{9}
\]

In particular all four stage ceilings, total 14, cannot be attained
on one input. The would-be final right-end swap in the first chain
would impose H>E, giving the lineage cycle C>H>E>C. The second
would impose F>B, giving A>F>B>A. These are two independent explicit
token-order obstructions.

The input token ranks (5,7,2,3,6,4,0,1) attains costs (2,4,4,2),
so the conditional upper in (9) is exact. Exact enumeration also
finds total maximum 12; the analytic claim established here is (9)
and the strict failure of simultaneous stage ceilings, not an
enumeration-based asymptotic optimizer result.

Scaling all positions and the four gaps by any smooth d gives the
same obstruction on the isolated sparse set d A_8 with word
(27d,18d,12d,9d). This supplies an infinite family of identical
temporal circuits. It must not be advertised as a full large-band
Pratt counterfamily: d A_8 is only a subset of A_{8d}, and additional
Pratt gaps may move external tokens into those wires. Such moves
invalidate the fixed lineage trace unless autonomy is separately
proved. No autonomy of that homothetic subset is assumed here.

There is a precise conditional version inside the actual infinite
family of complete bands A_{8d}. Exact birth scaling gives
A_{8d} intersect d Z=d A_8. Suppose a proposed valuation-sector
construction forces every comparator incident to d A_8 with gap
not divisible by d to be a no-op until birth. Comparators with gap
divisible by d preserve this subset; among its eligible gaps only
27d,18d,12d,9d have nontrivial chains. Its token trajectory is then
exactly the isolated four-pass trajectory, even if outside tokens
sort among themselves. Therefore (9) holds within that sector for
every smooth d. In particular freezing all cross-sector traffic
cannot make these four individually attainable sector ceilings
simultaneously payable. Any scheme that circumvents this local
obstruction must allow cross-sector token traffic or sacrifice some
earlier target events. This is a conditional infinite obstruction,
not an unconditional upper on all inputs of A_{8d}.

## Verification and remaining aggregate question

The companion verifier checks the full-band one-target lower (4),
the shell selection and complete-band cutoff, the forced token trace,
and the conditional implication (9) on all 8! internal inputs.
The proofs of (3), (4), and (9) are analytic.

The unresolved issue is a multiscale construction with many target
events per band whose transported-token order graphs remain acyclic,
or a quantitative upper showing that temporal obstructions remove
an unbounded fraction of E_B. This note establishes a linear ceiling
for the one-target architecture and an explicit obstruction to
simply adding individually attainable stage maxima. It proves
neither protected Theta(E_B) attainability nor protected o(E_B).

Verification passed 26 complete-band one-target checks, four cutoff
shells, and all 40,320 h=8 inputs. Fourteen inputs attain the first
three ceilings; each has last cost at most two. The displayed witness
attains (2,4,4,2). There are 12 balanced display-math delimiter pairs.
