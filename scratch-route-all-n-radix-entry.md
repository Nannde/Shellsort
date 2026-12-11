# Radix skip gaps: exact small-conductor target and actual ray reduction

2026-10-17. Forward research, unregistered. This note does not assert a
cheap acquisition word. Its target must be acquired by actual insertion
passes from the genuinely held entry `<q,q+1>` before it can be used.
No comparison or move breakthrough is claimed merely from this target.

Let `Q>=2`, `m>=1`, `q=Q^m`, and, for `0<=j<m`, put

```
S_j = <q, q+1, q+Q, ..., q+Q^j>.
```

## Exact Apéry set and conductor

Write an integer residue `0<=r<q` in the form

```
r = b_j Q^j + sum_(i<j) b_i Q^i,
0<=b_j<Q^(m-j),  0<=b_i<Q.
```

Then the exact minimum of `S_j` in that residue is

```
w_r = r + q*(b_j + sum_(i<j)b_i).                 (1)
```

One proof is a nonnegative carry reduction. In descending generator order
`q, q+Q^j, q+Q^(j-1),...,q+1`, the first radix is `Q^(m-j)` and every
remaining radix is Q. The carries are

```
Q^(m-j)*(q+Q^j) = (Q^(m-j)+1)*q,
Q*(q+Q^i) = (Q-1)*q + (q+Q^(i+1)), i<j.
```

Every carry adds a nonnegative q coefficient. Reducing any expression
therefore gives a unique box value plus a nonnegative multiple of q.
The box residues are precisely the usual radix expansions of r; this
proves both minimality and uniqueness in (1), rather than assuming them
from gcd data alone. Consequently

```
c(S_j) = q*[Q^(m-j)-1+j(Q-1)],
genus(S_j) = c(S_j)/2.                            (2)
```

For the full skip set this simplifies exactly to

```
c(S_(m-1)) = m(Q-1)q.                            (3)
```

Thus just m-1 additional gaps, all in `[q+Q,q+q/Q]`, give conductor
`O_m(q^(1+1/m))`. For fixed m>=3 its exponent is below sqrt(2). Taking
`Q=2^t` gives a computable bounded-ratio subsequence `q=2^(mt)` accepted
by the all-N moves compression bootstrap. The initial orders q and q+1
are still a genuine entry obligation, and none of (1)--(3) prices the
new gap passes.

The exact shared binary moment support follows from the already proved
telescopic variance theorem. It is

```
G(S_j) = ((Q^(2(m-j))-1)*(q+Q^j)^2
           +(Q^2-1)*sum_(i<j)(q+Q^i)^2 -(q^2-1))/24.  (4)
```

For the full skip set this is `Theta(m Q^2 q^2)` for fixed or growing m
with Q>=2. The conductor-square bound would be larger by a factor of
order m. This is a binary-cut support; it is not an ordinary W bound.

## Divisor rays really are retained chain entries

Here is a useful exact reduction for acquiring a target gap. If a,b are
coprime and `g|ab`, write `d_a=gcd(a,g)`, `d_b=gcd(b,g)`. Then
`d_a*d_b=g`, and

```
{k>=0 : k*g in <a,b>} = <a/d_a, b/d_b>.           (5)
```

Indeed a representation `kg=xa+yb`, reduced modulo d_a and d_b, forces
`d_a|y` and `d_b|x`. Divide by g to obtain the right side. The reverse
implication follows by multiplication. This proves exact ray membership,
not just two convenient held parents.

If the actual array holds a,b, every g residue chain consequently holds
the two normalized parents on the right of (5). Any actual fixed merger
word for these chain parents lifts by multiplying its gaps by g. Its
whole cost is summed over the real g chains, so a bound uniform in chain
length gives the same per-key fee on the original N. A final chain sort
really acquires g and retains every earlier order. Comparisons and scans
of the lifted passes remain payable; they do not disappear in this
reduction.

For example, if m is odd, the largest radix skip gap is

```
g=q+q/Q=Q^(m-1)(Q+1),
R=(Q^m+1)/(Q+1),
{k : kg in <q,q+1>} = <Q,R>.                      (6)
```

This is a very asymmetric actual merger when m grows. It connects the
strong-entry target directly to the unresolved uniform-leading-constant
asymmetric merger problem, rather than granting the target for free.

More generally, if `q=Q^m`, `q+1=product f_i(Q)`, and `F` is any product
of those coprime-to-Q factors, a mixed divisor
`g=Q^(m-D)*F`, where D is its polynomial degree, has the exact ray parents
`<Q^D,(q+1)/F>`. The earlier cyclotomic factor-chain target is a special
case. Completing each such ray independently at the usual quadratic
logarithmic price does not yet improve the global order. The useful
remaining obligation is a shared actual acquisition budget or a stronger
asymmetric merger, with the lifted comparisons/scans separately paid.

## Verification scope

The companion verifier independently checks carry boxes against a
shortest-path coin Apéry computation, conductor/genus/moment identities,
divisor-ray membership for every divisor of many coprime products, and
the odd-m actual ray identity. It writes only the new route-owned audit.
These checks corroborate the arithmetic proofs; no finite sample is
extrapolated into an acquisition cost theorem.
