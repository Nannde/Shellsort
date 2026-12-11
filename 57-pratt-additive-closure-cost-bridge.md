# Pratt 与 prefix additive closure 的逐输入成本桥梁

> **2026-10-10 literature update.** 本文upperbridge仍valid。与Poonen1993的普适
> worstcomparison lower组合，weightedcertificate至少
> $\Omega(n(\log n/\log\log n)^2)$，unweightedcertificate至少
> $\Omega((\log n/\log\log n)^2)$；因此O(logn)completecertificates已不可能。
> 此lower归经典结果，非本文的新lower；matchinggap仍开放。详见主文§164与
> scratch-agent-poonen-universal-lower-audit-61.md。

前三趟主线已经在第 55、56 篇完成全局一阶封口。本篇转回任意趟
Shellsort，证明一个把第 03 篇的 additive support closure 与第 15 篇的
标准 comparison 成本直接连接起来的逐输入定理：

$$\boxed{ \text{prefix closure 中缺失的 }g\text{-倍数距离层} \Longrightarrow \text{下一 }g\text{-pass 的确定性成本上界}. }$$

这个桥梁不使用随机输入、渐近独立性或 Fourier mixing。它把一类
worst-case Shellsort 上界转化成 truncated numerical-semigroup 与 gap
schedule sparsification 问题，并给出 Pratt `2^a3^b` 增量上界的一个
closure-theoretic 重述。

经典 `O(n log^2 n)` 上界归 Pratt 1971。本篇不把该复杂度结论声明为新；
项目新增的是把第 03、15 篇已经证明的两个对象合成为下述统一逐输入
certificate。由于当前没有取得 Pratt thesis 全文，本篇也不声称历史文献中
从未出现过等价计数。

## 1. Prefix closure 与尺度缺口

固定数组长度 `n`。设已经执行的 prefix word 为

$$P=(h_1,\ldots,h_q),$$

其截断正加法闭包为

$$C_n(P) = \left\{ \sum_{k=1}^m a_k<n: m\ge1,\;a_k\in\{h_1,\ldots,h_q\} \right\}.$$

第 01、03 篇说明，对任意输入 `x`，prefix 输出

$$y=T_Px$$

已经对每个 `a in C_n(P)` 有序：

$$y_i\le y_{i+a} \qquad(0\le i<i+a<n).$$

准备执行 gap `g`，其中 `1<=g<n`。同一条 `g`-chain 上相隔 `d` 个
chain steps 的位置物理距离为 `dg`。定义缺失距离集合

$$\mathcal D_n(P;g) = \left\{ d:\ 1\le d\le\left\lfloor\frac{n-1}{g}\right\rfloor, \quad dg\notin C_n(P) \right\},$$

以及尺度缺口数

$$\boxed{ \Delta_n(P;g)=|\mathcal D_n(P;g)|. }$$

还定义保留每层实际 pair 数量的 weighted hole mass

$$\boxed{ W_n(P;g) = \sum_{d\in\mathcal D_n(P;g)}(n-dg). }$$

显然

$$0\le W_n(P;g)\le n\Delta_n(P;g).$$

`Delta` 只数尚未被 closure 强迫有序的 chain-distance layers；`W` 则是
更精细的、仍可能形成 inversion 的位置对数量上界。

## 2. 单 pass 的逐输入成本桥梁

记 `kappa_g(y)` 为全部 `g`-chains 的 inversion 数，`chi_g(y)` 为标准
gapped insertion pass 的元素 comparisons 数。

### 定理 57.1：closure-hole bridge

对任意 prefix `P`、任意输入排列 `x`、`y=T_Px` 和任意 `1<=g<n`，

$$\boxed{ \kappa_g(y) \le W_n(P;g) \le n\Delta_n(P;g). }$$

而且

$$\boxed{ \chi_g(y) \le W_n(P;g)+n-g \le n\bigl(\Delta_n(P;g)+1\bigr). }$$

这些不等式是逐输入的，所以同时给出最坏情况上界和任意输入分布下的
期望上界。

**证明。** 每个 `g`-chain inversion 唯一写成位置对

$$(i,i+dg), \qquad 1\le d\le\left\lfloor\frac{n-1}{g}\right\rfloor, \qquad 0\le i<n-dg.$$

若 `dg in C_n(P)`，prefix closure 已经强迫

$$y_i\le y_{i+dg},$$

所以这个距离层没有 inversion。只有 `d in D_n(P;g)` 的层可能贡献；
固定 `d` 总共恰有 `n-dg` 个候选位置对。因此

$$\kappa_g(y) \le \sum_{d\in\mathcal D_n(P;g)}(n-dg) =W_n(P;g).$$

第 15 篇的精确 comparison 恒等式为

$$\chi_g(y) = \kappa_g(y) + \sum_{r=0}^{g-1} \bigl(\ell_r-R(y^{(r)})\bigr),$$

其中 `ell_r` 是第 `r` 条链的长度，`R` 是严格 prefix minima 数。由于

$$0\le \ell_r-R(y^{(r)})\le\ell_r-1,$$

有

$$\sum_{r=0}^{g-1}(\ell_r-R(y^{(r)})) \le \sum_{r=0}^{g-1}(\ell_r-1) =n-g.$$

与第一式合并即得结论。`□`

### 两个边界检查

- 若 `g in C_n(P)`，则所有正倍数 `dg<n` 也在 closure 中，故
  `Delta=0`、`kappa_g(y)=0`。这与第 04 篇的在线 no-op 定理一致；标准
  comparison pass 仍可能付出至多 `n-g` 次失败终止比较。
- 若 prefix 为空，则 `Delta=floor((n-1)/g)`。桥梁退化为对一条未预处理
  `g`-pass 的平凡 pair-count bound，没有偷偷使用随机性。

## 3. 整条 schedule 的 certificate

令标准 gap schedule 严格递减并以 `1` 结束：

$$w=(h_1>h_2>\cdots>h_p=1),$$

并记

$$P_{j-1}=(h_1,\ldots,h_{j-1}).$$

定义 unweighted additive-closure certificate

$$\boxed{ \mathfrak C_n(w) = \sum_{j=1}^p \left(1+\Delta_n(P_{j-1};h_j)\right), }$$

以及更紧的 weighted certificate

$$\boxed{ \mathfrak W_n(w) = \sum_{j=1}^p \left(W_n(P_{j-1};h_j)+n-h_j\right). }$$

逐趟应用定理 57.1 得到：对每个输入 `x`，

$$\boxed{ C_{\mathrm{cmp},w}(x) \le \mathfrak W_n(w) \le n\mathfrak C_n(w). }$$

右侧完全由整数 schedule 和 prefix additive closures 决定，不依赖
`n!` 个输入的任何枚举。因此

$$\boxed{ \text{构造低 worst-case comparison 的充分任务} = \text{使 prefix closure holes 的总数小}. }$$

注意这是充分 certificate，不是实际 Shellsort 成本的反向等价式。大的
`mathfrak C_n(w)` 不排除真实 inversions 因概率、几何或谱原因远少于 hole
pair bound。

## 4. Pratt gaps 的 closure 证明

取完整 Pratt gap set

$$\mathcal P_n = \{2^a3^b<n:a,b\in\mathbb Z_{\ge0}\},$$

并按严格递减顺序执行。固定当前 gap

$$g=2^a3^b\in\mathcal P_n.$$

考虑任意

$$d\ge2, \qquad dg<n.$$

数值半群

$$\langle2,3\rangle = \{0,2,3,4,5,\ldots\}$$

给出非负整数 `u,v` 使

$$d=2u+3v.$$

若 `u>0`，则 `2g<=dg<n`，所以 `2g` 是一个比 `g` 大、且已经执行的
Pratt gap；若 `v>0`，同理 `3g<n` 且 `3g` 已经执行。因此

$$dg=u(2g)+v(3g)\in C_n(P).$$

这个论证也覆盖顶部边界：若 `2g>=n` 或 `3g>=n`，相应生成元不能用于
任何仍满足 `dg<n` 的表示；不需要假装两个 gap 总是存在。

于是每个 Pratt pass 唯一可能缺失的 chain distance 是 `d=1`：

$$\boxed{ \Delta_n(P;g)\le1. }$$

由定理 57.1，逐输入有

$$\boxed{ \kappa_g(y)\le n-g<n, \qquad \chi_g(y)<2n. }$$

Pratt gaps 的数量是第一象限格点计数：

$$|\mathcal P_n| = \frac{(\log n)^2}{2\log2\log3} +O(\log n) =\Theta((\log n)^2).$$

所以对每个输入排列，

$$\boxed{ C_{\mathrm{cmp},\mathrm{Pratt}}(n) \le 2n|\mathcal P_n| =O(n\log^2n). }$$

这重新得到经典 Pratt worst-case 上界。closure 视角把每 pass 线性成本的
原因压缩为一个局部算术事实：

$$\boxed{ \langle2,3\rangle\cap\mathbb Z_{>0} \text{ 只有 hole }1. }$$

## 5. 一般 schedule 与 truncated numerical-semigroup genus

对固定 prefix `P` 和准备执行的 gap `g`，任选一组已知有序的 `g`-倍数
ratios

$$A_g(P) \subseteq \left\{ a\ge1:ag<n,\;ag\in C_n(P) \right\}.$$

若

$$d\in\langle A_g(P)\rangle, \qquad dg<n,$$

则 `dg` 是若干个 closure 元素 `ag` 的和，因此仍在 `C_n(P)`。故

$$\boxed{ \Delta_n(P;g) \le \left| \left\{ 1\le d\le\left\lfloor\frac{n-1}{g}\right\rfloor: d\notin\langle A_g(P)\rangle \right\} \right|. }$$

右侧正是 numerical semigroup 在 cutoff `floor((n-1)/g)` 下的 truncated
genus。Pratt 选择对应 `A_g={2,3}`；一般 schedule 可以使用更多生成元，
也可以利用不来自单个已执行 gap、但已经由整个 prefix closure 生成的 ratios。

## 6. 最小 certificate 的精确小规模 DP

定义

$$\boxed{ \mathfrak C_n^* = \min_{ n>h_1>\cdots>h_p=1 } \mathfrak C_n(h_1,\ldots,h_p). }$$

新增工具 `shell_sort_pratt_closure_certificate.py` 不枚举排列。其 DP 状态为

$$(u,C),$$

其中后续非末 gap 必须小于 `u`，`C` 是当前 truncated additive closure。
精确递推为

$$\begin{aligned} F_n(u,C) =\min\Bigg\{& 1+\Delta_n(C;1),\; &\min_{2\le g<u} \left[ 1+\Delta_n(C;g) +F_n\bigl(g,C_n(C\cup\{g\})\bigr) \right] \Bigg\}. \end{aligned}$$

第一项表示立即执行最终 gap `1`；第二项枚举下一个 gap。每个严格递减
schedule 唯一对应一条递推路径，反之亦然，所以该 DP 对定义中的
`mathfrak C_n^*` 是完备的。

精确运行到 `n=32`；选取若干转折点如下：

| `n` | `mathfrak C_n^*` | 一个最优 schedule | Pratt certificate | Pratt passes |
| ---: | ---: | --- | ---: | ---: |
| 2 | 2 | `(1)` | 2 | 1 |
| 5 | 5 | `(1)` | 8 | 4 |
| 10 | 10 | `(1)` | 14 | 7 |
| 11 | 11 | `(1)` | 14 | 7 |
| 12 | 11 | `(3,2,1)` | 14 | 7 |
| 15 | 12 | `(4,3,1)` | 16 | 8 |
| 20 | 15 | `(4,3,1)` | 20 | 10 |
| 22 | 16 | `(5,4,2,1)` | 20 | 10 |
| 24 | 16 | `(5,4,2,1)` | 20 | 10 |
| 28 | 18 | `(5,4,2,1)` | 24 | 12 |
| 32 | 20 | `(5,4,2,1)` | 24 | 12 |

这里的 `mathfrak C_n^*` 不是实际最优 comparison cost。
`n=12` 是该搜索范围内第一个多趟 certificate 严格优于单独执行 gap `1`
的规模。在 `n=32`，DP 访问 201,356 个 `(u,C)` 状态。

这些数据只说明 certificate optimization 是一个非平凡的 schedule/closure
权衡；`n<=32` 远不足以区分

$$\Theta(\log n), \qquad \Theta(\log n\log\log n), \qquad \Theta(\log^2n).$$

特别地，有限最优 schedules 没有理由必须是 Pratt gaps 的子集，表中也确实
出现了不同的生成模式。

## 7. 通向 `O(n log n)` 的严格充分条件

由第 3 节，若存在 schedules `w_n` 满足

$$p_n=O(\log n), \qquad \sum_{j=1}^{p_n} \Delta_n(P_{j-1};h_j)=O(\log n),$$

则

$$\mathfrak C_n(w_n)=O(\log n)$$

并立即推出逐输入 worst-case 上界

$$\boxed{ C_{\mathrm{cmp},w_n}(x)=O(n\log n). }$$

所以一个明确的 sparsification 问题是：能否从 Pratt lattice 或更一般的
整数 gap family 中选取 `O(log n)` 个 gaps，同时使全部 prefix-scale holes
的总数仍为 `O(log n)`？

反方向必须谨慎。若将来证明

$$\mathfrak C_n^*=\Omega(\log^2n),$$

它只说明“closure holes 逐距离作最坏 pair counting”的 certificate 方法不能
突破 Pratt 阶；它不构成 Shellsort 本身的 `Omega(n log^2n)` 下界。真实成本
仍可能利用 hole layers 内的概率稀疏、几何相关或谱抵消。

## 8. 复现

工具：

`tools/shell_sort_pratt_closure_certificate.py`

SHA-256：

```text
EDE6A75084892D2130FC08D4AC13632EA4A9DAA1F46F08C57F3791974FFDBD56
```

检查语法并复现 `n<=20`：

```powershell
python -m py_compile tools\shell_sort_pratt_closure_certificate.py
python -B tools\shell_sort_pratt_closure_certificate.py --max-n 20
```

推进到 `n=32`：

```powershell
python -B tools\shell_sort_pratt_closure_certificate.py `
    --min-n 21 `
    --max-n 32
```

工具还可对给定 schedule 输出每一趟的 holes、`Delta`、unweighted
certificate 和 weighted comparison bound。

## 9. 结论与边界

本篇严格证明：

- `kappa_g<=W<=n*Delta` 的逐输入 closure-hole bridge；
- `chi_g<=W+n-g<=n(Delta+1)` 的标准 comparison bridge；
- 任意严格递减完整 schedule 的
  `C_cmp,w(x)<=W_n(w)<=n*C_n(w)`；
- 完整 Pratt gaps 每趟 `Delta<=1`，从而重新推出经典
  `O(n log^2 n)` worst-case 上界；
- `mathfrak C_n^*` 的 closure-state 精确 DP，并完成 `n<=32` 的初步数据。

本篇没有证明：

- `mathfrak C_n^*` 的渐近阶；
- 存在 `O(n log n)` Shellsort schedule；
- 任意实际成本的反向 lower bound；
- Pratt 上界本身是新的；
- 最优 certificate schedule 必须来自 Pratt lattice。

下一步已经化成一个明确的纯组合问题：

$$\boxed{ \text{构造或排除满足 } p_n+\sum_j\Delta_j=O(\log n) \text{ 的稀疏 closure schedule}. }$$

在这个 certificate 被证明能或不能突破 `log^2 n` 之前，不需要先引入更复杂
的 heat-spectrum 模型。

**后续状态：**第 58 篇已证明信息论窗口
`Omega(log n)<=mathfrak C_n^*<=O(log^2 n)`、bounded-defect 连续倍数见证
引理，以及 divisibility-respecting defect-one 和固定 finite-ratio
hereditary 两个子模型的 `Omega(log^2 n)` 下界。一般模型仍可使用非整除
additive proofs 与 dependency sharing；后续工作已停止扩大本篇的有限 DP，
转向该一般 DAG 的构造／障碍二分。
