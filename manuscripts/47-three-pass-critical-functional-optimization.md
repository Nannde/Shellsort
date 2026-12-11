# 三趟临界 functional 的一维降维与数值优化

第 45、46 篇已经在

$$h_n=m_ng_n+1, \qquad \frac{h_n}{\sqrt n}\to c>0, \qquad \frac{g_n}{n^{1/4}}\to d>0$$

下得到标准 comparisons 的临界极限

$$\mathcal C_3(c,d) =\frac1{4c} +\frac{\sqrt{\pi c}}{8d} +d\sqrt c\,\mathfrak F\!\left(\frac1{cd^2}\right).$$

本篇严格消去一个连续参数，证明降维后的一维 functional 存在全局极小点，并给出经过 Fourier 尾界与分辨率复核的数值定位。解析唯一性仍不在本篇结论内。

## 1. Heat functional

沿用第 45 篇的定义：

$$\mathfrak F(\lambda) =\int_0^1\int_0^1 (1-y) \sqrt{\frac2\pi v_{\lambda t(1-t)}(y)} \,dy\,dt,$$

其中

$$v_s(y) =y(1-y) -2\sum_{\nu=1}^{\infty} \left(\frac{\sin(\pi\nu y)}{\pi\nu}\right)^2 e^{-4\pi^2s\nu^2}.$$

等价的非负表示是

$$v_s(y) =2\sum_{\nu=1}^{\infty} \left(\frac{\sin(\pi\nu y)}{\pi\nu}\right)^2 \left(1-e^{-4\pi^2s\nu^2}\right),$$

故

$$0\le v_s(y)\le y(1-y).$$

## 2. 二维优化的严格降维

定义无量纲 mixing 参数

$$\lambda=\frac1{cd^2}.$$

由

$$d=\frac1{\sqrt{c\lambda}}$$

可得

$$d\sqrt c\,\mathfrak F(\lambda) =\frac{\mathfrak F(\lambda)}{\sqrt\lambda}$$

和

$$\frac{\sqrt{\pi c}}{8d} =\frac{\sqrt\pi}{8}c\sqrt\lambda.$$

因此

$$\boxed{ \mathcal C_3(c,d) =\frac1{4c} +\frac{\sqrt\pi}{8}c\sqrt\lambda +\frac{\mathfrak F(\lambda)}{\sqrt\lambda}. }$$

对固定的 `lambda>0`，只有前两项依赖 `c`。令

$$f_\lambda(c) =\frac1{4c}+\frac{\sqrt\pi}{8}c\sqrt\lambda.$$

则

$$f_\lambda'(c) =-\frac1{4c^2}+\frac{\sqrt\pi}{8}\sqrt\lambda, \qquad f_\lambda''(c)=\frac1{2c^3}>0.$$

所以固定 `lambda` 时存在唯一极小点

$$\boxed{ c_*(\lambda) =\sqrt{\frac2{\sqrt\pi\sqrt\lambda}} =\frac{\sqrt2}{\pi^{1/4}\lambda^{1/4}}. }$$

相应地

$$\boxed{ d_*(\lambda) =\frac1{\sqrt{c_*(\lambda)\lambda}} =\frac{\pi^{1/8}}{2^{1/4}\lambda^{3/8}}. }$$

代回后，前两项之和为

$$f_\lambda(c_*(\lambda)) =\frac{(\pi\lambda)^{1/4}}{2\sqrt2}.$$

于是得到本篇的主降维定理：

$$\boxed{ \inf_{c,d>0}\mathcal C_3(c,d) =\inf_{\lambda>0}\mathcal G(\lambda), }$$

其中

$$\boxed{ \mathcal G(\lambda) =\frac{(\pi\lambda)^{1/4}}{2\sqrt2} +\frac{\mathfrak F(\lambda)}{\sqrt\lambda}. }$$

映射 `(c,d) -> (c,lambda)` 是正象限上的双射，故这不是形式代入，而是两个优化问题的严格等价。

## 3. 两端渐近与极小值存在性

### 3.1 `lambda -> infinity`

对几乎处处的 `(t,y) in (0,1)^2`，

$$v_{\lambda t(1-t)}(y)\to y(1-y).$$

又有统一控制

$$(1-y)\sqrt{\frac2\pi v_{\lambda t(1-t)}(y)} \le (1-y)\sqrt{\frac2\pi y(1-y)},$$

右侧可积。由 dominated convergence，

$$\begin{aligned} \mathfrak F(\lambda) &\longrightarrow \sqrt{\frac2\pi} \int_0^1(1-y)\sqrt{y(1-y)}\,dy\\ &=\sqrt{\frac2\pi} B\!\left(\frac32,\frac52\right)\\ &=\boxed{\frac{\sqrt{2\pi}}{16}}. \end{aligned}$$

因此

$$\mathcal G(\lambda) \sim\frac{(\pi\lambda)^{1/4}}{2\sqrt2} \to\infty.$$

### 3.2 `lambda -> 0`

小时间 heat kernel 在每个 interval endpoint 附近收敛到实直线 Gaussian boundary layer。若 `y` 与 `0,1` 保持正距离，则两个边界互不相交，并且

$$v_s(y) \sim 2\sqrt s \int_{-\infty}^{\infty} \Phi(u)(1-\Phi(u))\,du.$$

恒等式

$$\int_{-\infty}^{\infty} \Phi(u)(1-\Phi(u))\,du =\frac1{\sqrt\pi}$$

可由两个独立标准正态变量 `G_1,G_2` 直接验证：左侧等于 `E[(G_2-G_1)_+]`，而 `G_2-G_1` 服从 `N(0,2)`。因此

$$\boxed{ v_s(y)\sim\frac{2\sqrt s}{\sqrt\pi}. }$$

标准一维 heat-kernel 边界估计还给出

$$v_s(y)\le C\min\{y,1-y,\sqrt s\}.$$

因此 `y` 的两个宽度为 `O(s^(1/2))` 的端点层贡献为 `O(s^(3/4))=o(s^(1/4))`，而完整 `y`-积分为 `O(s^(1/4))`。先在 compact interior 上使用上述局部极限，再以这个统一界移除 `y` 截断；对 `t` 则由 `[t(1-t)]^(1/4)` 作 dominated convergence，得到

$$\begin{aligned} \mathfrak F(\lambda) &\sim \int_0^1\int_0^1 (1-y)\frac{2}{\pi^{3/4}} \bigl(\lambda t(1-t)\bigr)^{1/4} \,dy\,dt\\ &=\boxed{ \frac{B(5/4,5/4)}{\pi^{3/4}}\lambda^{1/4} }. \end{aligned}$$

特别地，

$$\frac{\mathfrak F(\lambda)}{\sqrt\lambda} \sim \frac{B(5/4,5/4)}{\pi^{3/4}}\lambda^{-1/4} \to\infty.$$

### 3.3 存在性定理

`v_s(y)` 关于 `s` 连续，且上面的 `sqrt(y(1-y))` envelope 可积，所以 `mathfrak F`、进而 `mathcal G` 在 `(0,infinity)` 上连续。两端渐近说明 `mathcal G` 是 coercive 的：

$$\boxed{ \mathcal G(\lambda)\to\infty \quad (\lambda\downarrow0\;\text{或}\;\lambda\to\infty). }$$

因此每条最小化序列都最终落在某个紧区间内，Weierstrass 定理给出：

$$\boxed{ \mathcal G\text{ 在 }(0,\infty)\text{ 上至少有一个全局极小点。} }$$

这只证明存在性，不证明极小点唯一。

## 4. 导数与驻点方程

对 `s>0`，逐项微分绝对收敛的 Fourier series 得到

$$\partial_s v_s(y) =8\sum_{\nu=1}^{\infty} \sin^2(\pi\nu y)e^{-4\pi^2s\nu^2}.$$

局部 heat-kernel bounds 给出 interior 中的尺度

$$v_s(y)=O(\sqrt s), \qquad \partial_s v_s(y)=O(s^{-1/2})$$

并且在对 `y` 积分后有统一估计

$$\int_0^1 (1-y)\frac{\partial_s v_s(y)}{\sqrt{v_s(y)}}\,dy \le Cs^{-3/4}.$$

乘上 `t(1-t)` 后，微分 integrand 在 `t=0,1` 附近为 `O(t^(1/4))` 或其反射，因而可积。在任意紧 `lambda` 区间上可用同一 envelope，故可交换 `lambda` 微分与二重积分：

$$\boxed{ \mathfrak F'(\lambda) =\int_0^1\int_0^1 (1-y) \frac{t(1-t)\,\partial_s v_s(y)|_{s=\lambda t(1-t)}} {\sqrt{2\pi v_{\lambda t(1-t)}(y)}} \,dy\,dt. }$$

从而

$$\mathcal G'(\lambda) =\frac{\pi^{1/4}}{8\sqrt2}\lambda^{-3/4} +\frac{\mathfrak F'(\lambda)}{\sqrt\lambda} -\frac{\mathfrak F(\lambda)}{2\lambda^{3/2}}.$$

每个内点极小值都满足

$$\boxed{ \lambda\mathfrak F'(\lambda) -\frac12\mathfrak F(\lambda) +\frac{\pi^{1/4}}{8\sqrt2}\lambda^{3/4} =0. }$$

本篇没有证明 `mathcal G'` 只变号一次，也没有证明 `mathcal G` 的凸性。

## 5. 数值计算与误差边界

工具 `tools/shell_sort_three_pass_critical_optimize.py` 使用：

1. `(t,y)` 上的 Gauss--Legendre tensor quadrature；
2. `v_s(y)` 的 Fourier series；
3. 上节的解析导数，而非有限差分；
4. 对 `log(lambda)` 的有界最小化与对 `mathcal G'` 的 Brent root search。

### 5.1 Fourier 截断的全积分尾界

设只保留 `1<=nu<=K`。被省略的 variance 尾项满足

$$0\le\delta_K(t,y) \le \frac2{\pi^2} \sum_{\nu>K}\frac{e^{-4\pi^2\lambda t(1-t)\nu^2}}{\nu^2}.$$

利用 `sqrt(sum a_nu)<=sum sqrt(a_nu)`、在 `0<=t<=1/2` 上的 `t(1-t)>=t/2` 及关于 `t=1/2` 的对称性，可得

$$\boxed{ 0\le \mathfrak F_K(\lambda)-\mathfrak F(\lambda) \le \frac1{\pi^{7/2}\lambda K^2}. }$$

因此在最终计算的 `lambda>=0.01`、`K=1200` 上，整个二重积分的 Fourier 截断误差不超过约 `1.27*10^(-6)`；在数值极小点附近不超过约 `2.7*10^(-8)`。这一定量控制包括 `t=0,1` 的连续 endpoint layers，不只控制 quadrature nodes。

Gauss--Legendre 求积误差另由分辨率加倍检查；当前工具尚未使用 interval arithmetic，因此下面的区间不是机器证明的 interval-Newton certificate。

### 5.2 分辨率稳定性

搜索区间取 `0.01<=lambda<=100`。结果如下：

| quadrature points | Fourier terms | `lambda` | `c` | `d` | `mathcal G` |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 80 | 200 | 0.4724420571 | 1.281269216 | 1.285303021 | 0.6082717971 |
| 160 | 500 | 0.4724381238 | 1.281271882 | 1.285307034 | 0.6082702295 |
| 240 | 800 | 0.4724376149 | 1.281272227 | 1.285307553 | 0.6082700200 |
| 320 | 1200 | 0.4724374703 | 1.281272325 | 1.285307700 | 0.6082699596 |

最后一行还给出

$$\mathfrak F(\lambda)\approx0.1498628934, \qquad \mathfrak F'(\lambda)\approx0.01666880774.$$

在同一分辨率下，

$$\mathcal G'(0.4723)\approx-3.31\times10^{-5}, \qquad \mathcal G'(0.4726)\approx3.91\times10^{-5}.$$

扫描区间内只发现一个驻点 bracket。综合 Fourier 尾界和求积分辨率稳定性，采用保守数值定位

$$\boxed{ 0.4723<\lambda_*<0.4726, }$$

以及

$$\boxed{ 1.2811<c_*<1.2815, \qquad 1.2851<d_*<1.2856, }$$

$$\boxed{ 0.6081<\mathcal C_{3,*}<0.6085. }$$

中心估计为

$$\boxed{ \lambda_*\approx0.4724375, \quad c_*\approx1.2812723, \quad d_*\approx1.2853077, \quad \mathcal C_{3,*}\approx0.6082700. }$$

这里“数值上唯一”只表示所有已测试分辨率与扫描范围均只见一个驻点；它不是解析唯一性定理。上面的保守区间同样是尾项受控、分辨率稳定的数值定位，而不是严格 interval arithmetic 证书。

## 6. Gap 预测与结论边界

在 `h=mg+1` 临界构造族内部，连续 functional 给出的 gap 预测是

$$\boxed{ h\approx1.28127\sqrt n, \qquad g\approx1.28531n^{1/4}. }$$

本篇已经证明：

- 二维正象限优化与一维 `lambda` 优化严格等价；
- `mathcal G` 连续、两端发散，故全局极小点至少存在一个；
- 每个内点极小值满足显式驻点方程；
- 当前数值分辨率下只观察到一个驻点，并得到上述稳定定位。

本篇没有证明：

- `mathcal G` 的解析唯一极小点；
- 一般 residue 临界 family 具有同一个 functional；
- 所有整数三趟 gaps 的全局最优点位于该窗口；
- 离散整数 argmin consistency；
- matching `Omega(n^(3/2))` 全局下界。

因此就本篇自身而言，规范表述是：**`h=mg+1` 临界构造族内部的连续最优系数**，不能简写为“三趟 Shellsort 的全局最优 gaps”。

**后续状态：**第 48 篇已证明全部互质 residues 对固定 `(c,d)` 具有相同临界主常数；第 49–51 篇严格排除了全部固定非互质 gcd 临界竞争；第 52–55 篇进一步完成全局 localization、全部整数 gaps 的主常数极限和集合形式的整数 argmin consistency。第 56 篇再用解析端点排除、FLINT/Arb 全局值分离与 compact interval 严格凸性证书证明 `G` 的全局极小点唯一。十位小数中心的逐位 interval certification 和整数二阶 rounding 仍未解决。
