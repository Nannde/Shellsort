# Red-team audit of same-orientation union pricing and an actual two-sided counterexample

2026-10-10. Independent scratch. Main text unchanged. The source formula in
`scratch-agent-sameorientation-crossarcs-61.md` is correct. Its history
orientation restriction is essential.

## One-sided caps and endpoint boundaries

For the naturally alternating physical lists with lengths a=b or a=b+1,
and only additional arcs `A_p<B_q`, define

`U_i=min({q:an added arc A_p<B_q has p>=i} union {b})`.

Internal A order propagates an arc backward in A; internal B order propagates
it forward in B. Since no B-to-A arcs occur, every additional history
relation is precisely in the union of these rectangles. Thus nondecreasing
integer counts `x_i=#B before A_i` are compatible exactly when `0<=x_i<=U_i`.
The caps are nondecreasing. Both all-zero and all-U are feasible. The exact
physical inversion contribution for A_i is `|x_i-i|` because its physical
and rank predecessor B sets are prefixes of sizes i and x_i.

For equal lists a=b=m, the decisive diagonal barrier is the *weak* form
`x_t<=t`. It implies the arc `A_t<B_t` (at most t B tokens precede A_t).
The verified one-cross-arc theorem upper is

`max{A*,B*-(t+1)(m-t)}`,

where `A*=m(m-1)/2`, `B*=A*+m`. Since
`(t+1)(m-t)=m+t(m-t-1)>=m`, the candidate's inversions are at most A*.
This includes t=0 and t=m-1, both equality cases, and m=1.

Therefore any value exceeding A* is obtained only when all `x_i>=i+1`.
On that region the objective `sum(x_i-i)` is coordinatewise increasing
and dominated by U. It proves exactly

`K=max{A*,Inv(U)}=max{A*,B*-F}`,

where `F=sum_i(b-U_i)` is the **union** forced rectangle area. If U meets
the diagonal barrier, monotonicity gives
`F>=(t+1)(m-t)>=m`, so the area expression and endpoint expression agree
even though `Inv(U)` itself need not equal `B*-F` there.

For a=b+1 the unrestricted endpoints already tie, and all-A first remains
feasible, so K=A*=B*. This handles b=0 as well. No hidden multiple-arc
cycle condition arises for this one-direction history. The single-cross-
arc theorem is an independently proven ingredient, not an empirical
assumption in this audit.

## Actual bidirectional corridor disproves endpoint extension

Run the actual standard insertion prefix `(3,2)` on D=8 input ranks

`(0,1,3,6,2,5,7,4)`.

The current token word is

`pi=(0,1,4,7,2,5,6,3)`,

with current values `(0,1,2,4,3,5,7,6)`. Next take gap h=1. The even and odd
lists are

`A=(0,4,2,6)`, `B=(1,7,5,3)`.

The real comparison-history closure, recorded as predecessor bitsets by
token, is

`(0,0,19,183,3,151,191,19)`.

Both list orders are forced by the completed gap 2. Additional relations
have both orientations. They give the exact monotone corridor

`L=(0,1,1,4)`, `U=(1,1,2,4)`.

Forward propagation of all B-to-A lower bounds and backward propagation
of all A-to-B upper bounds recovers every cross-history constraint. The
four compatible count vectors are exactly:

| x | inversions |
|---|---:|
| (0,1,1,4)=L | 2 |
| (0,1,2,4) | 1 |
| (1,1,1,4) | 3 |
| (1,1,2,4)=U | 2 |

Thus `max(Inv(L),Inv(U))=2` while the actual exact value is 3. This is a
real reachable empty-initial-knowledge history, not merely an abstract
acyclic poset counterexample. It is consistent with the earlier exact
2,3-history path-matching theorem: there are mandatory physical inversion
edges (3,4) and (6,7), and optional (0,1), giving maximum 3. The original
actual input realizes only the two mandatory inversions; an alternative
compatible rank assignment realizes the third optional one.

The two-branch theorem is therefore a viable joint **same-direction arc
price** but must not be extended to arbitrary cross-history corridors.
It compresses source inversion reward for one local chain, not the full
global rank order or next-pass-plus-terminal objective. No cheap prefix or
near-linear sorting conclusion follows.
