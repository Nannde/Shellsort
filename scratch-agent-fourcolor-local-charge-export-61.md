# Two-endpoint local charges need exterior export and oriented pair channels

Agent 61 continuation, 2026-10-11. This note studies actual q-chain inversion pairs and their rank-tree LCAs. It gives an arbitrarily fitting central-window counterexample to a pure intra-LCA d-defect charge, and a separate exact four-color ambiguity of the finite quadratic/moment charge state. It does not refute a payment using exterior transport, ancestor reserves, or additional full-prefix sortedness. Frozen files are untouched.

## 1. A long q-inversion with zero d-defect in its dyadic LCA

Take d=4, a dyadic M, and an integer ell>1 with ell=3 mod 4 and M>3ell+3. Set

\[
p=M+1,\quad h=M-1,\quad q=M-\ell,\quad v=3q,\quad N=v+1.
\]

The five strict predecessors of position v in the positive p/h position poset are exactly

\[
P=\{M-3\ell-2,M-3\ell,M-3\ell+2,
2M-3\ell-1,2M-3\ell+1\}.
\]

These are the positions obtained by subtracting one or two generators. Three generators already have total at least 3M-3>v, so there are no further predecessors. In particular 0 is not a predecessor of v.

Construct a distinct rank permutation by processing positions P union {1} in increasing positional order, assigning ranks 0,...,5; then position v gets rank6; position0 gets rank7; all remaining positions get ranks8,... in increasing positional order. This is a linear extension: P is the complete strict predecessor down-set of v, position1 is initially available, position0 has no predecessors, and no unprocessed predecessor can point into the processed set. Thus the input is strictly p/h-sorted.

The pair ranks7/6 occurs at positions0/v and is a q-chain inversion of offset3. Its dyadic rank LCA is J=[6,8), whose only two tokens are these ranks. The intermediate q-chain positions q,2q have ranks at least8. Therefore after the complete q-sort rank6 is at0 and rank7 is atq.

Initially the two J positions have residues0 and3 modulo4; afterward they have residues0 and1. Thus there is no d-chain pair with both endpoints in J, before or after the pass. For every nonnegative within-J rank-pair defect,

\[
S_d^{\mathrm{both\ endpoints\ in}\ J}(x)=
S_d^{\mathrm{both\ endpoints\ in}\ J}(S_qx)=0,
\]

but the actual q-pass pays one inversion at this LCA, and that initial inversion is long. In particular no pure cost-to-drop theorem can pay this pair from d-defects whose two rank endpoints stay in the same LCA.

This fits the dyadic high-scale first central window. Choose M=32768, r=128, ell=35. Then q=32733,p=32769,h=32767, and

\[
M\ge16rd=8192,\quad \delta=36\le2M/r=512,
\quad A=3q-h=65432\ge2\delta=72,
\]

with central loss35 in [M/(8r),3M/(8r)]=[32,96]. Also p,q=1 mod d, h=3 mod d, q>=M/2, and p,h<=17M/16.

The retained bridge necessarily exports the witness. It uses u=h and v-u=A, giving a d-inversion with ranks x_h>=8 and6. The backward bridge uses A=v-h, whose rank is5, and gives a d-inversion with ranks7 and5. Both rank LCAs are proper ancestors of J. The four colors at 0,h,A,v are respectively right child, above J, below J, left child. This is a concrete exterior transfer, not a missing local defect hidden by tied values.

## 2. Identical three-cut charge states, different dyadic LCA costs

Take d=4,p=9,h=7,q=5,N=16 and the four colors below J, left child, right child, above J, with dyadic J=[4,8) split at6. Their cardinalities are4,2,2,8. Consider

```
a=[2,0,0,0,1,1,0,3,3,3,3,3,3,2,3,3]
b=[1,0,0,0,3,2,0,3,2,1,3,3,3,3,3,3].
```

Both are p/h-sorted and obey the exact fine equality A=8=2delta. Distinct lift (N+1)color_i+i followed by ranking once preserves these properties and realizes J and its children as the specified actual rank intervals.

The words have identical color counts in every modulo-d chain and every modulo-q chain, and identical sums of physical positions for each color. Their complete q-sorted color outputs are identical:

```
[1,0,0,0,1,2,0,3,2,3,3,3,3,3,3,3].
```

At each of the three cuts, they therefore have identical input/output residue charge vectors, moment changes, quadratic charge changes, input binary I_q values, and exact binary I_d drops. Even the threshold source/sink counts K agree, with K=(0,1,1) and Delta I_d=(0,1,1).

Nevertheless their oriented color-pair traffic differs. Word a pays one 2->1 pair and one3->2 pair, while word b pays one3->1 pair. Thus a pays one actual inversion at rank LCA J and b pays zero. Their total distinct-rank q shift counts are2 and1. The two adjacent color crossings in a have the same binary cut totals as the one exterior crossing in b.

This is an exact ambiguity of the three-cut quadratic/moment charge state, not of the full spatial four-color word. It does not rule out an upper bound with slack. It proves that an exact local cost extraction must retain an oriented pair channel or equivalent physical order/transport information beyond these three cumulative charge rows.

## 3. The exact two-endpoint residue ledger

For a fixed rank interval J, let D_d^J count d-inversions with both rank endpoints in J. Consider one actual inverted q-swap at u<v of ranks a>b, with u and v in different d residues. Remove these endpoints from the background, and define

\[
F_{r,z}^J(t)=\#\{i<z:i\equiv r\pmod d,x_i\in J,x_i>t\}
+\#\{i>z:i\equiv r\pmod d,x_i\in J,x_i<t\}.
\]

With r=u mod d and s=v mod d, the exact local change is

\[
\Delta D_d^J=
1[a\in J](F_{r,u}^J(a)-F_{s,v}^J(a))
+1[b\in J](F_{s,v}^J(b)-F_{r,u}^J(b)).
\]

Only pairs incident to a moved endpoint change. The background rank/position inequalities prove this formula directly. It keeps the ordered two-endpoint information that the global quadratic charge compresses. This all-inversions version uses the actual endpoint-rank cuts, as well as physical cuts.

There is also an exact genuine four-color version for the node's cross-child d-defect D_(d,J)^RL. In the same endpoint-deleted background put

\[
G_{r,z}(L)=\#\{i<z:i\equiv r\pmod d,x_i\in R_J\},\qquad
G_{r,z}(R)=\#\{i>z:i\equiv r\pmod d,x_i\in L_J\},
\]

and G_(r,z)(below)=G_(r,z)(above)=0. If alpha,beta are the four colors of a,b, then

\[
\Delta D_{d,J}^{RL}=
G_{r,u}(\alpha)-G_{s,v}(\alpha)
+G_{s,v}(\beta)-G_{r,u}(\beta).
\]

The complete spatial four-color word and the two physical cuts determine these counts exactly. Both ledgers can have either sign; a local birth or exterior transfer must be paid separately.

M4's elementary rank-LCA birth/death identity removes exterior ranks in the ordinary orientation reserve and can pay descendant births at a common actual event. In the small-gap defect ledger, the additional residue-compatibility change moves witnesses between channels. The examples above show why one cannot discard these channels or close the payment solely inside a static LCA. A temporal Carleson theorem would need to control ancestor export and channel births on the same actual trajectory.

All examples assume only attained p/h sortedness. They do not claim that a complete older prefix fixes these inputs, nor that every richer four-color Carleson state fails.
