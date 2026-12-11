# Apéry-staircase obstruction to shallow Euclidean bridges

## 1. Main result

第 78 篇关闭了所有下降穿过 $$\sqrt M$$ 的 Euclidean remainder bridges，但没有覆盖

$$m=M^\theta, \qquad \frac12<\theta<1, \qquad\text{(1.1)}$$

这类 shallow anchor transitions。本篇关闭这个 loophole。

局部新定理是：对 Euclidean cell

$$U=aV+R, \qquad a\ge1, \qquad 0<R<V, \qquad \gcd(U,V)=1, \qquad\text{(1.2)}$$

若

$$L=\left\lfloor\frac MV\right\rfloor$$

满足

$$48(a+1)\le L\le V, \qquad\text{(1.3)}$$

则 top-modulus truncated semigroup poset中存在一个显式 legal bit ideal $$z$$，使

$$\boxed{ I_R(z) \ge \frac{VL^2}{32768(a+1)^2} \ge \frac{M^2}{131072(a+1)^2V}. } \qquad\text{(1.4)}$$

这个 witness不是单个 Frobenius-bulk principal ideal，而是一个 global
Apéry staircase。它把 shallow poset 的 $$\Theta(V/L)$$ 个 strips同时利用起来，每个
strip贡献 $$\Theta(L^3)$$ private same-$$R$$ pairs，总计

$$\Theta\left(\frac VL L^3\right) = \Theta(VL^2) = \Theta\left(\frac{M^2}{V}\right). \qquad\text{(1.5)}$$

与三次 block-reversal transport分情况组合后，得到 shallow bridge theorem：令

$$D=\frac Mm.$$

对第 74 篇的 anchor interface，存在绝对 $$D_0$$，使所有 $$D\ge D_0$$、所有未下降
穿过 $$\sqrt M$$ 的 Euclidean remainder ladders满足

$$\boxed{ \mathscr B_N(M,m) \ge \frac{1}{1048576} N D^{1/5}. } \qquad\text{(1.6)}$$

因此第 78 篇与本篇合起来，对所有固定 $$0<\theta<1$$ 排除
$$m=M^\theta$$ 的 Euclidean anchor transition：

$$\boxed{ \mathscr B_N(M,M^\theta) = \omega(N\log M). } \qquad\text{(1.7)}$$

本篇不排除 $$M/m$$ 只以 polylogarithmic rate增长的 transitions，也不排除 genuinely
non-Euclidean bridges。

## 2. Complete bridge interface

考虑严格递减 block

$$\mathcal A_M \;\Vert\; g_1,g_2,\ldots,g_s \;\Vert\; \mathcal A_m. \qquad\text{(2.1)}$$

Top anchor的 gaps全部至少为 $$M$$。Bridge满足

$$M=g_0>g_1>\cdots>g_s \qquad\text{(2.2)}$$

与 exact Euclidean recurrence

$$g_{k-1}=a_k g_k+g_{k+1}, \qquad a_k\ge1, \qquad 1\le k<s, \qquad\text{(2.3)}$$

并假设 $$\gcd(g_0,g_1)=1$$。Terminal anchor使用第 74 篇的 exact band与 softness：

$$\boxed{ \mathcal A_m\subset[m,2m), \qquad \mathcal F_N^*(\mathcal A_m)<3Nm. } \qquad\text{(2.4)}$$

完整 schedule严格递减，所以 $$g_s$$ 大于 terminal-anchor gaps，特别地

$$g_s>m. \qquad\text{(2.5)}$$

仍取 aligned cutoff

$$N=KM, \qquad K\ge2. \qquad\text{(2.6)}$$

定义

$$\mathscr B_N(M,m) := \sup_{x\in\mathrm{Fix}(\mathcal A_M)} C_{\mathrm move} \left( x; g_1,\ldots,g_s\Vert\mathcal A_m \right). \qquad\text{(2.7)}$$

## 3. Three transport interfaces

第 78 篇的 scale-$$G$$ block-reversal witness满足：若此前 prefix gaps全部至少为
$$G$$，则存在 prefix-fixed $$x_G$$ 使

$$\mathcal F(x_G)\ge\frac18NG. \qquad\text{(3.1)}$$

若后续全部 gaps至多为 $$H$$，最终输出 footrule至多 $$3Nm$$，则

$$\boxed{ C_{\mathrm move} \ge \frac{NG}{16H} - \frac{3Nm}{2H}. } \qquad\text{(3.2)}$$

对 internal Euclidean cell $$U=aV+R$$，这给出两个 bounds：

$$\boxed{ \mathscr B_N(M,m) \ge \frac N{16}a-\frac32N } \qquad\text{(3.3)}$$

与

$$\boxed{ \mathscr B_N(M,m) \ge \frac N{16}\frac VR-\frac32N. } \qquad\text{(3.4)}$$

本篇还需要 bridge末端到 terminal anchor 的第三个 interface。在执行 $$g_s=R$$
以后取 scale-$$R$$ block reversal。Terminal anchor全部 gaps小于 $$2m$$，所以

$$\boxed{ \mathscr B_N(M,m) \ge \frac N{32}\frac Rm-\frac34N. } \qquad\text{(3.5)}$$

式 (3.3)--(3.5) 可以使用不同 inputs；后文只在互斥 parameter cases中选择一个，
不会跨 inputs 相加 costs。

## 4. Truncated semigroup ideal-cut interface

对 (1.2) 令

$$S=\langle U,V\rangle.$$

在 cutoff $$[0,M)$$ 上定义

$$r\preceq_S s \iff s-r\in S, \qquad\text{(4.1)}$$

并令 $$\mathrm{Id}_M(S)$$ 为全部 order-reversing bits：

$$z_s\le z_r \qquad (r\preceq_S s). \qquad\text{(4.2)}$$

对 $$z\in\mathrm{Id}_M(S)$$，定义

$$I_R(z) = \sum_{b=0}^{R-1} \mathrm{card}\left\{ r<s<M: r\equiv s\equiv b\pmod R, \ z_r=0, \ z_s=1 \right\}. \qquad\text{(4.3)}$$

第 77 篇已经证明 exact identity

$$\boxed{ \kappa_R(x_z^{(M)}) = K I_R(z) = \frac NM I_R(z). } \qquad\text{(4.4)}$$

它计数真实 permutation moves，不是 threshold relaxation。

## 5. Apéry coordinates and exact legality

由 $$\gcd(V,R)=1$$，每个整数 $$r$$ 唯一写成

$$\boxed{ r=bV+cR, \qquad b\in\mathbb Z, \qquad 0\le c<V. } \qquad\text{(5.1)}$$

令

$$f(b,c)=b-ac. \qquad\text{(5.2)}$$

在非 wrap coordinates中，$$+V,+U,+R$$ 分别把 $$f$$ 变成

$$f+1, \qquad f, \qquad f-a. \qquad\text{(5.3)}$$

考虑整数 thresholds

$$\tau_0\ge\tau_1\ge\cdots\ge\tau_{V-1}, \qquad \tau_0-\tau_{V-1}\le U, \qquad\text{(5.4)}$$

并定义

$$\boxed{ z_{bV+cR} = \mathbf1_{\{b-ac\le\tau_c\}} } \qquad\text{(5.5)}$$

对所有位于 $$[0,M)$$ 的 residues。

### Lemma 5.1（staircase legality）

式 (5.4)--(5.5) 定义一个 $$\mathrm{Id}_M(\langle U,V\rangle)$$
中的 bit profile。

### Proof

沿 $$+V$$，target shear为 $$f+1$$，所以 target one蕴含 source one。沿非 wrap
的 $$+U$$，shear不变，而 $$\tau_{c+1}\le\tau_c$$。当 $$c=V-1$$ 时，canonical
wrap为

$$(b,V-1)\overset{+U}{\longmapsto}(b+a+R,0),$$

target shear等于 $$f+U$$。若 target one，则

$$f\le\tau_0-U\le\tau_{V-1},$$

故 source仍为 one。两个 generators均满足 (4.2)，其 closure亦然。$$\square$$

## 6. The explicit shallow staircase

令

$$L=\left\lfloor\frac MV\right\rfloor, \qquad p=\left\lfloor\frac{L}{8(a+1)}\right\rfloor. \qquad\text{(6.1)}$$

假设 (1.3)，所以 $$p\ge6$$ 且 $$2p\le V$$。把 $$c$$-axis分成长度 $$p$$
的 full strips。对

$$c_0=p\left\lfloor\frac cp\right\rfloor$$

定义

$$\boxed{ \tau_c = -\left\lfloor\frac{c_0U}{V}\right\rfloor. } \qquad\text{(6.2)}$$

它整体非增，而且最后一个 strip起点 $$c_*<V$$，故

$$\tau_0-\tau_{V-1} = \left\lfloor\frac{c_*U}{V}\right\rfloor <U. \qquad\text{(6.3)}$$

Lemma 5.1 因而适用。

固定 full strip $$c_0\le c_0+t<c_0+p$$，并令

$$\ell_0 = -\left\lfloor\frac{c_0R}{V}\right\rfloor. \qquad\text{(6.4)}$$

由 $$U=aV+R$$，式 (5.5) 在该 strip内精确化为

$$\boxed{ z_{bV+(c_0+t)R} = \mathbf1_{\{b\le\ell_0+at\}}. } \qquad\text{(6.5)}$$

取

$$n_-=left\lceil\frac p3\right\rceil, \qquad n_+=\left\lfloor\frac{2p}{3}\right\rfloor \qquad\text{(6.6)}$$

以及整数 interval

$$\ell_0+a(n_--1)+1 \le b\le \ell_0+an_+. \qquad\text{(6.7)}$$

对每个这样的 $$b$$，bits沿固定 same-$$R$$ chain具有

$$\underbrace{0,\ldots,0}_{n(b)} \underbrace{1,\ldots,1}_{p-n(b)}, \qquad n_-\le n(b)\le n_+. \qquad\text{(6.8)}$$

需要核对这些 endpoints没有离开 cutoff。Column $$c$$ 的最小 $$b$$ 为

$$\ell_c=-\left\lfloor\frac{cR}{V}\right\rfloor$$

且至少含 $$L$$ 个 points。当 $$c=c_0+t$$ 时，

$$\ell_0-t\le\ell_c\le\ell_0. \qquad\text{(6.9)}$$

式 (6.7) 高于所有 lower boundaries；其上端至多为
$$\ell_0+2ap/3$$。又

$$\frac{2ap}{3}+p<L \qquad\text{(6.10)}$$

由 (6.1) 成立，所以它也低于所有 upper boundaries。

式 (6.7) 含至少 $$p/4$$ 个 $$b$$-values；每个固定 $$b$$ 又至少有
$$p/3$$ 个 zeros与 $$p/3$$ 个 later ones。因此每个 full strip贡献至少

$$\frac{p^3}{64} \qquad\text{(6.11)}$$

个 same-$$R$$ pairs。不同 strips与不同 $$b$$-coordinates由 (5.1) 的唯一性给出
不同 endpoint pairs。

## 7. Shallow ideal-cut theorem

### Theorem 7.1

在 (1.2)--(1.3) 下，式 (5.5)、(6.2) 的显式 profile满足 (1.4)。

### Proof

Full strips 数

$$q=\left\lfloor\frac Vp\right\rfloor \ge \frac{V}{2p}.$$

由 (6.11)，

$$I_R(z) \ge q\frac{p^3}{64} \ge \frac{Vp^2}{128}. \qquad\text{(7.1)}$$

因为 $$L/(8(a+1))\ge6$$，

$$p\ge\frac{L}{16(a+1)}.$$

故

$$I_R(z) \ge \frac{VL^2}{32768(a+1)^2}.$$

又 $$M/V<L+1\le2L$$，所以 $$VL^2\ge M^2/(4V)$$。这给出
(1.4)。$$\square$$

### Corollary 7.2（actual moves）

在相同条件下，aligned height-key permutation满足

$$\boxed{ \kappa_R(x_z^{(M)}) \ge \frac{1}{131072(a+1)^2} N\frac MV. } \qquad\text{(7.2)}$$

## 8. Short ladders

在处理一般 shallow ladder之前，先排除没有 internal last-two cell 的端点。

### 8.1 No bridge gap

若 $$s=0$$，scale-$$M$$ block reversal直接面对 terminal gaps $$<2m$$，由 (3.2)

$$\mathscr B_N(M,m) \ge \frac{N}{32}\frac Mm-\frac34N. \qquad\text{(8.1)}$$

### 8.2 One bridge gap

若 $$s=1$$，令 $$R=g_1$$。两个 ratios满足

$$\frac MR\frac Rm=D.$$

至少一个不小于 $$D^{1/2}$$。前者由 scale-$$M$$ 到 $$R$$ transport收费，后者由
(3.5) 收费。因此

$$\mathscr B_N(M,m) = \Omega(ND^{1/2})-O(N). \qquad\text{(8.2)}$$

### 8.3 Two bridge gaps

若 $$s=2$$，写 $$V=g_1,R=g_2$$。三个 ratios满足

$$\frac MV\frac VR\frac Rm=D.$$

至少一个不小于 $$D^{1/3}$$，分别由 scale-$$M$$、scale-$$V$$ 或 scale-$$R$$
transport收费。所以

$$\mathscr B_N(M,m) = \Omega(ND^{1/3})-O(N). \qquad\text{(8.3)}$$

这里没有在 endpoint非法调用 Theorem 7.1。

## 9. Arbitrary shallow Euclidean ladders

### Theorem 9.1（shallow Euclidean bridge no-go）

在 Section 2 的 interface下，假设

$$g_s>\sqrt M. \qquad\text{(9.1)}$$

存在绝对常数 $$D_0$$，使所有 $$D=M/m\ge D_0$$ 都满足

$$\boxed{ \mathscr B_N(M,m) \ge \frac{1}{1048576} ND^{1/5}. } \qquad\text{(9.2)}$$

### Proof

Sections 8.1--8.3 已处理 $$s\le2$$。以下设 $$s\ge3$$，并写最后一个 cell为

$$U=g_{s-2}, \qquad V=g_{s-1}, \qquad R=g_s, \qquad U=aV+R. \qquad\text{(9.3)}$$

取

$$B=D^{1/5}. \qquad\text{(9.4)}$$

若以下任一个成立：

$$a\ge B, \qquad \frac VR\ge B, \qquad \frac Rm\ge B, \qquad\text{(9.5)}$$

则分别由 (3.3)、(3.4)、(3.5) 得到 $$\Omega(NB)-O(N)$$。增大绝对
$$D_0$$ 后，这些 bounds均强于 (9.2)。

剩下 balanced regime

$$a<B, \qquad \frac VR<B, \qquad \frac Rm<B. \qquad\text{(9.6)}$$

因为

$$D = \frac MV\frac VR\frac Rm,$$

有

$$\frac MV > \frac{D}{B^2} = D^{3/5}. \qquad\text{(9.7)}$$

令 $$L=\lfloor M/V\rfloor$$。对充分大的 $$D$$，

$$L \ge \frac12D^{3/5} \ge 48(a+1), \qquad\text{(9.8)}$$

因为 $$a+1\le2B=2D^{1/5}$$。另一方面，(9.1) 给出

$$V>R>\sqrt M,$$

所以

$$L<\frac MV<V. \qquad\text{(9.9)}$$

Theorem 7.1 的全部条件满足。

第 77 篇的 last-two semigroup lemma给出

$$\langle g_1,\ldots,g_{s-1}\rangle = \langle U,V\rangle. \qquad\text{(9.10)}$$

所以 staircase profile固定此前整个 bridge prefix；amplitude-one height key又自动被
top anchor固定。由 Corollary 7.2、(9.7) 与 $$(a+1)^2\le4B^2$$：

$$\begin{aligned} \mathscr B_N(M,m) &\ge \kappa_R(x_z^{(M)})\\ &\ge \frac{N}{131072(a+1)^2} \frac MV\\ &> \frac{N}{524288} \frac{D}{B^4}\\ &= \frac{N}{524288}D^{1/5}. \end{aligned} \qquad\text{(9.11)}$$

为 floors与统一 finite threshold留一倍余量，即得 (9.2)。$$\square$$

## 10. Combining the deep and shallow theorems

第 78 篇证明：若

$$g_s\le\sqrt M,$$

则

$$\mathscr B_N(M,m) \ge \frac1{65536}NM^{1/20} \qquad\text{(10.1)}$$

对所有充分大 $$M$$ 成立。Theorem 9.1 处理互补的 $$g_s>\sqrt M$$ case。因此：

### Theorem 10.1（all fixed-power Euclidean anchor transitions fail）

固定 $$0<\theta<1$$ 并取

$$m=M^\theta.$$

在 Section 2 的 interface下，任意 Euclidean remainder bridge满足

$$\boxed{ \mathscr B_N(M,M^\theta) \ge cN \min\left\{ M^{1/20}, M^{(1-\theta)/5} \right\} = \omega(N\log M) } \qquad\text{(10.2)}$$

对所有充分大的 aligned parameters成立，其中 $$c>0$$ 为绝对常数。

所以 power-spaced dense anchors之间的 sparse bridge不能是任何 exact Euclidean
remainder ladder，无论 partial quotients bounded、unbounded、regular、irregular或
依赖 $$M$$。

## 11. Why the private-zero problem disappears

原先的候选 proof试图 union $$\Theta(V/L)$$ 个 translated reflected principal
ideals。这会产生一个真实风险：后加入的 apex可能把先前 private pair的 zero endpoint
吞进 ideal。

Apéry staircase不做这种 union。全部 bits由同一个 global threshold sequence
$$\tau_c$$ 定义。每个 strip中的 private rectangle是在最终 profile上直接验证的；
式 (6.7)--(6.10) 同时证明：

1. zero与one endpoints都在 cutoff内；
2. zero endpoints在最终 staircase中仍为零；
3. one endpoints在最终 staircase中为一；
4. 每个 pair严格沿正 $$R$$-direction；
5. 不同 strips的 canonical coordinates不重合。

所以 private-zero preservation不再是额外 packing lemma，而是 global staircase
construction的直接性质。

## 12. Diagnostics and reproducibility

工具
[shell_sort_euclidean_shear_bridge.py](../../tools/shell_sort_euclidean_shear_bridge.py)
新增

```text
--shallow-cell M,U,V
```

接口。它：

- 直接构造式 (6.2) 的 staircase bits；
- 检查 $$U,V$$-prefix legality；
- 计算 exact $$I_R$$；
- 检查 exact area不低于 printed private-rectangle count；
- 输出 aligned actual moves $$K I_R$$。

它不搜索 schedules或 adversaries。Self-test包含 $$a=1,2,3$$ 三个 shallow cells。

示例：

```text
python -B tools/shell_sort_euclidean_shear_bridge.py \
  --shallow-cell 13100,212,131 --blocks 2
```

输出：

```text
legal_for_cell=true
strip_width=6
staircase_area=795
proof_area_lower_bound=252
moves=1590
```

有限程序只作 exact construction regression；Theorems 7.1、9.1 与 10.1 均为解析
证明。

当前工具 SHA-256 为
`6194C915ADF6A32E91E819A0E2194F03808F9E8D1393023D26674666CDDDBD61`。

## 13. Route boundary after Report 79

Reports 76--79 现在依次关闭：

1. nested-divisor bridges；
2. bounded-quotient Euclidean bridges穿过 $$\sqrt M$$ 的情形；
3. arbitrary-quotient Euclidean bridges穿过 $$\sqrt M$$ 的情形；
4. Euclidean fixed-power shallow transitions。

准确剩余空间是：

$$\boxed{ \begin{array}{c} \text{genuinely non-Euclidean sparse transport bridges；}\\ \text{或 }M/m\text{ 仅以 polylogarithmic rate增长的 near-anchor transitions。} \end{array} } \qquad\text{(13.1)}$$

本篇没有证明所有 sparse bridges失败，也没有证明标准 fixed-gap Shellsort 不可能达到
worst-case $$O(N\log N)$$。但它已经完整关闭 power-spaced anchor blueprint中的
Euclidean remainder survivor；下一步才有理由研究 genuinely non-Euclidean geometry。

后续第 80 篇已处理第一个 genuinely non-Euclidean laboratory：component-entropy
witness关闭全部 fixed-power scale-sparse CRT divisor bridges。仍开放的是 scale-dense
early smooth saturation，以及不具有 CRT divisor结构的其他 non-Euclidean bridges。
