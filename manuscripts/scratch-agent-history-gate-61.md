# History terminal gate: sharp weighted-hole bounds and its exact scope

Date: 2026-10-10. Independent agent scratch. No edits to shared laboratory.

This note assumes standard linear gapped insertion, complete passes, and
history recorded from empty history using every actual key comparison.
Section 115 proves

    sup_input Psi_Q = W_D(S),
    S=<Q>,
    W_D(S)=sum_{1<=d<D,d notin S}(D-d).

The purpose here is to quantify that static gate precisely and distinguish
terminal arithmetic from the cost of reaching the terminal image.

## 1. Optimal universal constants and stronger finite bounds

Let `H=[1,D)\S`, `g=|H|`, `A_1=sum_{h in H}h`. If `g>0`, put
`f=max H`. These are initially **truncated** quantities: no assumption of
gcd one, finite global genus, or cutoff beyond the conductor is made.

### Theorem 1 (sharp weighted-hole/genus bounds)

For every additive submonoid `S` of the nonnegative integers,

    max{Dg/2, Dg-g^2} <= W_D(S)
                          <= Dg-g(g+1)/2.             (1)

In particular

    (D/2)g <= W_D(S) <= Dg.                           (2)

Both universal constants `1/2` and `1` in (2) are optimal. When `D>=2g`,
the lower bound `Dg-g^2` in (1) is the exact minimum for fixed `D,g`;
the upper bound in (1) is also attained for every admissible `D,g`.

#### Proof of the upper bound

The `g` distinct positive holes have sum at least `g(g+1)/2`, and
`W_D=Dg-A_1`. Equality is attained by the ordinary semigroup

    S={0} union [g+1,infinity),

whose holes are `1,...,g`. This includes `g=D-1`.

#### Proof of `W_D>=Dg-g^2`

List holes `h_1<...<h_g`. For any hole `h_i`, every distinct complement
pair `{r,h_i-r}` with `1<=r<h_i-r` contains a hole, since otherwise
additivity would put `h_i` in `S`. If `h_i` is even, its middle value
`h_i/2` is a hole as well. Including `h_i` itself gives

    i=H(h_i) >= ceil((h_i+1)/2),
    h_i <= 2i-1.

Consequently `A_1<=sum_i(2i-1)=g^2`.
For `D>=2g`, the numerical semigroup `<2,2g+1>` has precisely the holes
`1,3,...,2g-1`, so equality is attained.

#### Proof of `W_D>=Dg/2`

If there are no positive nongaps below `D`, then `g=D-1` and the result
is equality. Otherwise let `m` be the least positive element of `S`
(the multiplicity), so `m<D`. Partition the positive nongaps below `D`
by residues modulo `m`. Each populated residue class is an arithmetic
tail: from its least positive nongap `w_r`, adding `m` yields every
subsequent entry in that residue class below `D`.

Its first entry is at least `m`, and its last entry is at least `D-m`.
Thus the average of that tail is at least `D/2`. Summing over populated
classes gives

    sum_{d in S intersect [1,D)} d
       >= (D/2) |S intersect [1,D)|.

Subtract from `sum_{d=1}^{D-1}d=D(D-1)/2` to obtain `A_1<=Dg/2`.
Then `W_D=Dg-A_1>=Dg/2`.

For even `D=2g`, `<2,D+1>` realizes `W_D=Dg/2`; the same constant is
attained by truncated pure-multiple semigroups when the multiplicity
 divides `D`. For the upper constant in (2), keep any fixed positive
`g` and let `D` tend to infinity in the ordinary-semigroup example.
Then `W_D/(Dg)=1-(g+1)/(2D)` tends to one. QED.

### Corollary 1.1 (sharp universal Frobenius comparison)

For `g>0`,

    f <= 2g-1,
    D(f+1)/4 <= W_D(S) <= Df-f(f+1)/2 < Df.            (3)

The upper bound follows because all holes lie in `[1,f]`, so including
all of `[1,f]` only increases the nonnegative weighted sum. It is attained
by the ordinary semigroup with multiplicity `f+1`.

The constants `1/4` and `1` in the simpler comparison

    Df/4 <= W_D(S) <= Df

are optimal. For `S=<2,D+1>` and even `D`, `f=D-1` and
`W_D/(Df)=D/[4(D-1)]` tends to `1/4`. For the ordinary semigroup and
`D/f` tending to infinity, that ratio tends to one.

This does not assert the displayed lower bound is the optimal exact
function of the two finite parameters `D,f`; it gives optimal universal
multiplicative constants and the exact fixed-`D,g` lower in the deep
regime `D>=2g`.

### Corollary 1.2 (near-linear inventory is almost exactly `Dg`)

If `W_D(S)<=K D L`, `L=ceil(log_2 D)`, and `K` is fixed, then

    g<=2K L,
    f<=4K L-1.

For sufficiently large `D` (depending on `K`), `D>=4g`. Every integer
in `[f+1,2f+1]` is then a nongap. Addition by `f+1`, followed by
induction, proves that **all** integers at least `f+1` are in `S`.
Thus the global genus equals this truncated `g`, the global conductor
is `f+1<=2g`, and the gcd is one.

Furthermore (1) now gives the uniform asymptotic relation

    Dg-g^2 <= W_D(S) <= Dg-g(g+1)/2,
    W_D(S)=Dg(1+O_K(L/D)).                            (4)

Inverting the first inequality on `g<=D/2` gives the refinement

    g <= (D-sqrt(D^2-4W_D(S)))/2
       = W_D(S)/D + O_K(L^2/D).

So the near-linear gate is exactly a small **global** genus gate, not
just a factor-two truncated certificate.

## 2. The joint functional has no softer asymptotic terminal condition

Let `M_Q^*=max_input M_Q(input)`. By section 115 and nonnegativity,

    max{M_Q^*,W_D(S)} <= J_D(Q) <= M_Q^*+W_D(S).        (5)

The left inventory inequality uses the sorted input; that input has
prefix moves zero. The upper inequality is valid although potentially
very loose for exact finite optimization.

Consequently, for a family with `|Q|=O(L)`,

    J_D(Q)=O(DL)

is equivalent, at the level of big-O existence, to the simultaneous
conditions

    M_Q^*=O(DL),
    global genus(<Q>)=O(L).                           (6)

A joint cycle dual may certify (6) more effectively and improve constants
by retaining cost/history correlation. Equation (5) shows that the
joint functional does not relax the asymptotic static terminal condition.
The appended gap-1 comparisons are bounded by
`J_D(Q)+D(|Q|+1)` as in section 115.

None of this identifies `sup future moves` with `W_D`. The sorted input
maximizes the latter inventory but has zero future moves.

## 3. Minimum terminal gap versus large early gaps

Suppose `m=min Q`, `m>=2`. All `1,...,m-1` are mandatory holes, so

    W_D(S) >= (m-1)(D-m/2).                           (7)

If `W_D<=KDL`, this first implies `m<=2KL+1` and, using that small bound
back in (7), refines to

    m-1 <= KL(1+O_K(L/D)).

Thus the history terminal requires a minimum gap at most `O(L)`.
The relaxed footrule entry gate of section 108 only forces a minimum gap
at most `O(L^2/(log L)^2)` by its fixed block-reversal witness.
These are different **same-checkpoint** pressures.

However, small final multiplicity says nothing about where the prefix
may start. The reverse-input first-pass gate still requires

    h_1 >= D/(2KL+1)

if the total prefix moves are at most `KDL`. A cheap construction must
therefore connect a high first scale to the small terminal scale; it
cannot simply start with the local generators.

### Lemma 3.1 (all indispensable terminal generators are local)

If the global genus is `g` and the multiplicity is `m`, then the entire
terminal semigroup is generated by

    Q_local=Q intersect [m,2g+m-1].

Proof: every Apéry representative modulo `m` is at most `f+m<=2g+m-1`.
Its representation by generators from `Q` uses only generators at most
that representative. Hence every Apéry representative is in
`<Q_local>`, and `m` itself is local. Every semigroup element equals
an Apéry representative plus a nonnegative multiple of `m`. QED.

Large early gaps can therefore be redundant in the **terminal image**
while being important to the **actual cost** of reaching that image.
Deleting such passes preserves the eventual common fixed image, but need
not preserve routing, moves, or the ability to pay a later connector.
This is the relevant distinction between sparse early gaps and the final
minimum multiplicity.

## 4. What local-generator counting does and does not exclude

### Lemma 4.1 (quantitative Apéry local count)

Let the global genus be `g`, multiplicity `m>=2`, and write Apéry
representatives `w_a=m n_a+a`, `0<=a<m`. Then `sum_a n_a=g`.
Let

    s=|Q intersect [m,2g+m-1]|,
    r=floor(2g/m).

At least `m/2` residues satisfy `n_a<=2g/m`. Their Apéry representatives
are below `2g+m`, and any representation uses at most `n_a<=r`
generators, each from the local set. Counting multisets of up to `r`
generators therefore gives

    binom(s+r,r) >= m/2.                              (8)

For `g<=K L` and `m=Theta(L/log L)`, this implies
`s=Omega(log L)` (with constants depending on `K` and the fixed
multiplicity-ratio bounds); section 100's binary-digit block matches that order.
For `m=Theta(L)`, `r=O_K(1)` and (8) gives a power of `L` local degree,
with exponent depending on `g/m`. At the extreme `g=m-1`, `r=1`, so
`s>=m/2-1`. The exact ordinary semigroup has all `m` generators in
`[m,2m-1]`.

These are affordable within a total `O(L)` pass budget. In particular,
when `m` is a fixed constant, this condition only demands a fixed local
generating set. One must not infer an `Omega(log L)` local count without
an appropriate lower bound on the terminal multiplicity.

Report 75 gives the same basic limitation: since `F_D^*<=Dg`, a genus
`O(L)` terminal at `m=Theta(L)` has `A=g/m=O(1)` and forces growing
local band width. It says nothing requiring softness at intermediate
scales. Section 112's superlogarithmic flag count cannot be invoked from
one terminal genus certificate alone.

### An explicit arithmetic-feasible but costly family

Set `m=floor(L/10)>=2`. Execute all legal Hibbard gaps `2^j-1>=2m`,
strictly decreasing, followed by the dense local block

    2m-1,2m-2,...,m.

This has `O(L)` passes, first gap at least `D/2-1`, bounded adjacent
ratios, and gcd one already after its first two large Hibbard gaps.
Its terminal semigroup is exactly the ordinary semigroup with multiplicity
`m`: the dense block generates all integers at least `m`, and the earlier
gaps already belong to that semigroup. Thus genus is exactly `m-1` and
`W_D=(m-1)(D-m/2)=O(DL)`.

Thus all terminal genus/count conditions and the elementary high-scale,
ratio, and gcd-drop necessary gates are simultaneously consistent.
Nevertheless this **particular** family is already expensive: its
Hibbard target near `sqrt D` occurs before the dense local block and
has the same earlier pure-Hibbard prefix as section 97. That section's
same-input Green witness proves `Omega(D^(3/2))` actual moves there.
The failure is an intermediate actual-cost obstruction, not a terminal
local-generator-count contradiction.

## 5. Same-checkpoint strictness versus finishing equivalence

Small history inventory implies the stronger footrule bound

    F_D^*<=Dg=O(DL),

and hence implies section 108's relaxed radius. The converse at the
**same checkpoint** is false even with few passes, independently of
any cost claim. Here is an explicit separating family.

Let `R_*=L^2/(log(L+2))^2`. Take maximal `t>=1` with `t 2^t<=R_*`,
put `m=2^t`, and execute just the binary-digit block `Q_m`.
Then `|Q_m|=t+1=Theta(log L)=O(L)`.

### Lemma 5.1 (exact digit-block genus and first hole moment)

For `Q_m={m} union {m+2^j:0<=j<t}`,

    w_a=popcount(a)m+a,
    g=tm/2,
    f=tm-1,
    A_1=m^2(t^2+t+2)/8-m(t+1)/4.                     (9)

Proof: if a representation uses `N` generators and their offset sum is
`a+k m`, the minimum number of offset coins from powers up to `m/2`
is `popcount(a)+2k`. Hence `N>=popcount(a)+2k`, and its value is
`(N+k)m+a>=popcount(a)m+a`. Binary expansion realizes equality with
`k=0`, proving the Apéry formula. Summing popcounts gives the genus;
the maximum Apéry representative is at `a=m-1`, giving the Frobenius
number. The holes in residue `a` are
`a,a+m,...,a+(popcount(a)-1)m`. Sum these arithmetic progressions,
using

    sum_a popcount(a)*a = m(t+1)(m-1)/4,
    sum_a popcount(a)(popcount(a)-1) = m t(t-1)/4,

to obtain the last identity. QED.

Consequently `g=Theta(R_*)`, `F_D^*<=Dg<=DR_*/2`, but
`W_D=Theta(DR_*)=omega(DL)`. This separates the relaxed footrule
certificate from the uniform history certificate at that checkpoint.
It is not a cheap anchor: its first gap is only `3m/2`, and the reverse
input already needs `Omega(D^2/m)` moves, far above `DL`.

On the other hand, the already proved section 108 finisher means the
history gate is **not a stricter existence obligation** once adding a
cheap finishing block is permitted. Suppose a legal early prefix has

    |Q_early|=O(L),
    M_early^*=O(DL),
    F_entry<=K D L m_0/[2(t_0+1)],

with section 108's `t_0 2^(t_0)<=L`, `m_0=2^(t_0)` and last early
gap above `3m_0/2`. Append that section's `Q_(m_0)` block. Its moves
are at most `KDL`, its genus at most `L/2`, and hence its maximum
history inventory at most `DL/2`. Equation (5) now gives

    J_D(Q_early || Q_(m_0))=O(DL).

The total pass count is still `O(L)` and its last gap `m_0>=2` permits
appending final gap 1. Therefore any successful relaxed-entry early
anchor automatically yields a successful joint-history terminal slightly
later. A terminal-generator-count proof ruling out all such histories
would also rule out that relaxed-anchor route; the counts established
above do not do so.

## 6. Verification and unresolved scope

Independent exhaustive checks through `D=14`, covering 16,382 gap-set
semigroups, confirm all inequalities in (1) and (3). Independent finite
checks for `t=1,...,8` (`m=2,...,256`) confirm all
three exact digit invariants in (9), including the first hole moment.
The identities are proved above; the checks only diagnose arithmetic.

The requested general impossibility of an `O(L)` prefix with
`J_D(Q)=O(DL)` has not been proved. Static genus and local-generator
counts alone are compatible with the pass budget. The unclosed issue
remains actual intermediate cost: large early constraints must make the
small local connectors cheap on the same inputs. No argument here turns
terminal semigroup redundancy into safe deletion of those early passes,
or converts one terminal certificate into a forbidden middle-scale flag.


