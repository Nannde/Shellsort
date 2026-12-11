# Transport--principal-ideal dichotomy for arbitrary Euclidean bridges

## 1. 结论与边界

第 77 篇对 bounded partial quotients证明：任何穿过 $$\sqrt M$$ 的 Euclidean
remainder bridge 都保留一个 top-modulus reflected principal ideal，并在 crossing
pass产生 $$\Omega_A(N\sqrt M)$$ actual moves。本篇去掉全部 quotient bound。

主结论是：

$$\boxed{ \text{任意穿过 }\sqrt M\text{ 的 Euclidean remainder bridge 都满足} \quad \mathscr B_N(M,m) \ge c\,NM^{1/20}-O_{A_0}(N). } \qquad\text{(1.1)}$$

这里 partial quotients可以：

- bounded 或 unbounded；
- periodic、aperiodic 或完全 nonstationary；
- 依赖 $$M$$；
- 由 randomized rule选择后固定下来；
- 偶尔出现任意大的 quotient jump。

本篇不覆盖不穿过 $$\sqrt M$$ 的 shallow transitions。例如

$$m=M^\theta, \qquad \frac12<\theta<1 \qquad\text{(1.2)}$$

时，一个单独 bridge可能在到达 square-root band之前已经结束。本篇也不覆盖不满足
exact Euclidean remainder recurrence 的 genuinely non-Euclidean shears。

证明仍在 aligned cutoff

$$N=KM, \qquad K\ge2 \qquad\text{(1.3)}$$

上给出参数化 same-input witnesses。这已经足以否定要求对所有 $$N$$ uniform 成立的
bridge rescue theorem；不声称已优化任意 $$N\bmod M$$ boundary。

## 2. Arbitrary Euclidean bridge interface

考虑完整严格递减 block：

$$\mathcal A_M \;\Vert\; g_1,g_2,\ldots,g_s \;\Vert\; \mathcal A_m. \qquad\text{(2.1)}$$

Top anchor满足

$$\mathcal A_M\subset[M,\infty). \qquad\text{(2.2)}$$

Bridge gaps满足

$$M=g_0>g_1>\cdots>g_s, \qquad \gcd(g_0,g_1)=1, \qquad\text{(2.3)}$$

以及 exact Euclidean recurrence

$$\boxed{ g_{k-1}=a_k g_k+g_{k+1}, \qquad a_k\in\mathbb Z_{\ge1}, \qquad 1\le k<s. } \qquad\text{(2.4)}$$

不对 $$a_k$$ 作上界。Terminal scale满足

$$m\le g_s\le\sqrt M. \qquad\text{(2.5)}$$

Terminal anchor的全部 gaps因完整 schedule严格递减而小于 $$g_s$$，并满足 uniform
softness

$$\boxed{ \mathcal F_N^*(\mathcal A_m) \le A_0Nm. } \qquad\text{(2.6)}$$

定义 bridge--terminal rescue cost

$$\boxed{ \mathscr B_N(M,m) := \sup_{x\in\mathrm{Fix}(\mathcal A_M)} C_{\mathrm move} \left( x; g_1,\ldots,g_s\Vert\mathcal A_m \right). } \qquad\text{(2.7)}$$

不同 cases可以选择不同的 $$x$$；证明只对同一个 supremum取 lower-bound maximum，
不会把不同 inputs 的 moves相加。

## 3. 两个既有 exact interfaces

### Lemma 3.1（block-reversal dirty fixed point）

若一个已执行 prefix的全部 gaps至少为 $$G$$，且 $$N\ge2G$$，则存在

$$x_G\in\mathrm{Fix}(P)$$

满足

$$\boxed{ \mathcal F(x_G) \ge \frac18NG. } \qquad\text{(3.1)}$$

这里不要求 prefix中恰好出现 gap $$G$$。按

$$i=r+\ell G \longmapsto (\ell,-r)$$

排序 positions即可；任何 prefix edge长度至少为 $$G$$，所以 target coarse block
严格更晚。

### Lemma 3.2（bounded-gap suffix transport）

若 suffix的全部 gaps至多为 $$H$$，并把 $$x$$ 变为 $$y$$，则

$$\boxed{ C_{\mathrm move} \ge \frac{\mathcal F(x)-\mathcal F(y)}{2H}. } \qquad\text{(3.2)}$$

理由是一次 distance-$$h$$ swap满足

$$|\Delta\mathcal F|\le2h\le2H.$$

因此，若当前 prefix的全部 gaps至少为 $$G$$，剩余 suffix最大 gap为 $$H$$，并最终
执行 terminal anchor，则 (2.6) 给出

$$\boxed{ \mathscr B_N(M,m) \ge \frac{NG}{16H} - \frac{A_0Nm}{2H}. } \qquad\text{(3.3)}$$

这些是第 76 篇使用的同一 block-reversal transport interfaces。

## 4. 第 77 篇 principal cell theorem 的 uniform-readable form

考虑一个 coprime Euclidean cell

$$U=aV+R, \qquad a\ge1, \qquad 0<R<V. \qquad\text{(4.1)}$$

令

$$S=\langle U,V\rangle, \qquad z_r=\mathbf1_{\{M-1-r\in S\}}. \qquad\text{(4.2)}$$

若 $$a\le A$$ 且

$$M\ge\delta V^2, \qquad\text{(4.3)}$$

第 77 篇的 explicit integer box给出

$$\boxed{ I_R(z) \ge \frac18 \left( \min\left\{ \frac18, \frac{\delta}{8(A+1)} \right\} \right)^3 V^3, } \qquad\text{(4.4)}$$

只要

$$cV\ge2, \qquad c=min\left\{ \frac18, \frac{\delta}{8(A+1)} \right\}. \qquad\text{(4.5)}$$

这不是隐藏的 $$O_{A,\delta}$$-constant。Proof逐项取

$$L=\lfloor cV\rfloor$$

并构造：

$$V-4L\le i<V-3L, \qquad aL\le j<2aL, \qquad 0\le x<L.$$

对应 hole 与 semigroup element满足

$$t=UV-iU-jV, \qquad t'=xU+\bigl(a(V-i-x)-j\bigr)V,$$

以及

$$\boxed{ t-t'=(V-i-x)R. } \qquad\text{(4.6)}$$

所以 (4.4) 可以对每个具体 $$M$$ 代入随 $$M$$ 变化的显式 $$A,\delta$$，只需重新
核对 (4.5)。本篇不会把固定参数 asymptotic statement非法当作 uniform theorem；
而是直接使用其 printed box与 nonempty condition。

在 aligned cutoff $$N=KM$$ 上，第 77 篇的 actual identity为

$$\boxed{ \kappa_R(x_z^{(M)}) = K I_R(z). } \qquad\text{(4.7)}$$

## 5. 第一次穿过 square-root scale

令 $$j$$ 是第一个满足

$$g_j\le\sqrt M \qquad\text{(5.1)}$$

的 index。

若 $$j=1$$，top anchor之后直接执行 $$g_1\le\sqrt M$$。取 scale-$$M$$
block-reversal witness；剩余 suffix最大 gap为 $$g_1$$。由 (3.3)、
$$m\le g_1$$ 得

$$\boxed{ \mathscr B_N(M,m) \ge \frac{NM}{16g_1} - \frac{A_0Nm}{2g_1} \ge \frac{N\sqrt M}{16} - \frac{A_0}{2}N. } \qquad\text{(5.2)}$$

所以 $$j=1$$ 已远强于目标。以下假设 $$j\ge2$$，并写

$$U=g_{j-2}, \qquad V=g_{j-1}, \qquad R=g_j. \qquad\text{(5.3)}$$

于是

$$R\le\sqrt M<V, \qquad U=aV+R, \qquad a=\left\lfloor\frac UV\right\rfloor. \qquad\text{(5.4)}$$

Euclidean gcd invariance给出 $$\gcd(U,V)=1$$。当 $$j\ge3$$ 时，执行至 $$V$$ 的
bridge prefix closure由第 77 篇 last-two lemma等于 $$\langle U,V\rangle$$。当
$$j=2$$ 时 $$U=M$$；下面两个 transport cases仍完全适用，但 principal cell theorem
不在这个 endpoint调用。Case III 将直接证明 $$j=2$$ 不可能进入 balanced regime。

## 6. Scale-dependent quotient trichotomy

令

$$T=M^{1/20}, \qquad B=\lfloor T\rfloor. \qquad\text{(6.1)}$$

有限小 $$M$$ 吸收到最终 $$M_0(A_0)$$；以下取 $$T\ge2$$，故

$$\frac T2\le B\le T. \qquad\text{(6.2)}$$

### Case I：前一个 Euclidean quotient 大

若

$$a\ge B, \qquad\text{(6.3)}$$

就在执行 $$V$$ 之前使用 scale-$$U$$ block-reversal witness。此前全部 top-anchor
及 bridge gaps至少为 $$U$$，故 witness属于该 prefix common image；剩余 suffix最大
gap为 $$V$$。由 (3.3)、$$m\le V$$：

$$\begin{aligned} \mathscr B_N(M,m) &\ge \frac{NU}{16V} - \frac{A_0Nm}{2V}\\ &\ge \frac N{16}a - \frac{A_0}{2}N\\ &\ge \boxed{ \frac{NB}{16}-\frac{A_0}{2}N }. \end{aligned} \qquad\text{(6.4)}$$

当 $$j=2$$ 时 $$U=M$$ 未必是一个 bridge pass，但 Lemma 3.1 只要求此前 gaps全部
至少为 $$U$$；top anchor满足这一条件，所以同一证明仍成立。

### Case II：crossing quotient 大

现在假设 $$a<B$$，但

$$\frac VR\ge B. \qquad\text{(6.5)}$$

在执行 $$R$$ 之前使用 scale-$$V$$ block-reversal witness。此前全部 gaps至少为
$$V$$，剩余 suffix最大 gap为 $$R$$。由 $$m\le g_s\le R$$，

$$\boxed{ \mathscr B_N(M,m) \ge \frac{NV}{16R} - \frac{A_0Nm}{2R} \ge \frac{NB}{16} - \frac{A_0}{2}N. } \qquad\text{(6.6)}$$

### Case III：balanced quotients

剩下

$$a<B, \qquad \frac VR<B. \qquad\text{(6.7)}$$

这里必有 $$j\ge3$$。否则 $$j=2$$、$$U=M$$，而 (6.7) 给出

$$M=aV+R<(B+1)V, \qquad R>\frac VB> \frac{M}{B(B+1)}.$$

对 $$T\ge2$$，有 $$B(B+1)\le T(T+1)<T^{10}=\sqrt M$$，从而
$$R>\sqrt M$$，与 crossing condition矛盾。因此 balanced case总是一个真正
internal cell，执行至 $$V$$ 的 prefix closure精确为 $$\langle U,V\rangle$$，第 77
篇 principal witness合法。

由 $$R\le\sqrt M$$，

$$V<BR\le B\sqrt M,$$

所以

$$M>\frac1{B^2}V^2. \qquad\text{(6.8)}$$

在 (4.4) 中逐 $$M$$ 取

$$A=B, \qquad \delta=B^{-2}. \qquad\text{(6.9)}$$

因为 $$B+1\le2B$$，

$$c = \frac1{8B^2(B+1)} \ge \frac1{16B^3}. \qquad\text{(6.10)}$$

Integer box的 nonempty condition并不丢失 uniformity。事实上由 $$V>\sqrt M=T^{10}$$
与 $$B\le T$$：

$$cV > \frac{T^{10}}{16T^3} = \frac{T^7}{16} \ge2 \qquad\text{(6.11)}$$

对所有 $$T\ge2$$ 成立。因此 (4.4) 可直接调用，并给出

$$\boxed{ I_R(z) \ge \frac{V^3}{32768B^9}. } \qquad\text{(6.12)}$$

由 (4.7)、$$V>\sqrt M$$ 与 $$B\le T$$：

$$\begin{aligned} \kappa_R(x_z^{(M)}) &\ge \frac NM \frac{V^3}{32768B^9}\\ &> \frac{N\sqrt M}{32768B^9}\\ &= \frac{NT^{10}}{32768B^9}\\ &\ge \boxed{ \frac{NT}{32768} }. \end{aligned} \qquad\text{(6.13)}$$

该 cost由当前真实 $$R$$-pass单独支付，不需要 terminal footrule comparison。

## 7. Uniform arbitrary-quotient theorem

### Theorem 7.1（arbitrary Euclidean crossing no-go）

在 (1.3)、(2.1)--(2.7) 下，存在只依赖 $$A_0$$ 的 $$M_0(A_0)$$，使所有
$$M\ge M_0(A_0)$$ 与任意 partial quotient word都满足

$$\boxed{ \mathscr B_N(M,m) \ge \frac1{65536} NM^{1/20}. } \qquad\text{(7.1)}$$

### Proof

Case III直接由 (6.13) 给出更强常数 $$1/32768$$。Cases I--II 中，由 (6.2)，

$$\frac{NB}{16}-\frac{A_0}{2}N \ge \frac{NT}{32}-\frac{A_0}{2}N.$$

当

$$T\ge32A_0$$

时，右边至少为 $$NT/64$$。Case $$j=1$$ 的 (5.2) 也在增大
$$M_0(A_0)$$ 后远大于 $$NT/65536$$。取

$$M_0(A_0) \ge \max\left\{ 2^{20}, (32A_0)^{20} \right\}$$

并为严格不等式留余量，即得统一的 (7.1)。$$\square$$

因此

$$\boxed{ \frac{\mathscr B_N(M,m)}{N\log M} \ge \frac1{65536} \frac{M^{1/20}}{\log M} \longrightarrow \infty. } \qquad\text{(7.2)}$$

## 8. 为什么没有跨 input 相加

三个 main cases使用三个可能不同的 prefix-fixed inputs：

1. scale-$$U$$ block reversal；
2. scale-$$V$$ block reversal；
3. reflected $$\langle U,V\rangle$$ principal ideal。

证明只建立：

$$\mathscr B_N(M,m)\ge L_1, \qquad \mathscr B_N(M,m)\ge L_2, \qquad \mathscr B_N(M,m)\ge L_3$$

在各自适用的 parameter case成立。Cases按 quotient sizes互斥且穷尽；没有使用

$$L_1+L_2+L_3.$$

每个 witness又分别被它之前的 top anchor与 bridge prefix固定，所以都可以直接作为
原始输入；不存在 abstract reachability问题。

## 9. 对 bridge 候选空间的准确影响

第 77 篇的 bounded-quotient hypothesis现已完全移除。因此只要一个 Euclidean
remainder ladder下降穿过 $$\sqrt M$$，以下变化都不能救活它：

- 改用 unbounded partial quotients；
- 插入 occasional huge quotients；
- 使用非周期或依赖 $$M$$ 的 quotient words；
- 随机选择 partial quotients；
- 在不同 anchor transitions使用不同 continued fractions。

剩余空间准确分成两类。

### 9.1 Shallow power transitions

若

$$m=M^\theta, \qquad \frac12<\theta<1,$$

单个 transition不进入 $$\sqrt M$$ band，Theorem 7.1 不适用。多个 shallow anchors
最终会跨过该 scale，但 intermediate dense anchors可能破坏同一个 top-$$M$$
principal witness；不能把不同 transitions 的 lower bounds直接相加。这里需要
multi-anchor persistence theorem，或适用于 $$M\ll V^2$$ 的 truncated principal
lower bound。

### 9.2 Truly non-Euclidean shears

若 gaps不满足 exact recurrence

$$g_{k-1}=a_k g_k+g_{k+1},$$

则 prefix closure不再自动退化为最后两个 generators，identity

$$R=U-aV$$

也不能产生 (4.6) 的 exact same-remainder pairing。Random-band bridges与其他
non-Euclidean shears属于这里。

所以“下一步 randomized”若将来重新出现，必须随机化 gap geometry本身，而不能只
随机化 Euclidean quotient word。

## 10. 依赖、复现与审计边界

本篇依赖：

- 未编号 power-spaced anchor--bridge scratch 的 block-reversal witness与 footrule
  Lipschitz transport；
- 第 74 篇 terminal anchor uniform footrule bound；
- 第 77 篇 legal-bit last-two reduction、reflected principal ideal、explicit integer
  box与 actual residue-chain identity。

没有新增 gap search、adversary search或势函数库。第 77 篇工具
[shell_sort_euclidean_shear_bridge.py](../../tools/shell_sort_euclidean_shear_bridge.py)
继续用于 exact height-key与 Fibonacci special-case regression；本篇的 quotient
trichotomy是解析证明，不依赖有限扫描。

## 11. 路线决定

$$\boxed{ \begin{array}{c} \text{nested-divisor bridges 已由第 76 篇关闭；}\\ \text{所有穿过 }\sqrt M\text{ 的 Euclidean bridges 现已关闭。} \end{array} }$$

本篇完成时，下一数学问题被收缩为：

$$\boxed{ \text{shallow-anchor persistence} \quad\text{或}\quad \text{genuinely non-Euclidean transport}. }$$

本篇不声称所有 sparse bridges失败，也不声称标准 fixed-gap Shellsort 不可能达到
worst-case $$O(N\log N)$$。

后续第 79 篇已经解决其中的 fixed-power shallow 分支：global Apéry staircase在
$$M\ll V^2$$ 时给出 $$I_R=\Omega(M^2/V)$$，并与 $$a,V/R,R/m$$ transport
组合，关闭全部 $$m=M^\theta$$、$$0<\theta<1$$ 的 Euclidean anchor
transitions。故当前仍开放的是 genuinely non-Euclidean transport，以及
$$M/m=O((\log M)^5)$$ 的 near-anchor regime；不能再把 shallow fixed-power
Euclidean transitions列为 survivor。
