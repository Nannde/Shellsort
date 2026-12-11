# 三趟临界窗口的 heat-kernel 第三趟极限

第 44 篇证明当前五项 comparison upper envelope 的唯一临界幂尺度是

$$h=\Theta(\sqrt n), \qquad g=\Theta(n^{1/4}).$$

在该尺度中

$$\Lambda=\frac{n}{hg^2}$$

趋于有限正常数，counter residues 并不会完全混合到均匀分布。因此不能期待第三趟 residual 在整个临界窗口中一致成为 `o(n^(3/2))`。

本篇只处理最干净的互质构造族

$$h=mg+1$$

并计算第三趟的完整临界主项。

## 1. 主定理

设整数序列满足

$$h_n=m_ng_n+1,$$

$$\frac{h_n}{\sqrt n}\longrightarrow c>0, \qquad \frac{g_n}{n^{1/4}}\longrightarrow d>0.$$

令

$$\lambda=\frac1{cd^2}.$$

对 `s>0`，定义单位圆 `R/Z` 上的 heat kernel

$$\boxed{ K_s(x) =1+2\sum_{\nu=1}^{\infty} e^{-2\pi^2s\nu^2}\cos(2\pi\nu x). }$$

对区间比例 `0<=y<=1`，令

$$P_{s,y}(x) =\int_0^yK_s(u-x)\,du$$

和

$$\boxed{ v_s(y) =\int_0^1P_{s,y}(x) \bigl(1-P_{s,y}(x)\bigr)\,dx. }$$

在 `s=0` 时按极限定义 `v_0(y)=0`。则第三趟剩余 inversions 满足

$$\boxed{ \frac{M_3(n;h_n,g_n)}{n^{3/2}} \longrightarrow \mathcal M_3(c,d), }$$

其中

$$\boxed{ \mathcal M_3(c,d) =d\sqrt c \int_0^1\int_0^1 (1-y) \sqrt{\frac{2}{\pi} v_{\lambda t(1-t)}(y)} \,dy\,dt. }$$

该极限不需要选择 phase subsequence。

## 2. Heat-kernel variance 的显式 Fourier 公式

区间指示函数的非零 Fourier coefficient 满足

$$\left| \widehat{\mathbf1_{(0,y]}}(\nu) \right|^2 =\left( \frac{\sin(\pi\nu y)}{\pi\nu} \right)^2.$$

而 `K_s` 的第 `nu` 个 Fourier multiplier 是

$$e^{-2\pi^2s\nu^2}.$$

Parseval 因而给出

$$\int_0^1P_{s,y}(x)^2\,dx =y^2 +2\sum_{\nu=1}^{\infty} \left( \frac{\sin(\pi\nu y)}{\pi\nu} \right)^2 e^{-4\pi^2s\nu^2}.$$

所以

$$\boxed{ v_s(y) =y(1-y) -2\sum_{\nu=1}^{\infty} \left( \frac{\sin(\pi\nu y)}{\pi\nu} \right)^2 e^{-4\pi^2s\nu^2}. }$$

利用

$$y(1-y) =2\sum_{\nu=1}^{\infty} \left( \frac{\sin(\pi\nu y)}{\pi\nu} \right)^2,$$

也可写成显然非负的形式

$$\boxed{ v_s(y) =2\sum_{\nu=1}^{\infty} \left( \frac{\sin(\pi\nu y)}{\pi\nu} \right)^2 \left(1-e^{-4\pi^2s\nu^2}\right). }$$

这使临界函数成为可直接数值计算的绝对收敛 Fourier–integral functional。

还有概率解释：若 `U` 在圆上均匀，`W_s` 是时间 `s` 的 wrapped Gaussian，则

$$P_{s,y}(U) =\Pr(U+W_s\in(0,y]\mid U).$$

因此

$$0\le v_s(y)\le y(1-y).$$

当 `s>0` 且 `0<y<1` 时，上界严格；当 `s->infinity` 时，`v_s(y)->y(1-y)`。

## 3. 固定 frequency 的 counter 极限

写

$$n=Lh+\rho, \qquad 0\le\rho<h.$$

在 `h=mg+1` 中，给定 `X_l=t` 后 counter multiplier 是

$$q_\nu(t) =1-t+t e^{2\pi i\nu/g}.$$

对固定整数 `nu`，Taylor 展开给出

$$\log q_\nu(t) =\frac{2\pi i\nu t}{g} -\frac{2\pi^2\nu^2t(1-t)}{g^2} +O\left(\frac{|\nu|^3}{g^3}\right).$$

因为

$$\frac L{g^2}\longrightarrow\lambda$$

且

$$\frac L{g^3}\longrightarrow0,$$

所以去掉公共平移 phase 后

$$\boxed{ e^{-2\pi i\nu Lt/g} q_\nu(t)^L \longrightarrow e^{-2\pi^2\lambda t(1-t)\nu^2}. }$$

长度为 `L+1` 的 chains 多出的一个 `q_nu(t)` 趋于 `1`，故不改变极限。

同时有统一 Gaussian envelope：对

$$j_\nu=\min(|\nu|,g-|\nu|),$$

$$|q_\nu(t)|^L \le \exp\left( -c_0\frac L{g^2} t(1-t)j_\nu^2 \right).$$

这允许在固定 frequency convergence 之后对全部 characters 使用 dominated convergence。

## 4. 为什么公共 phase 不产生 subsequence 参数

单条 chain 的 residue law 的确含有

$$\alpha_n(t)=\frac{Lt}{g}\pmod1$$

这一可能不收敛的公共平移。这里不需要固定 `alpha_n(t)` 的子列，原因有两层。

第一，interval probability 只通过 chain 起点、anchor 和公共 phase 的相对位置进入。把所有 residues 同时平移不会改变 interval-count variance。

第二，对 `l` 求和时，参考 chain index `b=l mod h` 的起始 residues 渐近均匀。`h=mg+1` 中每个模 `g` residue 出现 `m` 次，只有 residue `0` 多一次；不同 chain lengths 造成的权重差也为低阶。与任意公共平移卷积后，参考 anchor 的平均极限仍是圆上的均匀测度。

因此相位只平移变量 `x`，而

$$v_s(y) =\int_0^1P_{s,y}(x)(1-P_{s,y}(x))\,dx$$

具有平移不变性。极限 `M_3(c,d)` 是唯一的，不含额外 `vartheta` 参数。

## 5. Interval-count Poisson-binomial CLT

固定

$$0<t<1, \qquad 0<y<1,$$

并取 `d/g->y`。给定 reference anchor 后，长度 `d` 的 interval count 是

$$Z_{a,d} =\sum_{k\ne b} \mathbf1\{J_{k,l}\in(a,a+d]\}.$$

这些 indicators 在条件 `X_l=t` 下独立。第 `k` 项的成功概率是 wrapped-binomial law 对相应 interval 的质量。

由于 `h=mg+1`，chain starting residues 的经验测度趋于圆上的均匀测度。第 3 节的 Fourier convergence 与 Gaussian envelope 给出

$$\frac1h \mathrm{Var}(Z_{a,d}\mid X_l=t) \longrightarrow v_{\lambda t(1-t)}(y).$$

第 39 篇的 aggregate discrepancy 界还给出

$$\mathbb EZ_{a,d}-md=O(1)$$

一致成立，所以整数中心 `md` 与真实均值之差除以 `sqrt(h)` 后消失。

若极限方差为正，bounded triangular-array Lindeberg theorem 给出

$$\frac{Z_{a,d}-\mathbb EZ_{a,d}}{\sqrt h} \Longrightarrow N\left(0,v_{\lambda t(1-t)}(y)\right).$$

二阶矩一致有界保证绝对值的一致可积性，因此

$$\boxed{ \frac1{\sqrt h} \mathbb E|Z_{a,d}-md| \longrightarrow \sqrt{\frac2\pi v_{\lambda t(1-t)}(y)}. }$$

若极限方差为零，同一结论直接由 Cauchy–Schwarz 得到。

## 6. Active-anchor Riemann sum

在 `h=mg+1` 中，step distance 就是数值 list distance。anchor `a` 的 active distances 是

$$1\le d<g-a.$$

第 4 节说明，对全部位置 `l` 平均后，`a/g` 渐近均匀。于是 active `(a,d)` 三角域的 Riemann sum 满足

$$\begin{aligned} &\frac1{g\sqrt h} \sum_a\Pr(J_{b,l}=a) \sum_{d=1}^{g-1-a} \mathbb E|Z_{a,d}-md|\\ &\qquad\longrightarrow \int_0^1\int_0^{1-x} \sqrt{\frac2\pi v_{\lambda t(1-t)}(y)} \,dy\,dx\\ &\qquad= \int_0^1 (1-y) \sqrt{\frac2\pi v_{\lambda t(1-t)}(y)} \,dy. \end{aligned}$$

这里第一行应理解为再对 `l` 取平均；单个固定 `l` 的 anchor law 不必均匀。

对极限交换，使用统一支配

$$\frac1{\sqrt h} \mathbb E|Z_{a,d}-md| \le C.$$

它由 `Var(Z)<=h/4` 和 mean discrepancy `O(1)` 得到。`t`、`x`、`y` 的积分域有限，因此固定点 CLT、Gaussian Fourier envelope 与该支配界足以完成 Riemann-sum/dominated-convergence 交换。端点 `t=0,1` 或 `y=0,1` 的极限为零，且不产生额外边界质量。

最后

$$g\sqrt h \sim d\sqrt c\,n^{1/2}.$$

代入精确 continuous identity

$$M_3(n;h,g) =\sum_l\int_0^1I_l(t)\,dt$$

便得到第 1 节主定理。

## 7. Yao 系数与临界 residual

第 30 篇记录

$$\psi(h,g) =g\sqrt{\frac{\pi h}{128}} +O(g^{-1/2}h^{1/2}) +O(gh^{-1/2}).$$

在当前尺度上，两个误差项乘 `n` 后都是 `o(n^(3/2))`，所以

$$\boxed{ \frac{\psi(h,g)n}{n^{3/2}} \longrightarrow d\sqrt{\frac{\pi c}{128}}. }$$

完全混合极限满足

$$\begin{aligned} &\int_0^1(1-y) \sqrt{\frac2\pi y(1-y)}\,dy\\ &\qquad= \sqrt{\frac2\pi} B\left(\frac32,\frac52\right) =\frac{\sqrt{2\pi}}{16}. \end{aligned}$$

并且

$$d\sqrt c\frac{\sqrt{2\pi}}{16} =d\sqrt{\frac{\pi c}{128}}.$$

因此定义

$$\boxed{ \mathcal R_\mathrm{crit}(c,d) =\mathcal M_3(c,d) -d\sqrt{\frac{\pi c}{128}}. }$$

便有真正的 residual 临界极限：

$$\boxed{ \frac{M_3(n;h,g)-\psi(h,g)n}{n^{3/2}} \longrightarrow \mathcal R_\mathrm{crit}(c,d). }$$

对每个有限 `c,d>0`，`lambda=1/(cd^2)` 有限且为正。因为

$$v_{\lambda t(1-t)}(y)<y(1-y)$$

在几乎处处的 `(t,y) in (0,1)^2` 上严格成立，所以

$$\boxed{ \mathcal R_\mathrm{crit}(c,d)<0. }$$

特别地，临界窗口中的 residual 确实具有 `n^(3/2)` 级非零 leading contribution。因此第 43 篇的 residual bound 在该窗口的 `n` 指数上不能统一改进为 `o(n^(3/2))`。

## 8. 数值 evaluator

新增

`tools/shell_sort_three_pass_heat_kernel.py`。

它使用 midpoint quadrature 和截断 Fourier series 计算

$$\mathcal M_3(c,d), \qquad d\sqrt{\frac{\pi c}{128}}, \qquad \mathcal R_\mathrm{crit}(c,d).$$

例如在

$$c=d=1, \qquad \lambda=1$$

时，`320*320` 积分网格和 320 个 Fourier modes 给出

$$\mathcal M_3(1,1)\approx0.153748,$$

$$\sqrt{\frac\pi{128}} \approx0.156664,$$

$$\mathcal R_\mathrm{crit}(1,1) \approx-0.002917.$$

这些小数只是 functional 的数值诊断，不参与解析证明。复现：

```powershell
python -B tools\shell_sort_three_pass_heat_kernel.py `
    --c 1 --d 1 `
    --t-points 320 --y-points 320 `
    --fourier-terms 320
```

## 9. 结论边界与下一步

本篇已经完成：

$$\boxed{ n^{-3/2}M_3 \text{ 的显式 heat-kernel 极限} }$$

以及临界 residual 的严格负极限常数。

本篇没有完成：

- 第二趟 `M2/n^(3/2)` 的显式临界极限；
- 总 comparison functional `C3(c,d)`；
- `c,d` 的连续优化；
- 一般互质 residue family 的 phase/arithmetic 极限；
- 全局 localization、matching lower bound 或 argmin consistency。

本篇完成时的下一步是单独推导第二趟的临界常数，再与

$$\mathcal M_1(c,d)=\frac1{4c}$$

和本篇的 `M3(c,d)` 合并。只有得到完整临界窗口 functional 后，才应优化 `(c,d)`。

**后续状态：**第 46 篇已经证明 `M2/n^(3/2)->sqrt(pi*c)/(8d)` 并合成完整临界 comparison functional；第 47 篇进一步以 `lambda=1/(cd^2)` 将其严格降为一维优化；第 48 篇通过 counter walk 与 active set 的同步群自同构，把本篇的第三趟极限推广到全部互质临界 residues。

第 52 篇进一步把本篇的 heat variance 机制提升为有限圆群正项 energy 下界，在全部 mixing scales 上证明一般互质第三趟 lower envelope；该后续定理不依赖本篇的临界极限交换。
