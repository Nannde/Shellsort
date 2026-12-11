# 临界 functional 唯一极小点的 FLINT/Arb 证书

第 47 篇证明一维临界 functional

$$\mathcal G_1(\lambda) = \frac{(\pi\lambda)^{1/4}}{2\sqrt2} +\frac{\mathfrak F(\lambda)}{\sqrt\lambda}$$

连续、两端发散且至少存在一个全局极小点；第 55 篇据此只能把整数
exact minimizers 的归一化 gaps 定位到连续 argmin 集合。本篇使用
FLINT/Arb outward-rounded balls 证明：

$$\boxed{ \mathrm{arg}\,\min_{\lambda>0}\mathcal G_1(\lambda) = \{\lambda_*\}. }$$

证明不声称 `G_1` 在整个正轴上凸。它严格分成：

1. 两端解析排除；
2. 中间外部区域的 Arb 函数值分离；
3. 包含极小点的 compact interval 上的 Arb 严格凸性；
4. 两个有理点上的导数异号。

本篇同时把第 55 篇的 argmin-set consistency 升级为真正的常数收敛
定理。

## 1. Heat variance 的一、二阶导数

沿用

$$v_s(y) = y(1-y) -2\sum_{\nu\ge1} \left( \frac{\sin(\pi\nu y)}{\pi\nu} \right)^2 e^{-4\pi^2s\nu^2}.$$

对每个 `s>0`，Fourier series 可逐项微分，得到

$$\boxed{ \partial_sv_s(y) = 8\sum_{\nu\ge1} \sin^2(\pi\nu y)e^{-4\pi^2s\nu^2}, }$$

以及

$$\boxed{ \partial_s^2v_s(y) = -32\pi^2 \sum_{\nu\ge1} \nu^2\sin^2(\pi\nu y)e^{-4\pi^2s\nu^2}. }$$

令

$$a=t(1-t), \qquad s=\lambda a.$$

利用 `t->1-t` 与 `y->1-y` 的对称性，第 51 篇使用的 half-square
表示为

$$\mathfrak F(\lambda) = 2\sqrt{\frac2\pi} \int_0^{1/2}\int_0^{1/2} \sqrt{v_{\lambda a}(y)}\,dy\,dt.$$

因此

$$\boxed{ \mathfrak F'(\lambda) = \sqrt{\frac2\pi} \int_0^{1/2}\int_0^{1/2} a\frac{\partial_sv_s(y)}{\sqrt{v_s(y)}} \,dy\,dt, }$$

以及

$$\boxed{ \mathfrak F''(\lambda) = \sqrt{\frac2\pi} \int_0^{1/2}\int_0^{1/2} a^2 \left( \frac{\partial_s^2v_s}{\sqrt{v_s}} -\frac{(\partial_sv_s)^2}{2v_s^{3/2}} \right) \,dy\,dt. }$$

代入后

$$\mathcal G_1'(\lambda) = \frac{\pi^{1/4}}{8\sqrt2}\lambda^{-3/4} +\lambda^{-1/2}\mathfrak F'(\lambda) -\frac12\lambda^{-3/2}\mathfrak F(\lambda),$$

$$\boxed{ \mathcal G_1''(\lambda) = -\frac{3\pi^{1/4}}{32\sqrt2}\lambda^{-7/4} +\lambda^{-1/2}\mathfrak F''(\lambda) -\lambda^{-3/2}\mathfrak F'(\lambda) +\frac34\lambda^{-5/2}\mathfrak F(\lambda). }$$

第 47 篇已经用 heat-kernel envelopes 证明这些微分与积分交换合法；
本篇的新内容是给这些积分构造全覆盖的 outward-rounded enclosure。

## 2. 端点层的解析剥离

不能在含 `t=0` 或 `y=0` 的 Arb rectangle 上直接计算
`v^(-3/2)`。工具取

$$\delta=10^{-3}$$

并把 half-square 中

$$E_\delta = \{t\le\delta\}\cup\{y\le\delta\}$$

解析剥离。

从正项表示

$$v_s(y) = 2\sum_{\nu\ge1} \left( \frac{\sin(\pi\nu y)}{\pi\nu} \right)^2 \left(1-e^{-4\pi^2s\nu^2}\right)$$

和初等不等式

$$xe^{-x}\le1-e^{-x}, \qquad x^2e^{-x}\le2(1-e^{-x})$$

逐项得到

$$\boxed{ s\,\partial_sv_s\le v_s, \qquad s^2(-\partial_s^2v_s)\le2v_s. }$$

又有 `v_s(y)<=y(1-y)`。所以 endpoint union 上

$$Q_\delta := \iint_{E_\delta}\sqrt{v_s(y)}\,dy\,dt \le \frac\delta4+\frac{\delta^{3/2}}3.$$

这给出以下显式误差：

$$|\mathfrak F(E_\delta)| \le 2\sqrt{\frac2\pi}Q_\delta,$$

$$|\mathfrak F'(E_\delta)| \le \sqrt{\frac2\pi}\frac{Q_\delta}{\lambda_-},$$

$$|\mathfrak F''(E_\delta)| \le \frac52\sqrt{\frac2\pi} \frac{Q_\delta}{\lambda_-^2}.$$

因此 bulk 中的所有除法都有严格正的 variance lower ball，端点层则
完全由解析误差吸收。

## 3. Bulk Fourier tails

在 bulk rectangle 上令

$$A=4\pi^2s, \qquad K=80.$$

工具同时包围 `v`、`v_s'` 与 `-v_s''`。省略 tails 满足

$$0\le R_v \le \frac2{\pi^2K} e^{-A(K+1)^2},$$

$$0\le R_{v'} \le \frac{4e^{-AK^2}}{AK},$$

以及在 `K*sqrt(A)>=1` 时

$$0\le R_{-v''} \le 32\pi^2e^{-AK^2} \left( \frac K{2A} +\frac1{4A^2K} \right).$$

最后一个条件在本篇全部 bulk cells 上成立。`t,y` 在
`[delta,1/2]` 上先作 dyadic endpoint partition，再作均匀 partition；
每个 Fourier coefficient、指数、平方根、负分数幂和积分 cell width
都由 Arb outward rounding 处理。

实现中还显式处理了一个容易漏掉的库语义：Arb 对跨零 real ball
直接作通用 `ball ** 2` 可能返回 `NaN`，所以
`sin^2(pi*nu*y)` 使用端点绝对值构造非负平方 hull，而不调用通用幂。

## 4. 外部值分离

复用第 51 篇的正项／subtractive 双表示和 interval Riemann sums。在
精确有理测试点

$$\lambda_0=\frac{189}{400}$$

处，1024-cell upper sum 给出

$$\boxed{ \mathcal G_1(\lambda_0) < 0.608607337233 < 0.60861. }$$

小端由 `F(lambda)/sqrt(lambda)` 的凹性下界处理，大端只保留 algebraic
项。96-bit 正式证书为

$$0<\lambda\le10^{-3} \Longrightarrow \mathcal G_1(\lambda)>1.1621366030,$$

$$\lambda\ge40 \Longrightarrow \mathcal G_1(\lambda)>1.1837431326.$$

中间外部区域

$$\left[10^{-3},\frac3{10}\right] \cup \left[\frac45,40\right]$$

由 47 个有理 branches 覆盖，零失败。最弱 branch 是

$$\left[\frac45,\frac{17}{20}\right],$$

其 lower ball 满足

$$\boxed{ \inf_{\lambda\in[4/5,17/20]} \mathcal G_1(\lambda) > 0.60863490915 > \mathcal G_1(\lambda_0). }$$

所以每个全局极小点都位于

$$\boxed{ \lambda\in\left[\frac3{10},\frac45\right]. }$$

## 5. Compact interval 上的严格凸性

把 `[3/10,4/5]` 分成 50 个宽度 `1/100` 的精确有理 branches。每个
branch 使用 64-cell bulk partition、80 个 Fourier modes 及第 2 节的
endpoint error。96-bit 与 128-bit 两次运行均得到：

- certified branches：50；
- failed branches：0。

最弱 branch 是

$$\left[\frac{79}{100},\frac45\right],$$

128-bit lower endpoint 为

$$\boxed{ \inf_{\lambda\in[79/100,4/5]} \mathcal G_1''(\lambda) > 0.0183342337802. }$$

因此

$$\boxed{ \mathcal G_1''(\lambda)>0 \qquad \left(\frac3{10}\le\lambda\le\frac45\right). }$$

注意这只是包含所有 global minimizers 的 compact interval 上的严格
凸性，不是整个正轴上的全局凸性声明。

## 6. 唯一驻点与唯一全局极小点

为导数端点使用更细的 256-cell bulk partition。128-bit balls 给出

$$\mathcal G_1'\!\left(\frac25\right) \in [-0.03998921829,-0.00494447920],$$

$$\mathcal G_1'\!\left(\frac{11}{20}\right) \in [0.00410724092,0.02554695509].$$

所以

$$\boxed{ \mathcal G_1'(2/5)<0, \qquad \mathcal G_1'(11/20)>0. }$$

第 5 节的严格凸性说明 `G_1'` 在 `[3/10,4/5]` 严格递增，故
`(2/5,11/20)` 中恰有一个零点 `lambda_*`。第 4 节又排除了 compact
interval 外的一切 global minimizer。因此：

$$\boxed{ \mathrm{arg}\,\min_{\lambda>0}\mathcal G_1(\lambda) = \{\lambda_*\}, \qquad \frac25<\lambda_*<\frac{11}{20}. }$$

这完成唯一性证明。

## 7. 认证区间与数值中心的边界

把严格 root bracket 通过 outward-rounded 单调映射

$$c_*(\lambda) = \frac{\sqrt2}{\pi^{1/4}\lambda^{1/4}}, \qquad d_*(\lambda) = \frac{\pi^{1/8}}{2^{1/4}\lambda^{3/8}}$$

得到

$$\boxed{ 1.2334934772<c_*<1.3357110901, }$$

$$\boxed{ 1.2140881678<d_*<1.3680870703. }$$

同时有严格 upper certificate

$$\boxed{ \mathcal C_{3,*}<0.608607337233. }$$

这些区间是保守的正式 Arb 证书。第 47 篇高分辨率 evaluator 的稳定
中心仍为

$$\lambda_*=0.47243747\ldots, \qquad c_*=1.2812723\ldots, \qquad d_*=1.2853077\ldots,$$

$$\mathcal C_{3,*}=0.60826996\ldots,$$

但本篇不把这些中心小数改写成窄 Arb intervals。当前正式证明认证的是
唯一性、上述保守 parameter brackets 和成本上界；若要逐位认证
`0.47243<lambda_*<0.47245`，需要在已证明唯一性的基础上进一步使用
高阶 interval quadrature／Taylor model，而不能把普通 Gauss--Legendre
分辨率稳定性冒充 directed rounding。

唯一性的数学结论不依赖 bracket 的宽窄。

## 8. 第 55 篇的点收敛升级

第 55 篇定义

$$\mathcal A = \mathrm{arg}\,\min_{\lambda>0}\mathcal G_1(\lambda),$$

以及 lifted argmin set

$$\mathcal K = \left\{ \bigl(c_*(\lambda),d_*(\lambda)\bigr): \lambda\in\mathcal A \right\}.$$

本篇证明

$$\mathcal A=\{\lambda_*\}, \qquad \mathcal K=\{(c_*,d_*)\}.$$

因此第 55 篇的集合距离收敛立即升级为：对任意逐 `n` exact
minimizers `(H_n,G_n)`，

$$\boxed{ \frac{H_n}{\sqrt n}\longrightarrow c_*, }$$

$$\boxed{ \frac{G_n}{n^{1/4}}\longrightarrow d_*, }$$

$$\boxed{ \frac{n}{H_nG_n^2}\longrightarrow\lambda_*. }$$

第 55 篇还给出 eventual coprimality：

$$\boxed{ \gcd(H_n,G_n)=1 \qquad \text{对充分大的 }n. }$$

同样的点收敛适用于任何归一化成本趋于 `C_(3,*)` 的 asymptotically
optimal family。

采用第 47 篇的数值中心作预测，可写成

$$H_n\sim1.28127\ldots\sqrt n, \qquad G_n\sim1.28531\ldots n^{1/4},$$

其中极限常数的存在性和唯一性已经严格证明；显示的小数中心仍保留
第 7 节所述的数值认证边界。

## 9. 机器证书与复现

工具：

`tools/shell_sort_unique_critical_certificate.py`

SHA-256：

```text
AB4E97A1183EBEB8F8B3DB79E8E5974C08F3A467316AC82E2D668183EDCFA892
```

依赖：

```powershell
python -m pip install python-flint==0.9.0
```

96-bit 正式运行：

```powershell
python -B tools\shell_sort_unique_critical_certificate.py
```

128-bit 独立复核：

```powershell
python -B tools\shell_sort_unique_critical_certificate.py --precision 128
```

两次运行均得到：

- exterior certified intervals：47；
- exterior failed intervals：0；
- convexity branches：50；
- convexity failed branches：0；
- candidate upper、两端排除、导数异号和唯一性 predicates 全部为真。

所有 proof thresholds 与 branch endpoints 都是 FLINT `fmpq`；所有
函数值、Fourier tails、导数、曲率与代数映射都由 Arb outward-rounded
balls 判定。普通 float 只允许用于选择“最弱 record”供 JSON 展示，
不参与任何证明真假判断。

## 10. 结论边界与下一步

本篇已经严格证明：

- `G_1` 有且仅有一个全局极小点；
- exact minimizers 和全部 asymptotically optimal families 的两个 gap
  归一化常数真正收敛；
- mixing ratio 收敛到同一个唯一 `lambda_*`；
- 保守的 Arb parameter brackets 和成本 upper certificate。

本篇没有证明：

- `lambda_*` 的五位小数窄 Arb bracket；
- 第 47 篇中心小数的逐位 directed-rounding 认证；
- `n^(5/4)` 次主项；
- `O(n)` comparisons／整数 rounding 修正；
- residual 非正。

因此唯一性之后的正确下一步不是直接猜 `O(1)` rounding，而是先审计

$$\boxed{ n^{5/4}\text{ 次主项} }$$

是否来自第二趟 order-statistic Edgeworth 项、第三趟 triangular-array
CLT、floor phases 或 capacity imbalance；之后再进入 `O(n)` 的
comparisons 与整数 rounding。

**研究路线更新：**第 57 篇暂缓上述三趟次主项审计，转而建立任意趟
Shellsort 的 Pratt/additive-closure 逐输入成本桥梁。这不改变本篇对三趟
二阶边界的判断，只改变下一阶段的优先级：当前先研究 closure schedule 能否
把 worst-case certificate 从 `O(n log^2 n)` 稀疏化到 `O(n log n)`。
