# Independent residual 的联合线性响应与完整界

继续固定

$$h=mg+1, \qquad M=h-1=mg, \qquad n\ge4h.$$

本篇只封口 independent-binomial model：联合处理 interval mean shift 与参考 residue 的非均匀性，不处理 Bernstein conditioning。

## 1. 二项绝对偏差的线性响应

固定 `1<=d<g`，令

$$p_d=\frac dg, \qquad c_d=Mp_d=md,$$

$$D_d =\mathbb E \left| \mathrm{Binomial}(M,p_d)-c_d \right|.$$

对

$$f_d(x)=|x-c_d|$$

定义

$$\theta_d =\mathbb E\Delta f_d \left( \mathrm{Binomial}(M-1,p_d) \right).$$

因为

$$\Delta f_d(x) = \begin{cases} -1,&x<c_d,\; +1,&x\ge c_d, \end{cases}$$

所以

$$\boxed{ \theta_d =2\Pr\left( \mathrm{Binomial}(M-1,p_d)\ge c_d \right)-1. }$$

令 `Z=sum_i X_i`，其中 `X_i~Bernoulli(p_i)` 独立，并写

$$\beta=\sum_i(p_i-p_d), \qquad \bar p=p_d+\frac\beta M,$$

$$V=\sum_i(p_i-\bar p)^2, \qquad \bar\sigma^2=M\bar p(1-\bar p).$$

则有精确分解

$$\boxed{ \mathbb E|Z-c_d| =D_d+\theta_d\beta +R^{\mathrm{shift}}+R^{\mathrm{het}}. }$$

其中固定均值的 heterogeneity 保留非正符号：

$$\boxed{ -C\min\left\{ \bar\sigma, \frac{V}{\bar\sigma} \right\} \le R^{\mathrm{het}}\le0. }$$

端点按连续延拓理解。均值平移的二阶余项满足统一界

$$\boxed{ |R^{\mathrm{shift}}| \le C\frac{\beta^2}{\max\{1,\bar\sigma\}}. }$$

### 证明

令

$$H(p)=\mathbb E f_d(\mathrm{Binomial}(M,p)).$$

Bernoulli differentiation 给出

$$H'(p)=M\mathbb E\Delta f_d(\mathrm{Binomial}(M-1,p)),$$

$$H''(p) =2M(M-1) \Pr(\mathrm{Binomial}(M-2,p)=c_d-1).$$

把 `bar p-p_d=beta/M` 代入带积分余项的 Taylor 公式。局部点概率界给出

$$\Pr(\mathrm{Binomial}(M-2,u)=c_d-1) \le \min\left\{1, \frac{C}{\sqrt{(M-2)u(1-u)}} \right\}.$$

沿 `p_d` 到 `bar p` 的线段，方差是参数的凹函数；即使起点方差更小，积分

$$\int_0^1 \frac{1-t}{\sqrt{M p_t(1-p_t)}}\,dt$$

仍至多为绝对常数乘 `1/bar sigma`。小方差时直接使用点概率不超过 `1`。这证明 shift 界。Heterogeneity 的方向与大小正是第 37 篇的 Hoeffding convex-order 与成对均衡稳定性引理。

## 2. Independent residual 的精确分解

固定位置 `l` 和 rank `s`。令

$$\pi_{l,s}(a)=\Pr(J_{r_l,l}=a), \qquad \varepsilon_{l,s}(a)=\pi_{l,s}(a)-\frac1g.$$

对 interval `(a,a+d]`，沿用

$$\beta_{a,d}(s) =\mathbb EZ_{a,d}-md.$$

把第 1 节逐 interval 代入第 36 篇的一维收缩式，得到有限精确恒等式

$$\boxed{ I_{l,s}-\psi(h,g) =L_{l,s}+Q_{l,s}, }$$

其中

$$\boxed{ \begin{aligned} L_{l,s} ={}& \sum_{a=0}^{g-1} \varepsilon_{l,s}(a) \sum_{d=1}^{g-1-a}D_d\\ &+ \sum_{a=0}^{g-1} \pi_{l,s}(a) \sum_{d=1}^{g-1-a} \theta_d\beta_{a,d}(s), \end{aligned} }$$

而

$$Q_{l,s} =\sum_a\pi_{l,s}(a) \sum_{d=1}^{g-1-a} \left( R^{\mathrm{shift}}_{a,d} +R^{\mathrm{het}}_{a,d} \right).$$

工具以 `Fraction` 对每个 `(l,s,a,d)` 核验该恒等式。

## 3. 真正的一阶 beta 响应严格消失

将 `pi=1/g+epsilon` 代入 `L`。均匀参考 residue 下的 beta 响应为

$$U_{l,s} =\frac1g \sum_a\sum_{d=1}^{g-1-a} \theta_d\beta_{a,d}(s).$$

由

$$\beta_{a,d}(s) =\frac1g\sum_{\nu\ne0} S_\nu(a,d)A_{\nu,r_l}(s)$$

以及

$$K_d(\nu) =\sum_{a=0}^{g-1-d}S_\nu(a,d),$$

可写成

$$U_{l,s} =\frac1{g^2} \sum_{\nu\ne0}A_{\nu,r_l}(s) \sum_{d=1}^{g-1}\theta_dK_d(\nu).$$

二项互补对称给出

$$\theta_{g-d}=-\theta_d,$$

而 interval characters 满足

$$K_{g-d}(\nu)=K_d(\nu).$$

故

$$\boxed{U_{l,s}=0.}$$

这与第 33 篇“全部非参考 support-1 Fourier 系数为零”是同一个恒等式。

因此 `L` 的真正一阶部分只有参考 residue 项；剩下的 `epsilon*beta` 是二阶交叉项。严格地说，用户定义的整个 `L` 并非只有 `g-1` 个 Fourier modes：其交叉项属于参考／非参考 support-2 层。但它可以在不展开双频系数的情况下直接控制。

## 4. 参考 support-1 项

定义

$$C_\nu^{\mathrm{ref}} =\frac1g \sum_{d=1}^{g-1}D_d \sum_{a=0}^{g-1-d}\omega^{-\nu a}.$$

则

$$\boxed{ \sum_a\varepsilon_{l,s}(a) \sum_{d=1}^{g-1-a}D_d =\sum_{\nu=1}^{g-1} C_\nu^{\mathrm{ref}} \omega^{\nu r_l} q_\nu(s/N)^{c_{r_l,l}}. }$$

这正是第 33 篇的参考单坐标 Fourier mode。由

$$D_d\le\sqrt{M\frac dg\left(1-\frac dg\right)} \le\frac{\sqrt M}{2}$$

和有限几何和，粗但足够的统一界为

$$|C_\nu^{\mathrm{ref}}|\le Cg\sqrt h.$$

令 `j_nu=min(nu,g-nu)`。因为 `n>=4h` 时参考容量满足 `c_(r_l,l)>=cN/h`，第 34 篇的 rank-sum multiplier 界给出

$$\sum_{s=0}^{N} |q_\nu(s/N)|^{c_{r_l,l}} \le C\left(1+\frac{hg^2}{j_\nu^2}\right).$$

对频率求和便得到

$$\boxed{ \sum_s \left| \sum_a\varepsilon_{l,s}(a) \sum_dD_d \right| =O(g^3h^{3/2}). }$$

## 5. `epsilon beta` 交叉项

第 36 篇的 `A_(nu,r)` 公式还有一个物理空间推论。因为

$$(q_\nu-1) \sum_{k=0}^{t-1}\omega^{\nu k} =p_s(\omega^{\nu t}-1),$$

`A_(nu,r)/q_nu^L` 是总变差至多为绝对常数的有限端点符号测度的 Fourier transform，再与一个概率测度卷积。因此

$$\boxed{ |\beta_{a,d}(s)|\le6 }$$

对全部 `a,d,s,l` 统一成立。

同时参考 residue 偏差满足

$$\sum_a|\varepsilon_{l,s}(a)| \le \sum_{\nu=1}^{g-1} |q_\nu(s/N)|^{c_{r_l,l}}.$$

所以

$$\left| \sum_a\varepsilon_{l,s}(a) \sum_d\theta_d\beta_{a,d}(s) \right| \le 6g\sum_a|\varepsilon_{l,s}(a)|.$$

先对 rank 求和，再对频率求和，得到

$$\boxed{ \sum_s \left| \sum_a\varepsilon_{l,s}(a) \sum_d\theta_d\beta_{a,d}(s) \right| =O(hg^3). }$$

它比目标界更低阶，因为 `h>=g+1` 且 `h>=1`。

综合第 3–5 节：

$$\boxed{ \sum_{s=0}^{N}|L_{l,s}| =O(g^3h^{3/2}). }$$

## 6. 二阶余项 `Q`

### 6.1 Heterogeneity

由

$$\min\left\{ \bar\sigma, \frac{V}{\bar\sigma} \right\} \le\sqrt V$$

和第 37 篇

$$V_{a,d}(s) \le 20h\frac{d(g-d)}{g^2}e^{-4\tau_s},$$

每个 interval 的 heterogeneity 余项至多

$$C\sqrt h\,e^{-2\tau_s}.$$

固定 anchor 至多有 `g-1` 个 intervals，故

$$\boxed{ \sum_s \sum_a\pi_{l,s}(a) \sum_d|R^{\mathrm{het}}_{a,d}(s)| =O(g^3h^{3/2}). }$$

### 6.2 Mean shift

对固定 `d`，在完整 residue 圆上对 `a` 使用 Parseval：

$$\sum_{a=0}^{g-1}|\beta_{a,d}(s)|^2 =\frac1g\sum_{\nu=1}^{g-1} |S_\nu(0,d)|^2 |A_{\nu,r_l}(s)|^2.$$

已有

$$|A_{\nu,r_l}(s)| \le6|q_\nu(s/N)|^L.$$

此外

$$\sum_{d=1}^{g-1} \frac{|S_\nu(0,d)|^2}{\sqrt{d(g-d)}} \le C\frac{g^2}{j_\nu^2}.$$

这个界由

$$|S_\nu(0,d)| \le C\min\left\{d,g-d,\frac g{j_\nu}\right\}$$

分段求和得到。又因 `|beta_(a,d)|<=6`，实际二项方差与基线方差只差绝对常数量，从而

$$\max\{1,\bar\sigma_{a,d}\} \asymp \max\left\{ 1, \frac{\sqrt{M d(g-d)}}g \right\}$$

一致成立。于是

$$\sum_a\sum_d |R^{\mathrm{shift}}_{a,d}(s)| \le C\frac{g^2}{\sqrt h} \sum_{\nu=1}^{g-1} \frac{|q_\nu(s/N)|^{2L}}{j_\nu^2}.$$

再次先对 ranks 求和：

$$\sum_s|q_\nu(s/N)|^{2L} \le C\left(1+\frac{hg^2}{j_\nu^2}\right).$$

因此

$$\sum_s\sum_a\pi_{l,s}(a) \sum_d|R^{\mathrm{shift}}_{a,d}(s)| =O(g^2h^{-1/2}+g^4h^{1/2}).$$

由于 `g<h`，右端包含于 `O(g^3h^(3/2))`。故

$$\boxed{ \sum_{s=0}^{N}|Q_{l,s}| =O(g^3h^{3/2}). }$$

## 7. Independent model 的完整定理

第 5、6 节与精确恒等式合并，得到：

$$\boxed{ \sup_{0\le l<n} \sum_{s=0}^{n-1} |I_{l,s}-\psi(h,g)| =O(g^3h^{3/2}) }$$

对全部 `h=mg+1`、`n>=4h` 一致成立。

因此离散采样的 independent-binomial 部分已经达到 Janson–Knuth 所猜测的平方根改进量级。第 39 篇随后改用连续条件变量 `X_l=t`，证明

$$M_3(n;h,g) =\sum_l\int_0^1I_l(t)\,dt,$$

从而完全绕开 Bernstein conditioning，并把同一估计直接升级为真实 residual 的 `O(g^3h^(3/2))` 界。Conditioning 只在坚持离散 rank 求积表示时出现。

## 8. 精确核验

`tools/shell_sort_hmg1_interval_counts.py` 新增逐 rank 的：

- `linear_response`；
- `reference_linear_response`；
- `uniform_beta_response`；
- `reference_beta_cross_response`；
- `heterogeneity_remainder` 与 `shift_remainder`。

工具逐项断言

$$I_{l,s}-\psi=L_{l,s}+Q_{l,s}$$

以及

$$\boxed{\mathtt{uniform\_beta\_response}=0.}$$

这些恒等式已在 `(5,4,3)`、`(7,4,3)` 及容量不等、mean bias 非零的 `(30,7,3,l=5)` 上用 `Fraction` 精确核验。

复现：

```powershell
python -B tools\shell_sort_hmg1_interval_counts.py `
    --n 30 --h 7 --g 3 --position 5
```
