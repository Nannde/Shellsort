# Scratch：bounded-quotient Euclidean shear bridge

状态：未编号 theorem-finding note；其 general cell box 已升格为第 77 篇，第 78 篇
再用 quotient-transport三分法去掉 bounded-quotient 假设。本 note保留发现过程、
过强 one-cell conjecture 的修正与 exact diagnostics。

第 76 篇关闭全部 nested-divisor bridges。本 note 选择第一个真正 nonnested、同时仍有
精确算术结构的 laboratory：

\[
g_{j-1}=a_jg_j+g_{j+1},
\qquad
1\le a_j\le A.
\]

这里 gaps 按 Euclidean remainder shear 更新，不形成 subgroup filtration。本轮只研究
\(0/1\) height-key permutations，不建立 generic Fourier library。

本 note先得到四个结论：

1. legal height bits 与 directed residue poset ideals 精确等价；
2. 仅限制当前 quotient \(a_j\) 时，one-cell \(O_A(N)\) 猜想为假；
3. 若当前与下一 partial quotient 都 bounded，则所有 fresh current-modulus height bits
   的下一 pass cost 为 \(O_A(N)\)；
4. full top-modulus Fibonacci principal ideal仍产生 \(\Omega(N\sqrt M)\) actual
   moves。

第 77 篇随后把第四项的 lattice box从 quotient one推广到任意
\(1\le a_j\le A\)，关闭所有穿过 \(\sqrt M\) 的 bounded-quotient Euclidean
bridges；第 78 篇进一步关闭同尺度条件下任意 quotient word。

## 1. Euclidean bridge 与 pass budget

考虑

\[
g_0=M>g_1>\cdots>g_s\asymp m,
\]

满足

\[
g_{j-1}=a_jg_j+g_{j+1},
\qquad
1\le a_j\le A,
\qquad
0<g_{j+1}<g_j.
\tag{1.1}
\]

相邻 basis update 由 unimodular matrix

\[
S_j=
\begin{pmatrix}
a_j&1\\
1&0
\end{pmatrix},
\qquad
|\det S_j|=1
\]

给出。它是 subtraction shear，而不是 divisor projection。由于 continuants 至少按
Fibonacci 速度增长，从 \(M\) 下降到 \(m\) 只需

\[
O\left(\log\frac Mm\right)
\]

个 passes。

但“\(a_j\le A\)”只控制 \(g_{j-1}/g_j\)，不单独控制
\(g_j/g_{j+1}\)。对一个内部 cell，后一 ratio 由下一 partial quotient
\(a_{j+1}\) 控制；在 bridge endpoint 若没有下一 quotient，则必须单独审计最后一次
transport jump。

## 2. Height-key fixedness 的精确 residue condition

固定 coarse modulus \(G\)，写

\[
i=r+\ell G,
\qquad
0\le r<G,
\]

并取

\[
z\in\{0,1\}^G.
\]

按 key

\[
\boxed{
i\longmapsto(\ell-z_r,i)
}
\tag{2.1}
\]

排序 positions并赋 ranks，所得 permutation 记为 \(x_z^{(G)}\)。

### Lemma 2.1（single-gap legal-bit criterion）

对 \(0<h<G\)，

\[
\boxed{
F_hx_z^{(G)}=x_z^{(G)}
\iff
z_{r+h}\le z_r
\quad(0\le r<G-h).
}
\tag{2.2}
\]

### Proof

考虑 position edge

\[
r+\ell G
\longrightarrow
r+\ell G+h.
\]

若 \(r+h<G\)，没有 \(G\)-wrap，第一 key coordinate 的增量为

\[
z_r-z_{r+h}.
\]

因此 edge 正向当且仅当 \(z_{r+h}\le z_r\)；取等时由 physical position 作
tie-break。若 \(r+h\ge G\)，target level 自动增加一，第一 coordinate 增量为

\[
1+z_r-z_{r+h}\ge0
\]

对所有 bits 自动成立。故只有 nonwrap edges产生限制，得到 (2.2)。\(\square\)

任意 gap \(p\ge G\) 也自动固定 \(x_z^{(G)}\)，理由与第 76 篇相同：physical
level 至少增加一，而 bit difference 至多一。

## 3. Euclidean residue poset 与 order ideals

对 prefix gaps

\[
Q_j=\{g_1,\ldots,g_j\}
\]

在 top residue set \(\{0,\ldots,M-1\}\) 上定义 generating relations

\[
r\prec r+g_i
\qquad
(r+g_i<M,\ 1\le i\le j),
\tag{3.1}
\]

并记 transitive closure 为 \(\mathcal P_j\)。定义

\[
\mathcal Z_j
=
\left\{
z\in\{0,1\}^M:
z_v\le z_u
\text{ whenever }u\prec_{\mathcal P_j}v
\right\}.
\tag{3.2}
\]

### Theorem 3.1（legal bits are exactly residue-poset ideals）

\[
\boxed{
z\in\mathcal Z_j
\iff
x_z^{(M)}
\in
\operatorname{Fix}
\left(
\mathcal A_M\cup Q_j
\right).
}
\tag{3.3}
\]

这里假设 \(\mathcal A_M\subset[M,\infty)\)。

### Proof

Top-anchor gaps 自动固定全部 bit profiles。对每个 \(g_i<M\)，Lemma 2.1 说明
fixedness 精确等价于 (3.1) 的每条 generating relation 上 bit 不增加。对全部
generators 同时成立，等价于其 transitive closure 上 bit 不增加，即 (3.2)。
\(\square\)

### Corollary 3.2（Euclidean prefix只保留最后两个 generators）

对 \(j\ge2\)，

\[
\boxed{
\langle g_1,\ldots,g_j\rangle
=
\langle g_{j-1},g_j\rangle.
}
\tag{3.4}
\]

因此

\[
\boxed{
z\in\mathcal Z_j
\iff
z_v\le z_u
\quad\text{whenever}\quad
0\le u<v<M,
\quad
v-u\in\langle g_{j-1},g_j\rangle.
}
\tag{3.5}
\]

### Proof

Recurrence 给出 \(g_{i-1}=a_i g_i+g_{i+1}\)。从
\((g_{j-1},g_j)\) 反向归纳，全部更早的 \(g_i\) 都是这两者的非负整数组合，故
(3.4) 成立。若 \(v-u\) 属于该 semigroup，把任一非负 generator representation
从 \(u\) 逐项相加；所有 partial sums 不超过终点 \(v<M\)，所以得到
\(u\prec_{\mathcal P_j}v\)。反向蕴含由每条 path 的 gap labels求和立即得到。
\(\square\)

也就是说，虽然 basis 随 continued fraction 作 shear，stage-\(j\) legal-bit feasible
set 精确只依赖当前相邻 Euclidean pair；更早的 word通过这对 continuants进入数值，
不会留下额外 generators。

所以 \(1\)-set

\[
I_z=\{r:z_r=1\}
\]

正是 \(\mathcal P_j\) 的 order ideal。任意 \(z\in\mathcal Z_j\) 都给出同一个输入
上的真实轨道：top anchor 与此前全部 Euclidean passes no-op，状态原封不动到达下一
gap。

定义 legal-bit shear load

\[
\boxed{
\mathfrak H_j(N,M)
:=
\max_{z\in\mathcal Z_j}
\kappa_{g_{j+1}}(x_z^{(M)}).
}
\tag{3.6}
\]

它是 full-prefix pure-height-bit obstruction 的准确对象。

## 4. Height-key permutation 的 blockwise stable-partition formula

令

\[
Z_1=\{r:z_r=1\},
\qquad
Z_0=\{r:z_r=0\},
\]

并定义 \(\pi_z\in S_G\)：先按 residue order列出 \(Z_1\)，再列出 \(Z_0\)，令
\(\pi_z(r)\) 是 residue \(r\) 在这份 stable binary partition 中的 rank。

### Lemma 4.1（block factorization）

当 \(N=KG\) 时，

\[
\boxed{
x_z^{(G)}(\ell G+r)
=
\ell G+\pi_z(r).
}
\tag{4.1}
\]

### Proof

Key \(-1\) 含 level zero 的全部 \(Z_1\)-positions。对
\(0\le t<K-1\)，key \(t\) 依次含 level \(t\) 的 \(Z_0\)-positions 与
level \(t+1\) 的 \(Z_1\)-positions；physical tie-break 正好给出这一次序。于是每个
physical \(G\)-block得到相同的 stable partition values，且不同 blocks 的 value
ranges 不交，得到 (4.1)。\(\square\)

记

\[
I(z)
=
\#\{(r,s):r<s,\ z_r=0,\ z_s=1\}.
\tag{4.2}
\]

Stable binary partition 的 Kendall inversions 为 \(I(z)\)，Spearman footrule 为
\(2I(z)\)。因此

\[
\boxed{
\mathcal F(x_z^{(G)})
=
2K I(z)
\le
\frac{NG}{2}.
}
\tag{4.3}
\]

式 (4.1) 还能把 actual-load evaluator化成 binary prefix-area identity。对
\(0<h<G\)，定义

\[
I_h(z)
=
\sum_{a=0}^{h-1}
\#\left\{
r<s<G:
r\equiv s\equiv a\pmod h,
\ z_r=0,
\ z_s=1
\right\}.
\tag{4.4}
\]

### Lemma 4.2（exact residue-chain prefix area）

当 \(N=KG\) 时，

\[
\boxed{
\kappa_h(x_z^{(G)})
=
K I_h(z).
}
\tag{4.5}
\]

### Proof

由 (4.1)，physical block \(\ell\) 的全部 values 落在
\([\ell G,(\ell+1)G)\)。所以同一 \(h\)-chain 上位于较晚 \(G\)-block 的元素一定
具有较大 value，任何 inversion 都在单个 \(G\)-block 内。该 block 中两个同
\(h\)-residue positions \(r<s\) 满足

\[
\pi_z(r)>\pi_z(s)
\iff
z_r=0,
\quad
z_s=1,
\]

因为 \(\pi_z\) 正是 ones-first stable partition。每个 block 因而贡献 \(I_h(z)\)，
共有 \(K\) 个相同 blocks，得到 (4.5)。\(\square\)

等价地，在每个 word

\[
z_a,z_{a+h},z_{a+2h},\ldots
\]

中，每遇到一个 one，就累加此前 zeros 的数量；这些 prefix counts之和就是实际
adjacent-\(h\) merge area。沿 \(h\)-chain 的 \(G\)-residue/carry directive 仍可写成
rotation by \(h\bmod G\) 的 finite mechanical word，但对 amplitude-one
height-key states，(4.5) 已把 carry 与跨 coarse-block pairs全部精确消去。

## 5. 仅 bounded 当前 quotient 的 cell theorem 为假

原始 one-cell target只假设

\[
G=aH+R,
\qquad
1\le a\le A,
\]

并希望所有 \(x_z^{(G)}\in\operatorname{Fix}(G,H)\) 都有
\(\kappa_R=O_A(N)\)。以下 family 在 \(a=1\) 时已经否定它。

### Theorem 5.1（unit-remainder exact refusal cell）

令

\[
H=G-1,
\qquad
R=1,
\qquad
N=KG.
\]

则

\[
\boxed{
\max_{z:\ x_z^{(G)}\in\operatorname{Fix}(G,H)}
\kappa_1(x_z^{(G)})
=
K\left\lfloor\frac{(G-1)^2}{4}\right\rfloor.
}
\tag{5.1}
\]

所以最大值为 \(\Theta(NG)\)，不是 \(O_A(N)\)。

### Proof

Lemma 2.1 对 gap \(H=G-1\) 只产生一条 constraint：

\[
z_{G-1}\le z_0.
\tag{5.2}
\]

由 (4.1)，gap-one inversions不会跨越不同 \(G\)-blocks，因为 block \(\ell\) 的
全部 values 小于 block \(\ell+1\) 的全部 values。因此

\[
\kappa_1(x_z^{(G)})=K I(z).
\tag{5.3}
\]

在 constraint (5.2) 下，binary inversions \(I(z)\) 的最大值为
\(\lfloor(G-1)^2/4\rfloor\)。下界可取一个 internal interval：先放 \(b\) 个 zeros，
再放 \(d\) 个 ones，最后一个 residue 取 zero，其中 \(b+d=G-1\) 且
\(bd=\lfloor(G-1)^2/4\rfloor\)。上界则分 \(z_0=0\) 与 \(z_0=1\)；constraint
分别固定一个无助于增加 \(0\)-before-\(1\) pairs 的 endpoint，剩余至多
\(G-1\) 个自由 slots，其 binary inversion maximum 正是同一数值。结合 (5.3)
得到 (5.1)。\(\square\)

这个 refusal 对应下一 partial quotient

\[
\left\lfloor\frac HR\right\rfloor=G-1
\]

无界。它说明 bounded-quotient bridge 的 cell statement必须同时使用下一 quotient；
只写当前 \(a\le A\) 不足以表达真正的 bounded-quotient hypothesis。

## 6. 两个相邻 quotients bounded 时 fresh bits 线性便宜

考虑两个连续 Euclidean relations的开头：

\[
G=aH+R,
\qquad
H=bR+S,
\]

其中

\[
1\le a,b\le A,
\qquad
0<S<R.
\]

于是

\[
\frac GR
=
a\frac HR+1
<
a(b+1)+1
\le
A(A+1)+1.
\tag{6.1}
\]

### Theorem 6.1（fresh current-modulus bit upper bound）

对任意 \(z\in\{0,1\}^G\)，不要求 legal，均有

\[
\boxed{
\kappa_R(x_z^{(G)})
\le
2\bigl(A(A+1)+1\bigr)N.
}
\tag{6.2}
\]

### Proof

由 [soft-footrule scratch](scratch-soft-rank-footrule-halvers.md) 的 pass-cost bridge与
(4.3)，

\[
\kappa_R(x_z^{(G)})
\le
\frac{4\mathcal F(x_z^{(G)})}{R}
\le
\frac{2NG}{R}.
\]

再使用 (6.1) 即得 (6.2)。\(\square\)

所以一个 genuinely internal bounded-quotient cell不会被 amplitude-one、fresh
\(G\)-height bit击穿。Christoffel balance与 shear intuition在这个受限意义下得到正面
支持；而且 order-level结论甚至不需要精确求出 extremal mechanical ideal。

但 Theorem 6.1 不能直接推出 full-prefix load

\[
\mathfrak H_j(N,M)=O_A(N),
\]

因为 \(\mathfrak H_j\) 的 bits 定义在原 top modulus \(M\) 上，而不是在当前
\(G=g_{j-1}\) 上重新初始化。一个 long-lived mechanical ideal可能跨越许多 current
cells；其 top-\(M\) footrule budget仍可远大于 \(NG\)。

## 7. Fibonacci full-prefix principal-ideal refusal

式 (7.1) 所期待的 uniform \(O_A(N)\) bound事实上已被最简单的 bounded-quotient
word否定。令 Fibonacci numbers 满足

\[
F_0=0,
\qquad
F_1=1,
\qquad
F_{k+1}=F_k+F_{k-1}.
\]

固定 \(n\ge6\)，取

\[
M=F_{2n+1},
\qquad
U=F_{n+1},
\qquad
V=F_n,
\qquad
R=F_{n-1}.
\tag{7.1}
\]

Bridge prefix 是

\[
F_{2n},F_{2n-1},\ldots,U,V,
\]

下一 pass 为 \(R\)。全部 Euclidean quotients均为一。令

\[
S=\langle U,V\rangle
\]

并定义 reflected principal ideal

\[
\boxed{
z_r
=
\mathbf 1_{\{M-1-r\in S\}},
\qquad
0\le r<M.
}
\tag{7.2}
\]

### Theorem 7.1（Fibonacci shear 的 actual principal-ideal obstruction）

对 \(N=KM\)，(7.2) 的 height-key permutation 被 top anchor 与上述全部 bridge
prefix gaps固定，并且

\[
\boxed{
\kappa_R(x_z^{(M)})
\ge
\frac{K V^3}{128}
\ge
\frac{N\sqrt M}{640\sqrt5}.
}
\tag{7.3}
\]

特别地，该合法 same-input witness 在下一 remainder pass 已支付
\(\Omega(N\sqrt M)=\omega(N\log M)\) moves。

### Proof

Corollary 3.2 说明全部已执行 bridge gaps生成的 semigroup正是 \(S\)。若
\(z_{r+g}=1\)，则

\[
M-1-r-g\in S,
\qquad
g\in S,
\]

所以 \(M-1-r\in S\)，即 \(z_r=1\)。故 (7.2) 是 residue-poset ideal，Theorem
3.1 随即证明此前全部 passes 与 top anchor no-op。

令

\[
L=\left\lfloor\frac V4\right\rfloor.
\]

对每个 \(1\le i,j\le L\)，定义

\[
t_{i,j}=UV-iU-jV.
\tag{7.4}
\]

因为 \(i<V\)、\(j<U\)、\(\gcd(U,V)=1\)，正整数 \(t_{i,j}\) 不属于
\(S\)：若它等于 \(xU+yV\)，则

\[
UV=(i+x)U+(j+y)V,
\]

模 \(V\) 强迫 \(V\mid i+x\)，而右边已有严格正的 \((j+y)V\)，不可能。又因
\(L(U+V)<UV\)，这些 \(t_{i,j}\) 全部为正。Fibonacci identity

\[
M=F_{2n+1}=U^2+V^2>UV
\tag{7.5}
\]

进一步保证 \(t_{i,j}<M\)。

对

\[
0\le x\le V-i-j
\]

定义

\[
t'_{i,j,x}
=
xU+(V-i-j-x)V
\in S.
\tag{7.6}
\]

直接相减得到

\[
t_{i,j}-t'_{i,j,x}
=
(V-i-x)(U-V)
=
(V-i-x)R
>0.
\tag{7.7}
\]

所以 \(t_{i,j}\) 与每个 \(t'_{i,j,x}\) 同余 modulo \(R\)，前者是 hole且更大，
后者属于 \(S\)。反射成 residues

\[
r=M-1-t_{i,j},
\qquad
s=M-1-t'_{i,j,x}
\]

后，得到 \(r<s\)、\(r\equiv s\pmod R\)、\(z_r=0\)、\(z_s=1\)，故每个 triple
都由 (4.4) 计入。不同 \((i,j)\) 给出不同 holes：等式
\((i-i')U+(j-j')V=0\) 与 \(|i-i'|<V\) 强迫 \(i=i'\)、\(j=j'\)；固定
\((i,j)\) 时，不同 \(x\) 也给出不同 \(t'\)。因此

\[
I_R(z)
\ge
L^2(V-2L+1)
\ge
\frac{V^3}{128},
\tag{7.8}
\]

其中最后一步使用 \(V\ge8\)。Lemma 4.2 给出第一个 inequality。最后，
\(U<2V\) 与 (7.5) 给出

\[
M<5V^2,
\qquad
\frac{V^3}{M}
>
\frac{\sqrt M}{5\sqrt5},
\]

代入 \(K=N/M\) 即得第二个 inequality。\(\square\)

因此 full-prefix legal-bit load 的 uniform \(O_A(N)\) conjecture即使在 \(A=1\)
也为假。这个 witness 不是 Christoffel cut，而是 two-generator numerical semigroup
的 reflected principal ideal；Euclidean shear虽然消除了 nested subgroup fiber，却
没有消除 top-modulus semigroup holes在 remainder chains 上形成的长 prefix area。

本定理本身只击败 Fibonacci quotient word。第 77 篇进一步把
(7.4)--(7.8) 改写成 general \((i,j,x)\)-box，并对任意
\(1\le a_j\le A\) 得到 uniform same-remainder hole--semigroup pairings。

## 8. Exact finite diagnostics

对 one-cell \(G=aH+R\) 的全部 legal ideals作 exact enumeration，并对
\(x_z^{(G)}\) 直接计算真实 \(R\)-pass inversions，有限审计得到：

- 83 个 coprime cells，覆盖 \(3\le G\le24\)、\(a\le3\) 与每 cell 至多
  50,000 个 ideals；
- unit-remainder cells精确复现 Theorem 5.1，\(\kappa_R/N\) 随 \(G\) 线性增长；
- 同时满足当前与下一 quotient 至多三的 cells 中没有出现超线性信号，与
  Theorem 6.1 一致。

Full-prefix scans 也直接枚举了小 continued-fraction words。例如在

\[
13,8,5,3,2,1
\]

上，各 prefix legal-bit loads依次满足

\[
\frac{\mathfrak H_j}{N}
\in
\{0.3846,0.4615,0.3077,0.0769\}.
\]

这些 small ratios没有提前显示 Theorem 7.1 的 \(\sqrt M\) growth，因而只作结构
回归，不能外推 full-prefix asymptotics。

配套 exact checker 是
[shell_sort_euclidean_shear_bridge.py](../../tools/shell_sort_euclidean_shear_bridge.py)。
它只枚举用户指定 cell 或 continued-fraction prefix 的 residue-poset ideals，不搜索
gap schedules。关键回归命令为：

```powershell
python -B tools/shell_sort_euclidean_shear_bridge.py --self-test
python -B tools/shell_sort_euclidean_shear_bridge.py --cell 13,8 --blocks 3
python -B tools/shell_sort_euclidean_shear_bridge.py --sequence 13,8,5,3,2,1 --blocks 3
python -B tools/shell_sort_euclidean_shear_bridge.py --cell 16,15 --blocks 3
python -B tools/shell_sort_euclidean_shear_bridge.py --fibonacci-index 10 --blocks 3
```

工具的 SHA-256 为
`6194C915ADF6A32E91E819A0E2194F03808F9E8D1393023D26674666CDDDBD61`。
`--self-test` 独立比较 defining height-key sort 与 (4.1)，穷举小 modulus 检查
Lemma 2.1、Lemma 4.2 的 exact identities，并锁定 \(15\)、prefix
\((15,18,12,3)\)、unit-remainder \(168\) 与 Fibonacci principal area \(88\)
四组 actual-move 回归。`--fibonacci-index 10` 则构造
\((M,U,V,R)=(10946,89,55,34)\)，验证完整 prefix legality，并输出 exact area
\(29260\) 与三 blocks 的 \(87780\) moves；这里没有 maximizer search。

## 9. 路线决定

当前准确结论是：

\[
\boxed{
\begin{array}{c}
\text{Euclidean legal bits 已精确归约为 directed residue-poset ideals；}\\
\text{单 bounded quotient 不足，unit remainder 有 }\Theta(NG)\text{ refusal；}\\
\text{internal bounded-quotient cells 的 fresh bits 只有 }O_A(N)\text{ cost，}\\
\text{但 Fibonacci full-prefix principal ideal 已产生 }\Omega(N\sqrt M)\text{ moves。}
\end{array}
}
\]

所以 Euclidean shear 的 pure-bit正向验收已经失败：bounded quotients不会自动把每个
cell压到 \(O_A(N)\)。第 77 篇已证明任意 bounded quotient word在首次穿过
\(\sqrt M\) 时统一保留 \(\Omega_A(N\sqrt M)\) same-input load。由此停止
bounded continued-fraction pattern变体与 Christoffel/Fourier upper-bound修补。第
78 篇再取 \(B=M^{1/20}\)：两个 large-quotient cases由 block-reversal transport
收费，balanced case逐 \(M\) 调用本 note 的 explicit box，最终对所有穿过
\(\sqrt M\) 的 Euclidean ladders得到 \(\Omega(NM^{1/20})\)。第 79 篇随后用
global Apéry staircase在 shallow regime证明 \(I_R=\Omega(M^2/V)\)，并关闭全部
fixed-power shallow Euclidean anchor transitions。尚存的 Euclidean尺度窗口只剩
\(M/m=O((\log M)^5)\) near-anchor regime；主要 bridge survivor已转为真正
non-Euclidean shears。
