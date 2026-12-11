# 一般互质 gaps 的第三趟 residual 平方根改进

第 39、41 篇分别证明了 `h congruent ±1 (mod g)` 两个子族的第三趟 residual 界，第 42 篇进一步证明：均匀参考 residue 下的一阶 Fourier response 对每个互质 residue 都严格消失。本篇统一剩余二阶估计，得到一般互质参数的定理。

## 主定理

若

$$1<g<h, \qquad \gcd(h,g)=1, \qquad n\ge4h,$$

则

$$\boxed{ M_3(n;h,g) =\psi(h,g)n +O(g^3h^{3/2}), }$$

其中 implied constant 对全部 `n,h,g` 一致。

这在 `n>=4h` 的一般互质参数范围内证明了 Janson–Knuth 1997 §10 提出的 `O(g^3h^(3/2))` 改进。它不证明同节的 residual 非正猜想，也不涉及非互质 gaps。

## 1. 一般 interval-count observable

写

$$h=mg+r, \qquad 1\le r<g, \qquad \gcd(r,g)=1.$$

固定位置 `l`，令

$$b=l\bmod h.$$

条件于独立连续键值 `X_l=t`。第 `k` 条 `h`-chain 中小于 `X_l` 的元素数满足

$$B_{k,l}(t) \sim\mathrm{Binomial}(c_{k,l},t)$$

且各 chain counters 独立。最终 list residue 是

$$J_{k,l}(t) =(k+rB_{k,l}(t))\bmod g.$$

对 step distance `1<=d<g`，写

$$t_d=[rd]_g$$

并定义

$$H^{(r)}_{a,d} =\{a+r,a+2r,\ldots,a+dr\}\pmod g.$$

该距离在 anchor `a` 处 active，当且仅当数值 endpoint 大于 anchor，即

$$0\le a<g-t_d.$$

令

$$Z^{(r)}_{a,d}(t) =\sum_{k\ne b} \mathbf1\{J_{k,l}(t)\in H^{(r)}_{a,d}\},$$

$$c_{r,d} =\left\lfloor\frac{hd}{g}\right\rfloor =md+\left\lfloor\frac{rd}{g}\right\rfloor.$$

参考 residue 的分布记为

$$\pi_{l,t}(a) =\Pr(J_{b,l}(t)=a), \qquad \varepsilon_{l,t}(a) =\pi_{l,t}(a)-\frac1g.$$

则精确 continuous observable 是

$$\boxed{ I_l(t) = \sum_{a=0}^{g-1} \pi_{l,t}(a) \sum_{\substack{1\le d<g\\ a<g-t_d}} \mathbb E \left|Z^{(r)}_{a,d}(t)-c_{r,d}\right|. }$$

第 39 篇的 beta-integral identity 不依赖 `r`，所以

$$\boxed{ M_3(n;h,g) =\sum_{l=0}^{n-1}\int_0^1I_l(t)\,dt. }$$

## 2. Uniform baseline 与线性响应

令

$$M=h-1, \qquad p_d=\frac dg,$$

$$D_{r,d} =\mathbb E \left| \mathrm{Binomial}(M,p_d)-c_{r,d} \right|,$$

$$\theta_{r,d} =\mathbb E\Delta|\cdot-c_{r,d}| \left( \mathrm{Binomial}(M-1,p_d) \right).$$

第 42 篇证明

$$D_{r,g-d}=D_{r,d}, \qquad \theta_{r,g-d}=-\theta_{r,d}.$$

距离 `d` 有 `g-t_d` 个 active anchors，而互补距离 `g-d` 有 `t_d` 个。因此 uniform-residue 零频项为

$$\sum_{d=1}^{g-1} \frac{g-t_d}{g}D_{r,d} =\frac12\sum_{d=1}^{g-1}D_{r,d} =\psi(h,g).$$

对每个 active `(a,d)`，令

$$p_{k,a,d}(t) =\Pr(J_{k,l}(t)\in H^{(r)}_{a,d}),$$

$$\beta^{(r)}_{a,d}(t) =\sum_{k\ne b} \left(p_{k,a,d}(t)-\frac dg\right),$$

$$\bar p_{a,d} =\frac1M\sum_{k\ne b}p_{k,a,d}, \qquad V^{(r)}_{a,d} =\sum_{k\ne b}(p_{k,a,d}-\bar p_{a,d})^2.$$

第 37、38 篇的 Poisson-binomial balancing lemma 对任意整数中心适用，故

$$\boxed{ \mathbb E|Z^{(r)}_{a,d}-c_{r,d}| =D_{r,d} +\theta_{r,d}\beta^{(r)}_{a,d} +R^\mathrm{shift}_{a,d} +R^\mathrm{het}_{a,d}. }$$

并且

$$|R^\mathrm{shift}_{a,d}| \le C\frac{|\beta^{(r)}_{a,d}|^2} {\max\{1,\bar\sigma_{a,d}\}},$$

$$-C\min\left\{ \bar\sigma_{a,d}, \frac{V^{(r)}_{a,d}}{\bar\sigma_{a,d}} \right\} \le R^\mathrm{het}_{a,d}\le0,$$

其中

$$\bar\sigma_{a,d}^2 =M\bar p_{a,d}(1-\bar p_{a,d}).$$

标准 binomial 局部集中界还给出

$$\boxed{ |\theta_{r,d}| \le C\min\left\{ 1, \frac{g}{\sqrt{h\,d(g-d)}} \right\}. }$$

这里阈值与 `Binomial(h-2,d/g)` 均值之差小于 `2`，所以常数对 `r` 一致。特别地，

$$\boxed{ \sum_{d=1}^{g-1}|\theta_{r,d}| \le C\frac g{\sqrt h}. }$$

## 3. 一阶项的普适消失

第 42 篇的 group-algebra identity 是

$$k_{r,d}-k_{r,g-d} =(d-t_d)\mathbf1_{\mathbb Z_g}.$$

所以全部非零 characters 上

$$K_{r,d}(\nu)=K_{r,g-d}(\nu).$$

与 `theta` 反对称配对后，得到精确有限恒等式

$$\boxed{ \frac1g \sum_{a=0}^{g-1} \sum_{\substack{1\le d<g\\ a<g-t_d}} \theta_{r,d}\beta^{(r)}_{a,d}(t) =0. }$$

这消除了唯一没有二次小量的 nonreference response。

## 4. 收缩后的 aggregate discrepancy

写

$$n=Lh+\rho, \qquad 0\le\rho<h,$$

并令

$$\omega=e^{2\pi i/g}, \qquad q_\nu(t)=1-t+t\omega^{r\nu}.$$

非参考 chains 的 aggregate coefficient 为

$$\boxed{ A_{\nu,b}(t) =q_\nu(t)^L \left[ P_r(\omega^\nu) +(q_\nu(t)-1)P_\rho(\omega^\nu) -\omega^{\nu b}q_\nu(t)^{\mathbf1_{b<\rho}} \right], }$$

其中

$$P_s(z)=\sum_{u=0}^{s-1}z^u.$$

单独估计 `A_(nu,b)` 会损失一个可达 `r` 的因子。正确对象是它与 step interval character 的乘积。令

$$S^{(r)}_\nu(a,d) =\sum_{u=1}^d \omega^{-\nu(a+ru)}.$$

去掉无关的 anchor phase，写

$$T_{r,d}(z)=\sum_{u=1}^d z^{-ru}, \qquad s=\rho\bmod g.$$

在每个非零 character `z^g=1` 上，`P_rho(z)=P_s(z)`，并有两个精确 telescoping identity：

$$\boxed{ T_{r,d}(z)P_r(z) =z^{-t_d}P_{t_d}(z), }$$

以及

$$\boxed{ T_{r,d}(z)(q_\nu-1)P_\rho(z) =t(1-z^{-t_d})P_s(z). }$$

第一式是一个自然循环 interval 的 character；第二式是两个循环 intervals 之差的 character，乘上标量 `t`。最后的 reference correction 只是一个 step interval character。因此 Fourier inversion 后，每一项都是模 `g` binomial walk 与至多常数个 interval indicators 的配对。

令

$$\tau(t) =\frac{n\min(t,1-t)}{hg^2}.$$

由

$$|q_\nu(t)|^2 =1-4t(1-t) \sin^2\frac{\pi r\nu}{g}$$

以及 `nu -> r*nu mod g` 对非零频率的置换，更明确地得到

$$|\beta^{(r)}_{a,d}(t)| \le C\min\left\{ 1, \sum_{u=1}^{g-1}e^{-c\tau(t)j_u^2} \right\}.$$

这里 `j_u=min(u,g-u)`。把 `tau<=1` 与 `tau>1` 分开，右侧可统一吸收到指数 envelope：

$$\boxed{ |\beta^{(r)}_{a,d}(t)| \le Ce^{-c\tau(t)}. }$$

这里先完成 interval contraction 再估计；若先对 `A_(nu,b)` 取绝对值，便看不到上述离散差分抵消。

该界还说明

$$\max\{1,\bar\sigma_{a,d}\} \asymp \max\left\{ 1, \frac{\sqrt{h\,d(g-d)}}g \right\}$$

一致成立，因为真实平均数与 uniform 平均数只差绝对常数。

## 5. 一般 step intervals 的二阶 Parseval 界

对固定 `(a,d)`，乘法 `x -> rx` 是 `Z_g` 的自同构。因此

$$\boxed{ \sum_{\nu=1}^{g-1} |S^{(r)}_\nu(a,d)|^2 =d(g-d). }$$

这是本项目未归一化 DFT 约定下的形式。

将 chain indices 按 `k mod g` 分组。等容量部分中，每个 residue 至多出现 `m+1<=2h/g` 次；容量前缀部分多一个因子 `q_nu-1`，但同一 Parseval 计算仍适用。去掉 reference chain 只会减小未中心化平方和。因此

$$\boxed{ V^{(r)}_{a,d}(t) \le C\frac h{g^2} \sum_{\nu=1}^{g-1} |S^{(r)}_\nu(a,d)|^2 |q_\nu(t)|^{2L}. }$$

当 `n>=4h` 时，`L` 与 `n/h` 一致可比。频率置换后应用上一式的 Parseval 能量，得到

$$\boxed{ V^{(r)}_{a,d}(t) \le Ch\frac{d(g-d)}{g^2} e^{-c\tau(t)}. }$$

所有常数均与 `r` 无关。

## 6. 四项连续积分

### 6.1 Reference-weight term

令

$$W_r(a) =\sum_{\substack{1\le d<g\\ a<g-t_d}}D_{r,d}.$$

由 `D_(r,d)<=C sqrt(h)`，每个非零 Fourier coefficient 粗界为

$$|\widehat W_r(\nu)|\le Cg\sqrt h.$$

参考 residue 的非零频率 multiplier 是 `q_nu(t)^(c_(b,l))`。已有连续积分界

$$\int_0^1|q_\nu(t)|^{c_{b,l}}\,dt \le C\frac{hg^2}{n\,j_{r\nu}^2},$$

其中

$$j_\mu=\min(\mu,g-\mu).$$

频率置换保持 `sum 1/j_mu^2=O(1)`，故

$$\boxed{ \int_0^1 \left| \sum_a\varepsilon_{l,t}(a)W_r(a) \right|dt =O\left(\frac{g^3h^{3/2}}n\right). }$$

### 6.2 `epsilon beta` cross term

参考 residue 偏差满足

$$\int_0^1 \sum_a|\varepsilon_{l,t}(a)|\,dt \le C\frac{hg^2}n.$$

结合第 2、4 节，

$$\begin{aligned} &\int_0^1 \left| \sum_a\varepsilon_{l,t}(a) \sum_{d\text{ active at }a} \theta_{r,d}\beta^{(r)}_{a,d}(t) \right|dt\\ &\qquad \le C\frac g{\sqrt h} \int_0^1\sum_a|\varepsilon_{l,t}(a)|dt\\ &\qquad =O\left(\frac{g^3\sqrt h}n\right). \end{aligned}$$

它严格包含于目标量级。

### 6.3 Heterogeneity remainder

使用

$$\min\left\{\bar\sigma,\frac V{\bar\sigma}\right\} \le\sqrt V$$

以及第 5 节，

$$|R^\mathrm{het}_{a,d}(t)| \le C\frac{\sqrt{h\,d(g-d)}}g e^{-c\tau(t)}.$$

又有

$$\sum_{d=1}^{g-1}\sqrt{d(g-d)}=O(g^2)$$

和

$$\int_0^1e^{-c\tau(t)}dt =O\left(\frac{hg^2}n\right).$$

因此

$$\boxed{ \int_0^1 \sum_a\pi_{l,t}(a) \sum_{d\text{ active at }a} |R^\mathrm{het}_{a,d}(t)|dt =O\left(\frac{g^3h^{3/2}}n\right). }$$

### 6.4 Mean-shift remainder

由第 4 节的 beta envelope 和方差可比性，

$$|R^\mathrm{shift}_{a,d}(t)| \le C \frac{e^{-c\tau(t)}} {\max\{1,\sqrt{h\,d(g-d)}/g\}}.$$

而

$$\sum_{d=1}^{g-1} \frac1{\max\{1,\sqrt{h\,d(g-d)}/g\}} \le C\frac g{\sqrt h}.$$

故

$$\boxed{ \int_0^1 \sum_a\pi_{l,t}(a) \sum_{d\text{ active at }a} |R^\mathrm{shift}_{a,d}(t)|dt =O\left(\frac{g^3\sqrt h}n\right), }$$

同样低于目标量级。

## 7. 封口

把 uniform baseline、精确一阶抵消和第 6 节四项合并，对每个位置一致得到

$$\boxed{ \int_0^1 |I_l(t)-\psi(h,g)|dt =O\left(\frac{g^3h^{3/2}}n\right). }$$

最后使用 continuous identity：

$$\begin{aligned} |M_3(n;h,g)-\psi(h,g)n| &\le \sum_{l=0}^{n-1} \int_0^1|I_l(t)-\psi(h,g)|dt\\ &=O(g^3h^{3/2}). \end{aligned}$$

这证明主定理。

## 8. 精确 oracle

新增

`tools/shell_sort_general_residue_identity.py`。

它对任意互质 `(h,g)` 实现：

- 一般 `r`-step intervals 与 active-anchor 条件；
- counter observable 的连续 beta integral；
- uniform zero mode `=psi(h,g)`；
- continuous integral `=` 现有三趟 count-vector DP 的 `final_moves`。

完整验证 `n<=10` 的全部可用互质实例：

$$\boxed{ 58\text{ 个 }(n,h,g)\text{ 实例，0 个预算跳过，全部精确通过。} }$$

其中覆盖 13 个不同 `(g,r)` pairs，完成 358 个 uniform zero-mode checks。

复现：

```powershell
python -B tools\shell_sort_general_residue_identity.py `
    --verify-through 10 `
    --state-budget 20000 `
    --uniform-budget 20000
```

## 9. 文献与结论边界

Janson–Knuth 1997 Theorem 1 已证明一般互质参数的

$$M_3(n;h,g) =\psi(h,g)n+O(g^3h^2).$$

同文 §10 提出误差可能改进为 `O(g^3h^(3/2))`。第 39、41 篇只覆盖 `h congruent ±1 (mod g)`；本篇借助第 42 篇的普适一阶 kernel reflection 和统一二阶稳定性，在 `n>=4h` 下覆盖全部互质 `(h,g)`。

准确可写：

> 本项目在 `1<g<h`、`gcd(h,g)=1`、`n>=4h` 的统一参数范围内证明了 Janson–Knuth §10 所提出的第三趟误差平方根改进。

仍不能写：

- residual 非正猜想已经证明；
- 非互质 gaps 已覆盖；
- `g^3h^(3/2)` 是 sharp；
- 三趟全局最优 gaps 或最优常数已经得到；
- `n<4h` 也由本定理统一覆盖。
