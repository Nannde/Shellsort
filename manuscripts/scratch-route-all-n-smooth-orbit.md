# Exact common binary orbit for a complete descending smooth tail

This is a mathematical scratch result, not a registered statement and not a
solution of the unrestricted worst ordinary-comparison asymptotic problem.
All swaps counted here are actual ordinary successful insertion exchanges.
The starting semigroup order is a paid entry requirement.

Fix coprime integers `2 <= p < r`. Write `T={p^a r^b:a,b>=0}` and
`S_h=<g in T:g>=h>`. Put

```
delta=(p-1)(r-1)/2,
gamma=(p^2-1)(r^2-1)/24,
L(h)=sum_{g in T,g<h} g,
Q(h)=sum_{g in T,g<h} g^2.
```

Both delta and gamma are integers. The exact identities are

```
conductor(S_h) = 2 delta L(h),
max intrinsic binary moment on Fix(S_h) = gamma Q(h).
```

For every `N >= conductor(S_h)`, the word consisting of all `g in T,g<h`
in descending numeric order has the following exact conditional binary
worst cost on `Fix(S_h)`:

```
max W_binary = gamma L(h).
```

There is one actual binary starting array attaining **every** per-pass
upper bound `W_g <= gamma g`, and every intermediate exact moment bound,
on this entire word. Thus these maxima do not require different inputs.

## Exact telescoping identities

Let `B` be the first integer with `r^B>=h`; let `a_b` be least nonnegative
with `p^a_b r^b>=h`. Because `r>p`, the sequence `a_b` strictly decreases
until zero. Set `g_b=p^a_b r^b`, `q=g_0`, and
`e_b=p^(a_(b-1)-a_b)` for `1<=b<=B`. The genuine nonnegative carry is
`e_b g_b = r g_(b-1)`. Successive gcds are `p^a_b`; these carries give the
canonical Apéry digit box `sum d_b g_b`, `0<=d_b<e_b`, modulo q.

For either `t=1` or `t=2`, direct summation of finite geometric series gives

```
sum_b (e_b^t-1)g_b^t - (q^t-1)
 = (p^t-1)(r^t-1) sum_{g in T,g<h} g^t.                 (1)
```

Indeed, shift the first sum using `e_b g_b=r g_(b-1)`. Its left side becomes
`(r^t-1) sum_(b=0)^(B-1) p^(t a_b) r^(tb) -r^(tB)+1`.
The missing-monomial sum on the right has row b equal to
`r^(tb)(p^(t a_b)-1)/(p^t-1)`, giving the same expression.

The conductor is `sum(e_b-1)g_b-q+1`. The exact telescopic moment theorem
in `scratch-route-all-n-telescopic-moment.md` gives
`[sum(e_b^2-1)g_b^2-(q^2-1)]/24`. Substituting (1) proves both identities.
The moment theorem includes all held binary states, not only the Apéry
attainer. Its elementary two-generator special case says a finite binary
chain held at distances p and r has at most gamma ordinary adjacent
inversions. Consequently any actual g-pass whose input holds pg and rg
has at most gamma inversions on each of its at most g residue chains:
`W_g<=gamma g`. Prior larger smooth gaps supply these orders, including
the initial genuinely held `S_h` and vacuous gaps.

## One orbit attains all passes

For a numerical semigroup S, let `H(S)` be its finite set of holes. Use LOW
at positions in `H(S_h)`, HIGH at all other positions up to N. This is
`S_h`-held: a HIGH at x means x is in S, so x+s is also HIGH for s in S.
Every hole lies below its conductor, so `N>=conductor(S_h)` contains the
whole source. This binary input can also be embedded as one numeric cut
of an ordinary distinct-key input by increasing assignment inside each
color.

Consider a gap g in the descending list. Just before adjoining g, write
`S_old=<smooth gaps > g>` and `S_new=<smooth gaps >=g>`. For each residue
s modulo g let m_s be the least member of S_new in that residue. It
already belongs to S_old: a representation using a positive g summand
would contradict minimality. Since pg and rg belong to S_old,

```
m_s + g <p,r>  is contained in S_old.                  (2)
```

Therefore that residue can contain at most delta elements of
`S_new \ S_old`. Formula (1), and the symmetric-semigroup identity
`genus=conductor/2` from the digit box, give

```
genus(S_old)-genus(S_new) = delta g.
```

The upper bound from (2) is delta in each of g residues. Equality in the
sum forces equality separately in every residue. Hence exactly

```
S_old intersect (s+g Z) = m_s + g <p,r>.               (3)
```

On that g-chain the binary hole input is a LOW prefix, followed by a copy
of the hole pattern of `<p,r>`, followed by HIGHs. The copied pattern has
delta LOWs and adjacent inversion count gamma. Its insertion sort costs
exactly gamma. On all g chains the g-pass thus costs gamma g. After the
pass its LOW set is

```
[0,delta g) union (delta g + H(S_new)).                (4)
```

Translations and an already sorted LOW prefix preserve this argument for
every subsequent gap, even when their lengths are not divisible by the
next gap. Inductively, after all already processed gaps A, the actual LOW
set is `[0,t) union (t+H(S_current))`, where
`t=delta sum_(g in A)g`. It has enough finite array room: every listed LOW
was already a source LOW and passes move LOWs left. This proves the common
orbit and the exact total `gamma L(h)`. The last semigroup is all
nonnegative integers, so the final array is sorted.

For p=2,r=3, delta=gamma=1. At the natural source length
`N=conductor(S_h)=2L(h)`, the entire binary tail costs exactly N/2. Its
initial binary moment is Q(h), which is asymptotic to
`h^2 log h/(2 log2 log3)`, while `N` is asymptotic to
`2h log h/(log2 log3)`. This identifies a real common orbit; it does not
say that arbitrary binary input at this length has only N/2 moves under a
full Pratt word, because its entry need not hold S_h.

## Scope for the main problem

The exact conditional minimax cost is a complete growing tail theorem.
It removes a possible ambiguity about summing independent binary stage
maxima. It does not pay for acquisition of S_h. Nor can its one-cut move
bound be substituted for ordinary distinct-key W: swaps inside a color
remain and can be generated by earlier cross-color swaps. Summing cuts
charges rank span, which was already bounded in the earlier moment note.
The open step is to control these regenerated within-color inversions, or
to use a different global fixed order that makes their budget contract.

The independent verifier uses coin-DP semigroups, literal binary passes,
and exhaustive small held binary states. Its finite checks validate the
formulas and implementation; the proof above is uniform in h,p,r,N.
