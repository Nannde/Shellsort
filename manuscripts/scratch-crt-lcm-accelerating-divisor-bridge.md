# CRT/lcm-accelerating nonnested divisor bridges

状态：未编号 theorem-finding history。Cumulative-lcm Haar lemma之后发现更强的
component-entropy cut：任一 effective denominator \(d\) 都有 prefix-fixed actual
pass cost至少 \(Nd/16\)。它击穿此前的 Fermat arithmetic seed，并关闭全部
fixed-power scale-sparse CRT divisor bridges；正式结果已升格为第 80 篇。尚存的是把
\(\Omega(\log M/\log\log M)\) 个小 effective denominators集中在 top polylog window
的 scale-dense early-saturation机制。

## 1. Route entry and the near-anchor window

第 79 篇对 shallow Euclidean bridge给出

\[
\mathscr B_N(M,m)
\ge
cN(M/m)^{1/5}.
\tag{1.1}
\]

单 transition层面，它没有排除

\[
\frac Mm=O((\log M)^5).
\tag{1.2}
\]

但这个 near-anchor window不能独自维持 power-spaced dense-anchor architecture。
令

\[
u_j=\log M_j.
\]

若每个 transition都满足

\[
\frac{M_j}{M_{j+1}}
\le
C(\log M_j)^5,
\tag{1.3}
\]

则

\[
u_j-u_{j+1}=O(\log u_j).
\tag{1.4}
\]

从 \(u_0\asymp\log N\) 下降到 \(u_0/2\) 已需要

\[
\Omega\left(\frac{\log N}{\log\log N}\right)
\tag{1.5}
\]

个 anchors。在这整段中 \(u_j=\Theta(\log N)\)，而第 75 篇对每个 strong anchor
强迫 \(\Omega(u_j)\) 个 local-band gaps。因此仅 anchors就需要

\[
\boxed{
\Omega\left(
\frac{(\log N)^2}{\log\log N}
\right)
}
\tag{1.6}
\]

个 passes，与总预算 \(O(\log N)\) 矛盾。

所以完整架构仍必须包含 super-polylog scale separation。下一 laboratory可以集中于
fixed-power或至少 super-polylog bridges，而无需先优化第 79 篇的指数常数。

## 2. CRT divisor bridge

固定 top modulus \(M\)，取

\[
1<d_1<d_2<\cdots<d_s=D,
\qquad
d_j\mid M.
\tag{2.1}
\]

对应 gaps为

\[
\boxed{
h_j=\frac{M}{d_j}.
}
\tag{2.2}
\]

Denominators不要求 nested。定义

\[
\lambda_j
=
\operatorname{lcm}(d_1,\ldots,d_j),
\qquad
\lambda_0=1,
\tag{2.3}
\]

以及 stage parameters

\[
\boxed{
e_j=\gcd(d_j,\lambda_{j-1}),
\qquad
r_j=\frac{d_j}{e_j}.
}
\tag{2.4}
\]

于是

\[
\lambda_j=\lambda_{j-1}r_j
\tag{2.5}
\]

并有 exact resource identity

\[
\boxed{
\prod_{j=1}^s r_j
=
\lambda_s
\le M.
}
\tag{2.6}
\]

Stage称为 effective，当且仅当 \(r_j\ge2\)。若 \(r_j=1\)，则
\(d_j\mid\lambda_{j-1}\)，该 pass不增加 cumulative subgroup。

## 3. Linear conditional expectations

在 cyclic group

\[
G=\mathbb Z/M\mathbb Z
\]

中，令

\[
H_d
=
\left\langle\frac Md\right\rangle.
\tag{3.1}
\]

它是 size-\(d\) subgroup。对 \(H_d\)-cosets取平均的线性 projection记为
\(\mathbb E_d\)。因为 \(G\) abelian，

\[
\boxed{
\mathbb E_d\mathbb E_e
=
\mathbb E_{\operatorname{lcm}(d,e)}.
}
\tag{3.2}
\]

确实，两个 uniform subgroup measures的 convolution是
\(H_d+H_e=H_{\operatorname{lcm}(d,e)}\) 上的 uniform measure。

所以 linearized sequence经过前 \(j\) 个 denominators后投影到

\[
\mathbb E_{\lambda_j}.
\tag{3.3}
\]

Characters满足

\[
\mathbb E_{\lambda_j}e_t
=
\begin{cases}
e_t,&\lambda_j\mid t,\\
0,&\lambda_j\nmid t.
\end{cases}
\tag{3.4}
\]

这里必须保留两个边界：

1. binary compaction含 floor/ceiling rounding，不能与 (3.3) 完全等同；
2. prefix-fixed height bits满足 physical-cutoff directed inequalities，不要求 cyclic
   translation invariance。

因此 \(\lambda_j=M\) 只消灭 subgroup-invariant characters与下文这类 Haar profiles，
不能推出完整 common image已经 constant。

## 4. Exact subgroup geometry at one stage

固定 stage并简写

\[
\lambda=\lambda_{j-1},
\qquad
d=d_j,
\qquad
e=\gcd(d,\lambda),
\qquad
r=d/e.
\tag{4.1}
\]

令

\[
H_\lambda=\left\langle\frac M\lambda\right\rangle,
\qquad
H_d=\left\langle\frac Md\right\rangle.
\]

则

\[
|H_\lambda\cap H_d|=e,
\qquad
|H_d/(H_\lambda\cap H_d)|=r,
\tag{4.2}
\]

且

\[
H_\lambda+H_d=H_{\operatorname{lcm}(\lambda,d)}.
\tag{4.3}
\]

所以一个 new \(H_d\)-orbit横穿恰好 \(r\) 个 old \(H_\lambda\)-cosets，每个
intersection含 \(e\) 个 residues。

## 5. Cumulative-lcm Haar selector

在每个 \((H_\lambda+H_d)\)-coset内，选择恰好一个 \(H_\lambda\)-child并赋
height one，其余 \(r-1\) 个 children赋 zero。

一个完全显式的 selector如下。令

\[
q_\lambda=\frac M\lambda,
\qquad
q_+=\frac{M}{\operatorname{lcm}(\lambda,d)}
=
\frac{q_\lambda}{r}.
\tag{5.1}
\]

定义

\[
\boxed{
z_x
=
\mathbf1_{\{x\bmod q_\lambda<q_+\}}.
}
\tag{5.2}
\]

这是一个 \(H_\lambda\)-translation-invariant profile。因为每个 earlier
\(d_i\mid\lambda\)，有

\[
H_{d_i}\subseteq H_\lambda.
\]

所以

\[
\boxed{
z_{x+M/d_i}=z_x
\qquad(i<j).
}
\tag{5.3}
\]

相应 amplitude-one height-key permutation \(x_z^{(M)}\) 被全部 earlier bridge
passes固定；全部 top-anchor gaps至少为 \(M\)，也自动固定它。

## 6. Exact lcm-overlap Haar load

### Theorem 6.1（lcm-overlap Haar actual witness）

取 aligned cutoff

\[
N=KM.
\tag{6.1}
\]

对任意 effective stage \(r=d/e\ge2\)，式 (5.2) 的同一个 prefix-fixed input满足

\[
\boxed{
\kappa_{M/d}(x_z^{(M)})
\ge
N\frac{r-1}{2r}(e-1).
}
\tag{6.2}
\]

特别地，

\[
\boxed{
r\ge2
\Longrightarrow
\kappa_{M/d}(x_z^{(M)})
\ge
\frac N4(e-1).
}
\tag{6.3}
\]

### Proof

Gap

\[
h=M/d
\]

的每条 residue chain是一个 \(H_d\)-coset，含 \(d=re\) 个 residues。沿 physical
order连续加 \(h\) 时，old \(H_\lambda\)-child label在 size-\(r\) quotient中循环。
因此，把 selected child记为 \(A\)、其他 children投影为 \(B\)，单个 \(M\)-block
内的 projected word是某个 cyclic phase的

\[
(AB^{r-1})^e.
\tag{6.4}
\]

第 \(u\) 个 \(A\) 之前至少有

\[
(r-1)u
\]

个 \(B\)-residues，其中 \(0\le u<e\)。所以该 chain在单个 \(M\)-block内至少有

\[
\sum_{u=0}^{e-1}(r-1)u
=
\frac{(r-1)e(e-1)}2
\tag{6.5}
\]

个 zero-before-one pairs。

共有

\[
h=\frac Md=\frac{M}{re}
\]

条 chains。第 77 篇的一般 amplitude-one identity给出 actual moves等于 \(K\) 倍
single-block residue area。因此

\[
\begin{aligned}
\kappa_h(x_z^{(M)})
&\ge
K\frac{M}{re}
\frac{(r-1)e(e-1)}2\\
&=
N\frac{r-1}{2r}(e-1).
\end{aligned}
\]

这证明 (6.2)；(6.3) 由 \((r-1)/(2r)\ge1/4\) 得到。\(\square\)

同一个 accounting也给出 low-overlap endpoint的精确上界。若 \(e=1\)，每条
\(H_d\)-chain在一个 \(M\)-block中只有一个 selected residue，故其 zero-before-one
area至多为 \(r-1\)。共有 \(M/r\) 条 chains，于是该特定 selector满足

\[
\boxed{
e=1
\Longrightarrow
\kappa_{M/d}(x_z^{(M)})
\le
N\frac{r-1}{r}
<
N.
}
\tag{6.6}
\]

所以 overlap lemma在 \(e=1\) 时不只是 lower bound退化；这整个 cumulative-Haar
selector family确实只有 linear actual cost。

这个 proof与第 76 篇 mixed-radix formula同型，但 children由
\(H_d/(H_d\cap H_\lambda)\) 给出，不要求任何 consecutive divisibility。

## 7. What full lcm does not prove

若 \(\lambda_j=M\)，则 \(H_{\lambda_j}=G\)，所有
\(H_{\lambda_j}\)-translation-invariant bits确实为常数。于是 Theorem 6.1 的
cumulative-coset Haar family不再提供 nonconstant witness。

但不能推出：

\[
\lambda_j=M
\Longrightarrow
\operatorname{Fix}(h_1,\ldots,h_j)
\text{ 只有 constant height profiles}.
\tag{7.1}
\]

最小反例已经是

\[
M=6,
\qquad
(d_1,d_2)=(2,3),
\qquad
\lambda_2=6.
\tag{7.2}
\]

令

\[
z=(1,0,0,0,0,0).
\tag{7.3}
\]

对 gaps \(3=M/2\) 与 \(2=M/3\)，所有 nonwrap fixedness inequalities

\[
z_{r+h}\le z_r
\]

都成立，所以相应 height-key permutation被两个 passes固定。Profile显然非constant。

原因是 finite-cutoff height legality是 directed poset condition，而不是 cyclic subgroup
invariance。Binary compaction rounding也不会自动把 actual dynamics变成 (3.3) 的线性
projection。

因此 early \(\lambda=M\) 目前只能解释为：

\[
\boxed{
\text{cumulative subgroup-invariant Haar witness 已耗尽，}
\text{而不是 bridge 已完成 mixing。}
}
\tag{7.4}
\]

任何正向 seed还必须控制全部 directed ideals或 full permutation suffix rescue cost。

## 8. The all-effective scale-regular subclass

The lcm budget已经足以关闭一个受控的完整 subclass。

### Theorem 8.1（all-effective overlap dichotomy）

固定 \(Q\ge2\) 与 \(\alpha>0\)。假设

\[
d_0=1,
\qquad
2\le\frac{d_j}{d_{j-1}}\le Q,
\qquad
r_j\ge2
\quad(1\le j\le s),
\tag{8.1}
\]

并且

\[
d_s=D=M^\alpha.
\tag{8.2}
\]

则存在 stage \(j\) 满足

\[
\boxed{
e_j
\ge
Q^{-1/\alpha}
M^{\alpha\log2/(2\log Q)}.
}
\tag{8.3}
\]

忽略一个无关的固定 factor后，相应 actual pass具有 polynomial load

\[
\boxed{
\kappa_{M/d_j}(x_j)
=
\Omega_{Q,\alpha}\left(
N M^{\alpha\log2/(2\log Q)}
\right).
}
\tag{8.4}
\]

### Proof

令

\[
E=\max_j e_j.
\]

由每步至少翻倍，

\[
d_j\ge2^j.
\tag{8.5}
\]

又由 (2.6)，

\[
M
\ge
\lambda_s
=
\prod_{j=1}^s\frac{d_j}{e_j}
\ge
\frac{2^{s(s+1)/2}}{E^s}.
\tag{8.6}
\]

所以

\[
E
\ge
2^{(s+1)/2}M^{-1/s}.
\tag{8.7}
\]

另一方面，由每步至多乘 \(Q\)，

\[
M^\alpha=D=d_s\le Q^s,
\]

故

\[
s\ge\frac{\alpha\log M}{\log Q}.
\tag{8.8}
\]

并且

\[
M^{-1/s}
\ge
Q^{-1/\alpha}.
\tag{8.9}
\]

把 (8.8)--(8.9) 代入 (8.7)，并丢弃有利的 \(2^{1/2}\)，得到 (8.3)。选取达到
\(E\) 的 stage；它由 (8.1) effective，所以 Theorem 6.1 给出 (8.4)。
\(\square\)

这个 theorem说明：如果每个 scale step都真正增加 lcm，那么 scale-regular CRT
bridge必然产生 polynomial actual Haar load。

## 9. The unresolved filler loophole

Theorem 8.1 的假设

\[
r_j\ge2
\]

不可悄悄删除。若

\[
r_j=1,
\]

则 \(d_j\mid\lambda_{j-1}\)，Theorem 6.1 的 selector在 new \(H_d\)-orbits上没有
transverse child，lower bound精确退化为零。即使

\[
e_j=d_j
\]

很大，也不能从 (6.2) 收费。

这些 ineffective denominators可以充当 numeric scale fillers：lcm可能由少数 effective
stages先增大，随后许多 divisors of the accumulated lcm以 bounded physical jumps继续
降低 gaps。

所以一般 arithmetic theorem必须控制：

1. effective stages在 logarithmic scales上的分布；
2. 一个 lcm由少数 stages建立后，其 divisor set能否提供足够 dense 的 filler chain；
3. filler passes是否保留另一类 directed-cutoff adversary；
4. full-lcm saturation后实际 binary rounding与 full permutation cost。

仅由

\[
\prod_jr_j\le M
\]

不能排除 filler-rich bridges。

## 10. Exact checker

工具
[shell_sort_crt_lcm_bridge.py](../../tools/shell_sort_crt_lcm_bridge.py)
只接受指定 family：

```text
python -B tools/shell_sort_crt_lcm_bridge.py \
  --sequence M,d1,...,ds --blocks K \
  --verify-permutation --verify-component-cut

python -B tools/shell_sort_crt_lcm_bridge.py \
  --sequence M,d1,...,ds --ledger-only
```

它逐 stage输出

\[
\lambda_{j-1},
\quad
\lambda_j,
\quad
e_j,
\quad
r_j,
\tag{10.1}
\]

并：

- 构造式 (5.2) 的 cumulative-lcm Haar bits；
- 检查 earlier denominators全部 no-op；
- 计算 exact residue-chain area；
- 核对 Theorem 6.1 lower bound；
- 可选构造完整 height-key permutation并计算真实 gap inversions；
- 可选按 conditional expectation构造 Section 15 的 deterministic component cut；
- 核对 \(8I_{M/d}\ge M(d-e)\) 与对应 permutation moves；
- 标记 ineffective stages与首次 full-lcm saturation。

`--ledger-only` 只做整数 gcd/lcm 运算，不构造长度 \(M\) 的 residue vector；因此可以
审计非常大的显式 CRT moduli。它与两个 witness-verification flags互斥。

它不搜索 denominator sequences。

指定实例

\[
M=360,
\qquad
K=2,
\qquad
(d_j)=(2,3,4,5,8,9,10)
\tag{10.2}
\]

给出 lcm ledger

\[
2,6,12,60,120,360,360.
\]

Stage \(d=8\) 有 \((e,r)=(4,2)\)，candidate lower为 \(540\) moves，真实
height-key cost为 \(708\)；stage \(d=10\) 在 full lcm之后满足 \(r=1\)，该 Haar
bound为零。同一 \(d=8\) stage的 deterministic component cut有 residue area
\(366\)、actual moves \(732\)，而 Section 15 的 universal lower bound为 \(360\)。

Self-test穷举 \(2\le M\le60\) 的全部 divisor pairs，共检查 1466 个 subgroup
configurations；对 \(M\le20\) 还直接比较完整 permutation moves。Section 12 的
Fermat arithmetic ledger也作为独立 regression 固化在同一 self-test 中。Component
cut另在 \(2\le M\le30\) 的 508 个 divisor pairs上回归；对 \(M\le16\) 直接比较
完整 permutation moves。

本轮审计的 tool SHA-256 为
`D97027864AEFDD989C3BC780D3666147BC8068141502D46E35C1E5BC0EFEF70C`。

## 11. Interim route decision

本轮得到两个确定结果：

\[
\boxed{
\begin{array}{c}
\text{大 effective overlap }e_j\text{ 确实产生}
\ N(r_j-1)(e_j-1)/(2r_j)\text{ actual moves；}\\
\text{若每个 scale stage都 effective，scale-regular fixed-power bridge必失败。}
\end{array}
}
\tag{11.1}
\]

仅凭 Theorem 8.1，第 80 篇门槛尚未达到。当时剩余的算术子问题是：

\[
\boxed{
\text{bounded-jump denominator chains能否用 }r_j=1\text{ fillers}
\text{ 绕过 effective-overlap theorem？}
}
\tag{11.2}
\]

下面给出一个显式 filler-rich family，证明答案确实是“能”。它只说明 cumulative
Haar obstruction失效；还必须继续检查 directed ideals与 full-permutation rescue，
不能把 \(\lambda=M\) 本身当作正向 Shellsort theorem。

## 12. Explicit Fermat-subset saturation family

Filler loophole可以用 Fermat numbers完全显式实现，不需要 prime-distribution假设。
令

\[
F_i=2^{2^i}+1.
\tag{12.1}
\]

经典 identity

\[
\prod_{i=0}^{k-1}F_i=F_k-2
\tag{12.2}
\]

说明 \(F_i\) 两两互素。固定 \(k\ge3\)，定义

\[
\boxed{
M_k
=
\prod_{i=2}^kF_i
=
\frac{F_{k+1}-2}{15}.
}
\tag{12.3}
\]

记

\[
S_k
=
\sum_{i=2}^k2^i
=
2^{k+1}-4.
\tag{12.4}
\]

对任意满足 \(4\mid n\)、\(4\le n\le S_k\) 的整数，写唯一 binary expansion

\[
n=\sum_{i=2}^k\varepsilon_i(n)2^i,
\qquad
\varepsilon_i(n)\in\{0,1\},
\]

并定义 divisor

\[
\boxed{
d(n)
=
\prod_{i=2}^kF_i^{\varepsilon_i(n)}.
}
\tag{12.5}
\]

显然 \(d(n)\mid M_k\)。而且

\[
d(n)
=
2^n
\prod_{\varepsilon_i(n)=1}
\left(1+2^{-2^i}\right).
\tag{12.6}
\]

令

\[
C
=
\prod_{i=2}^{\infty}
\left(1+2^{-2^i}\right).
\]

因为

\[
\sum_{i=2}^{\infty}2^{-2^i}
<
\frac1{16}+\frac{1/256}{1-1/256}
=
\frac1{16}+\frac1{255}
<
\frac1{15},
\]

有

\[
1<\frac{d(n)}{2^n}<C<e^{1/15}<1.07.
\tag{12.7}
\]

更明确地，

\[
\frac{16}{C}
<
\frac{d(n+4)}{d(n)}
<
16C.
\]

由 \(C<1.07\)、\(16/1.07>14\) 与 \(16(1.07)<18\)，consecutive
denominators \(d(n),d(n+4)\) 满足统一 bounds

\[
\boxed{
14
<
\frac{d(n+4)}{d(n)}
<18.
}
\tag{12.8}
\]

特别地，gaps \(M_k/d(n)\) 严格递减且没有 large quotient jump。

### Theorem 12.1（bounded-jump low-overlap full-lcm family）

固定

\[
\frac12<\alpha<1
\]

并取所有充分大的 \(k\)，令

\[
n_k
=
4\left\lfloor\frac{\alpha S_k}{4}\right\rfloor.
\tag{12.9}
\]

执行 denominator sequence

\[
\boxed{
d(4),d(8),d(12),\ldots,d(n_k).
}
\tag{12.10}
\]

则：

1. 每个 denominator整除 \(M_k\)；
2. 所有 consecutive ratios位于 \((14,18)\)；
3. sequence length为 \(n_k/4=\Theta(\log M_k)=\Theta(\log D_k)\)；
4. final denominator \(D_k=d(n_k)\) 满足
   \[
   D_k=M_k^{\alpha+o(1)};
   \]
5. sequence内每个 stage \(n=2^i\) 的 denominator为 \(F_i\)，它是 effective且
   \[
   e=1;
   \]
6. sequence内所有其他 stages满足 \(r=1\)；
7. 在 stage \(n=2^k\) 已有
   \[
   \lambda=M_k,
   \]
   而由于 \(\alpha>1/2\)，sequence此后仍有 filler tail到达 \(D_k\)。

### Proof

Items 1--2由 (12.5)、(12.8) 直接成立。由 (12.6) 与
\(1<d(n)/2^n<C\)，

\[
\log M_k
=
S_k\log2+O(1)
\tag{12.11}
\]

与 \(n_k=\alpha S_k+O(1)\)，有

\[
\log D_k
=
n_k\log2+O(1)
=
\alpha\log M_k+O(1),
\]

证明 items 3--4。

若 sequence中的 \(n=2^i\)，binary expansion只有第 \(i\) bit，所以

\[
d(2^i)=F_i.
\]

此前所有 denominators只含 \(F_2,\ldots,F_{i-1}\)，而 Fermat numbers两两互素，
故 \(e=1\)、\(r=F_i\)。

若 sequence中的非幂次 \(n\) 满足

\[
2^i<n<2^{i+1},
\]

则 \(n\) 的 binary expansion只使用 indices不超过 \(i\)，且最高 bit \(i\) 已在
更早的 stage \(2^i\) 引入；所有更小 Fermat factors也已在各自的 \(2^t\) stage
引入。因此

\[
d(n)\mid\lambda_{\text{previous}},
\]

即 \(r=1\)。

到 \(n=2^k\) 时，全部 \(F_2,\ldots,F_k\) 已引入，故 lcm正是 \(M_k\)。最后，

\[
n_k-2^k
=
(2\alpha-1)2^k+O(1)
>
0
\]

对充分大 \(k\) 成立，因为 \(\alpha>1/2\)。事实上同一差值最终大于 \(4\)，所以
stage \(2^k+4\) 也被包含，full saturation后至少还有一个 genuine filler stage。
\(\square\)

### Arithmetic-only Fermat regression

取 \(k=4\)。此时

\[
M_4
=
17\cdot257\cdot65537
=
286331153,
\tag{12.12}
\]

而 stages \(n=4,8,12,16,20\) 给出

\[
(d(n))
=
(17,257,4369,65537,1114129).
\tag{12.13}
\]

`--ledger-only` 的 exact output中，cumulative lcm依次为

\[
17,\quad4369,\quad4369,\quad286331153,\quad286331153;
\tag{12.14}
\]

相应 \((e,r)\) 依次为

\[
(1,17),\quad(1,257),\quad(4369,1),\quad(1,65537),\quad(1114129,1).
\tag{12.15}
\]

所以 \(n=12,20\) 精确是 fillers，\(n=16\) 精确达到 full lcm，而三个 effective
stages的 overlap都等于 \(1\)。这个 regression不分配 \(286331153\)-bit residue
profile。

## 13. What this family proves and does not prove

Theorem 12.1 精确满足 CRT laboratory的正向 arithmetic interface：

\[
\boxed{
\begin{array}{c}
s=O(\log D),\qquad
d_{j+1}/d_j=\Theta(1),\\
\max_{r_j\ge2}e_j=1,qquad
\lambda\text{ 在 final scale之前达到 }M.
\end{array}
}
\tag{13.1}
\]

所以不存在只依靠 “large jump / large effective overlap / late lcm saturation” 的一般
CRT no-go theorem。

对 Theorem 6.1 的特定 Haar selector：

- effective stages有 \(e=1\)，式 (6.2) lower bound为零；其单-block word只有一个
  \(A\)，所以式 (6.6) 给出实际 selector cost严格小于 \(N\)；
- filler stages有 \(r=1\)，selector为 constant，cost为零；
- full saturation后 cumulative subgroup-invariant selector不再 nonconstant。

但这个 family仍不是正向 Shellsort bridge theorem。Section 7 的 \(M=6\) example已经
证明 full lcm不消灭 directed-cutoff fixed ideals。在 discovery的这一阶段，候选下一步
曾是对 Fermat-subset sequence本身研究：

1. 是否存在非-translation-invariant prefix-fixed bits产生 superlinear actual pass；
2. fillers是否形成另一种 hidden nested poset；
3. binary compaction rounding在 actual orbit中如何累积；
4. full permutations的 suffix rescue cost是否为 \(O(N\log M)\)。

这曾给出第一个正向 non-Euclidean arithmetic seed。Section 15 随后找到覆盖全部
components的 same-input obstruction，并推翻了它作为 actual bridge seed的地位。

## 14. Exact recursive tail after full-lcm saturation

Fermat construction还有一个比 arithmetic ledger更强的 exact self-similarity。为避免
歧义，把 (12.5) 在 modulus \(M_k\) 中构造的 divisor记为 \(d_k(n)\)，并约定

\[
d_{k-1}(0)=1.
\]

对任意 \(4\mid t\)、\(0\le t\le S_{k-1}\)，binary expansion没有跨越第 \(k\) bit，
所以

\[
\boxed{
d_k(2^k+t)
=
F_kd_{k-1}(t).
}
\tag{14.1}
\]

又因为 \(M_k=F_kM_{k-1}\)，相应 physical gap满足

\[
\boxed{
\frac{M_k}{d_k(2^k+t)}
=
\frac{M_{k-1}}{d_{k-1}(t)}.
}
\tag{14.2}
\]

特别地，full-lcm saturation stage \(n=2^k\) 的 gap本身就是 \(M_{k-1}\)，而其后
的 entire filler tail是 modulus \(M_{k-1}\) 上同一个 Fermat-subset bridge的 exact
prefix。

此前 \(n<2^k\) 的 denominators至多为 \(M_{k-1}\)，故其 gaps至少为

\[
\frac{M_k}{M_{k-1}}
=
F_k
>
M_{k-1},
\tag{14.3}
\]

其中最后一个不等式由 \(F_k=15M_{k-1}+2\) 得到。因此任意 amplitude-one
scale-\(M_{k-1}\) height-key permutation都被 saturation以前的全部 gaps固定。它可以
原封不动到达 (14.2) 的 recursive tail；top-\(M_k\) cumulative lcm已经等于 \(M_k\)
并不妨碍在较小 physical modulus上重新启动合法 height profiles。

若原 terminal exponent为 \(\alpha>1/2\)，令

\[
t_k=n_k-2^k.
\]

由 (12.4)、(12.9) 有

\[
\frac{t_k}{S_{k-1}}
=
2\alpha-1+o(1).
\tag{14.4}
\]

所以 saturation后的 tail是一个相对 exponent

\[
\boxed{
\beta=2\alpha-1
}
\tag{14.5}
\]

的 smaller Fermat bridge。Global \(r=1\) filler在这个 restarted coordinate中可以是
新的 effective stage。例如 \(t=2^i\) 引入 \(F_i\)，其 restarted overlap仍为 \(1\)。
对应 cumulative-Haar selector在每条 new chain中只有一个 \(1\)，single-block area
小于该 chain length；跨全部 chains与 aligned blocks后 actual cost小于 \(N\)。

这个 recursion同时排除了两个过快结论：

1. 不能从 global \(\lambda=M_k\) 推出 directed common image已经 mixed；
2. 也不能仅因存在 recursive profiles就推出 obstruction，因为所有 restarted pure-Haar
   effective stages仍只有 \(O(N)\) actual cost。

在 Section 15 的 component cut被发现以前，Fermat seed的候选下一验收量可在
recursive physical scales上定义如下。令
\(G=M_{k-1}\)，并令 \(P_t\) 是 gaps
\(G/d_{k-1}(0),G/d_{k-1}(4),\ldots,G/d_{k-1}(t)\) 生成的 directed residue
poset。对下一 gap \(h=G/d_{k-1}(t+4)\)，研究

\[
\boxed{
\mathcal J_{k,t}
:=
\max_{z\in\operatorname{Id}(P_t)}I_h(z).
}
\tag{14.6}
\]

每个 ideal都通过 scale-\(G\) height-key construction给出同一个可达 input，且 aligned
identity为

\[
\kappa_h(x_z^{(G)})
=
\frac NG I_h(z).
\tag{14.7}
\]

若 \(\mathcal J_{k,t}=O(G)\) uniform成立，则 pure bits在每个 recursive cell只有
\(O(N)\) moves，下一步才是 integer heights、rounding与 full-permutation
amortization；若某个参数化 cell满足
\(\mathcal J_{k,t}=\omega(G\log M_k)\)，则 (14.7) 直接给出 same-input
\(\omega(N\log M_k)\) obstruction。Section 15 已解析证明最后一个 effective cell
满足后一情形，所以这个一般 recursive DP不再执行。

## 15. Component-entropy cut supersedes the recursive ideal DP

Section 6 的 selector只在一个旧 component上取 one。Directed ideal maximum允许对
全部旧 components独立赋 bits；这会恢复 Section 6 在 \(e=1\) endpoint遗漏的二次
cross-component area。

### Theorem 15.1（component-random-cut actual witness）

固定任意 stage，记

\[
\lambda
=
\operatorname{lcm}(d_1,\ldots,d_{j-1}),
\qquad
q=\frac M\lambda,
\tag{15.1}
\]

以及

\[
d=d_j,
\qquad
h=\frac Md,
\qquad
e=\gcd(d,\lambda),
\qquad
r=\frac de.
\tag{15.2}
\]

对 aligned cutoff \(N=KM\)，存在一个 amplitude-one height-key permutation
\(x_z^{(M)}\)，它被 top anchor与前 \(j-1\) 个 bridge passes全部固定，并满足

\[
\boxed{
I_h(z)
\ge
\frac M8(d-e),
\qquad
\kappa_h(x_z^{(M)})
\ge
\frac N8(d-e).
}
\tag{15.3}
\]

若 stage effective，即 \(r\ge2\)，则

\[
\boxed{
\kappa_{M/d}(x_z^{(M)})
\ge
\frac{Nd}{16}.
}
\tag{15.4}
\]

### Proof

每个 earlier denominator \(d_i\) 整除 \(\lambda\)，所以对应 physical gap为

\[
\frac M{d_i}
=
q\frac{\lambda}{d_i}.
\tag{15.5}
\]

因此旧 directed poset的所有 edges都留在固定的 residue class modulo \(q\) 中。对
每个 \(a\in\{0,\ldots,q-1\}\) 独立取 fair bit \(W_a\)，并定义

\[
\boxed{
z_x=W_{x\bmod q}.
}
\tag{15.6}
\]

沿每条旧 edge两端 bits相等，所以任意 realization都同时满足全部 earlier fixedness
inequalities。Amplitude one又保证 top-anchor fixedness。因此每个 realization都给出
same-input、prefix-fixed height-key permutation。

考虑一条 new \(h\)-chain在单个 \(M\)-block中的 \(d\) 个 residues。它访问的不同
old components数为

\[
\frac q{\gcd(q,h)}
=
\frac{M/\lambda}{M/\operatorname{lcm}(\lambda,d)}
=
\frac d{\gcd(d,\lambda)}
=
r,
\tag{15.7}
\]

且每个 component恰出现 \(e\) 次。全部 earlier--later position pairs有
\(\binom d2\) 个；其中同 component pairs恰有 \(r\binom e2\) 个。其余 pairs的
两个 component bits独立，并以概率 \(1/4\) 形成 `0-before-1`。所以

\[
\begin{aligned}
\mathbb E I_{\rm chain}
&=
\frac14
\left[
\binom d2-r\binom e2
\right]\\
&=
\frac18de(r-1).
\end{aligned}
\tag{15.8}
\]

共有 \(h=M/d\) 条 chains，故

\[
\boxed{
\mathbb E I_h(z)
=
\frac M8e(r-1)
=
\frac M8(d-e).
}
\tag{15.9}
\]

至少一个 realization不低于期望。Aligned amplitude-one identity再给

\[
\kappa_h(x_z^{(M)})
=
\frac NM I_h(z),
\tag{15.10}
\]

证明 (15.3)。若 \(r\ge2\)，则 \(e=d/r\le d/2\)，代入即得 (15.4)。
\(\square\)

### Deterministic selector

随机性只用于存在性。令 \(C_{ab}\) 计数所有 new chains中 component \(a\) 的位置
严格早于不同 component \(b\) 的 position pairs，则目标函数是

\[
I_h(W)
=
\sum_{a\ne b}C_{ab}(1-W_a)W_b.
\tag{15.11}
\]

按 \(a=0,1,\ldots,q-1\) 依次决定 \(W_a\)，每次在 \(0,1\) 中选择使剩余 fair
bits条件期望不下降的值，tie时取 \(0\)。最终得到 lexicographically first
conditional-expectation selector，并仍满足 (15.3)。这不搜索 denominator words，
也不需要随机算法。

### Corollary 15.2（Fermat family fails before its recursive tail）

在 Theorem 12.1 的 stage \(d=F_i\) 处，旧 lcm只含此前 Fermat factors，故
\(e=1\)。Theorem 15.1 给出

\[
\kappa_{M_k/F_i}(x_i)
\ge
\frac N8(F_i-1).
\tag{15.12}
\]

特别在 full-lcm stage \(i=k\)，

\[
M_{k-1}=\frac{F_k-2}{15},
\qquad
M_k=F_kM_{k-1}<\frac{F_k^2}{15}.
\tag{15.13}
\]

所以 \(F_k>\sqrt{15M_k}\)，并对充分大 \(k\) 有

\[
\boxed{
\kappa_{M_{k-1}}(x_k)
\ge
\frac N8(F_k-1)
\ge
\frac{\sqrt{15}}{16}N\sqrt{M_k}
=
\omega(N\log M_k).
}
\tag{15.14}
\]

同一个 input被 saturation以前的全部 passes固定。因此 Section 14 的 exact recursion
仍正确，但已不再是判定 Fermat bridge的下一步；该 family在进入 recursive tail前已被
单次 actual pass击穿。

### Theorem 15.3（scale-sparse CRT no-go）

固定 \(\alpha>0\)、\(\rho>1\) 与整数 \(B\ge1\)。考虑 terminal denominator

\[
D=d_s=M^\alpha,
\tag{15.15}
\]

并假设每个 multiplicative band

\[
[\rho^u,\rho^{u+1})
\tag{15.16}
\]

至多含 \(B\) 个 effective denominators；允许任意数量的 \(r_j=1\) fillers。令

\[
E=\max\{d_j:r_j\ge2\}.
\tag{15.17}
\]

则对充分大 \(M\)，

\[
\boxed{
E
\ge
\exp\left(
\sqrt{\frac{\alpha\log\rho}{2B}\log M}
\right).
}
\tag{15.18}
\]

因此 bridge rescue supremum满足

\[
\boxed{
\mathscr B_N(M,m)
\ge
\frac N{16}
\exp\left(
\sqrt{\frac{\alpha\log\rho}{2B}\log M}
\right)
=
\omega(N\log M).
}
\tag{15.19}
\]

### Proof

设 effective stages数为 \(J\)。Band occupancy给

\[
J
\le
B\left(1+\frac{\log E}{\log\rho}\right).
\tag{15.20}
\]

Fillers不改变 lcm，而 \(D=d_s\mid\lambda_s\)。故

\[
D
\le
\lambda_s
=
\prod_{r_j\ge2}\frac{d_j}{e_j}
\le
\prod_{r_j\ge2}d_j
\le
E^J.
\tag{15.21}
\]

写 \(x=\log E\)，得到

\[
\alpha\log M
\le
Bx+\frac B{\log\rho}x^2.
\tag{15.22}
\]

对充分大 \(M\)，必有 \(x\ge\log\rho\)，从而右侧至多
\(2Bx^2/\log\rho\)。这证明 (15.18)。在达到 \(E\) 的 effective stage应用
(15.4)，即得 (15.19)。\(\square\)

这里的假设是 fixed-band effective sparsity。仅有 adjacent-ratio upper bound并不自动
推出 (15.16)；若再有相邻 effective denominators的固定下分离，或直接假设每 band
只有 \(O(1)\) 个 effective stages，则 theorem适用。

## 16. Exact survivor after the component obstruction

若目标 worst-case bridge cost至多为 \(CN\log M\)，Theorem 15.1强迫每个 effective
stage满足

\[
d_j\le16C\log M.
\tag{16.1}
\]

令 \(L=\lfloor16C\log M\rfloor\)。全部 lcm growth必须在 denominators不超过 \(L\)
时完成，因而

\[
\boxed{
D
\mid
\lambda_*
\mid
\operatorname{lcm}(1,2,\ldots,L).
}
\tag{16.2}
\]

又由 \(D\le\prod_{\mathrm{effective}}d_j\le L^J\)，fixed-power \(D=M^\alpha\)
至少要求

\[
\boxed{
J
\ge
\frac{\alpha\log M}{\log L}
=
\Omega\left(\frac{\log M}{\log\log M}\right)
}
\tag{16.3}
\]

个小 effective denominators。这些 stages必须密集集中在 top physical band
\(h\ge M/L\)，随后才可能用 \(r_j=1\) divisor fillers下降到 terminal denominator。

所以一般 recursive Fermat ideal DP已停止。CRT class唯一准确 survivor是

\[
\boxed{
\text{early smooth saturation}
+
\text{scale-dense effective burst}
+
\text{later redundant fillers}.
}
\tag{16.4}
\]

下一未编号 laboratory应以

\[
\Lambda_L=\operatorname{lcm}(1,2,\ldots,L),
\qquad
L\asymp\log M
\tag{16.5}
\]

为 arithmetic seed，研究同一个 actual input在
\(\Omega(\log M/\log\log M)\) 个密集 effective passes中的累计 component entropy。
不能相加不同 stages的 maxima；这里才第一次真正需要 suffix-aware same-orbit
amortization。仍不启动 random-band或 generic ideal-cut search。
