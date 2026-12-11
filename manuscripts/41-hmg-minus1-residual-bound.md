# `h=mg-1` 的反对称中心与第三趟 residual 界

第 39 篇证明了 `h=mg+1` 子族上的 Janson–Knuth 平方根改进。本篇处理第二个自然无限子族

$$h=mg-1, \qquad m\ge2, \qquad n\ge4h.$$

结论相同：

$$\boxed{ M_3(n;mg-1,g) =\psi(mg-1,g)n +O(g^3(mg-1)^{3/2}). }$$

## 1. `-1` residue geometry

条件于 `X_l=t`，第 `k` 条 `h`-chain counter 为

$$B_{k,l}(t) \sim\mathrm{Binomial}(c_{k,l},t)$$

且彼此独立。因为

$$h\equiv-1\pmod g,$$

最终 residue 为

$$\boxed{ J_{k,l}(t) =(k-B_{k,l}(t))\bmod g. }$$

固定参考 residue

$$J_{r_l,l}(t)=a.$$

从 list `a` 沿步长 `-1` 到另一个数值上更大的 list，需要发生一次模 `g` 回绕。若步数为 `d`，则

$$a<d<g,$$

目标 list 为 `a-d mod g`，经过的 residue interval 是

$$\boxed{ H^-_{a,d} =\{a-1,a-2,\ldots,a-d\}\pmod g. }$$

令

$$Z^-_{a,d} =\sum_{k\ne r_l} \mathbf1\{J_{k,l}(t)\in H^-_{a,d}\}.$$

因为 `1<=d<g`，

$$\left\lfloor\frac{hd}{g}\right\rfloor =\left\lfloor md-\frac dg\right\rfloor =md-1.$$

所以精确一维 observable 为

$$\boxed{ F^-_l =\sum_{d=a+1}^{g-1} |Z^-_{a,d}-(md-1)|. }$$

## 2. 反对称 deterministic centering

令

$$M=h-1=mg-2, \qquad p_d=\frac dg, \qquad c_d=md-1.$$

均匀 residue model 中

$$Z_d^*\sim\mathrm{Binomial}(M,p_d),$$

其均值为

$$Mp_d=md-\frac{2d}{g}.$$

因此整数中心相对均值的偏移为

$$\boxed{ \delta_{g-1,d} =c_d-Mp_d =\frac{2d}{g}-1. }$$

它满足

$$\delta_{g-1,g-d} =-\delta_{g-1,d}.$$

定义

$$D_d^- =\mathbb E \left| \mathrm{Binomial}\left(M,\frac dg\right)-c_d \right|$$

和线性响应

$$\theta_d^- =\mathbb E\Delta|\cdot-c_d| \left( \mathrm{Binomial}\left(M-1,\frac dg\right) \right).$$

因为

$$c_d+c_{g-d}=M,$$

二项互补变换 `Y -> M-Y` 精确给出

$$\boxed{ D_{g-d}^-=D_d^-, \qquad \theta_{g-d}^-=-\theta_d^-. }$$

所以非零 centering 不破坏所需的反对称线性响应。

## 3. Backward intervals 的 character 对称

令

$$S_\nu^-(a,d) =\sum_{x\in H^-_{a,d}}\omega^{-\nu x} =\omega^{-\nu a} \sum_{r=1}^{d}\omega^{\nu r}.$$

对全部 active anchors 求和：

$$K_d^-(\nu) =\sum_{a=0}^{d-1}S_\nu^-(a,d).$$

写 `z=omega^nu` 和

$$A_d(z)=\sum_{a=0}^{d-1}z^{-a}.$$

则

$$K_d^-(\nu) =z^dA_d(z)^2.$$

对非零频率，完整几何和为零，所以

$$A_{g-d}(z)=-z^dA_d(z).$$

从而

$$\boxed{ K_{g-d}^-(\nu)=K_d^-(\nu) \qquad(\nu\ne0). }$$

把第 2 节的 `theta` 反对称与该 `K` 对称配对，均匀参考 residue 下的 mean-shift 一阶响应严格消失：

$$\boxed{ \frac1g \sum_{a=0}^{g-1} \sum_{d=a+1}^{g-1} \theta_d^-\beta^-_{a,d}(t) =0. }$$

因此 `delta_(g-1,d)` 不产生 residual 的新线性主项。它已经被 `psi(h,g)` 的零频基线吸收；非零频一阶扰动在 `d <-> g-d` 下抵消。

## 4. Aggregate residue discrepancy

写

$$n=Lh+\rho, \qquad0\le\rho<h,$$

并令

$$q^-_\nu(t)=1-t+t\omega^{-\nu}.$$

对非参考 chains 的 aggregate nonzero Fourier coefficient，直接求和得到

$$\boxed{ \begin{aligned} A^-_{\nu,r}(t) =(q^-_\nu)^L \bigg[& -\omega^{-\nu} -\omega^{\nu r}\\ &+(q^-_\nu-1) \left( \sum_{k=0}^{\rho-1}\omega^{\nu k} -\mathbf1_{r<\rho}\omega^{\nu r} \right) \bigg]. \end{aligned} }$$

这里使用了

$$\sum_{k=0}^{h-1}\omega^{\nu k} =-\omega^{-\nu} \qquad(h=mg-1).$$

又因为

$$(q^-_\nu-1) \sum_{k=0}^{\rho-1}\omega^{\nu k} =t(\omega^{-\nu}-\omega^{\nu(\rho-1)}),$$

prefix perturbation 仍只留下两个端点。于是

$$\boxed{ |A^-_{\nu,r}(t)| \le6|q^-_\nu(t)|^L. }$$

在物理 residue 空间，起始 residues 相对于 `(h-1)/g` 均匀质量只差两个 point deficits；prefix 和 reference correction 也都是端点差。因此 signed discrepancy 的总变差由绝对常数控制，可取

$$\boxed{ |\beta^-_{a,d}(t)|\le8. }$$

## 5. 二次不均匀度仍有 Parseval 增益

令

$$V^-_{a,d}(t) =\sum_{k\ne r_l} \left(p^-_{k,a,d}(t)-\bar p^-_{a,d}(t)\right)^2.$$

扩展回参考 chain 的原容量，只会增加平方和。等容量主项的 Fourier Gram matrix 现在满足

$$\left| \sum_{k=0}^{h-1} \omega^{(\nu-\mu)k} \right| =1 \qquad(\nu\ne\mu),$$

对角项仍为 `h`。prefix perturbation 多出 `q^-_nu-1`，与第 37 篇相同。故

$$\boxed{ V^-_{a,d}(t) \le C\frac{h}{g^2} \sum_{\nu=1}^{g-1} |S^-_\nu(a,d)|^2 |q^-_\nu(t)|^{2L}. }$$

又有 interval Parseval

$$\sum_{\nu=1}^{g-1} |S^-_\nu(a,d)|^2 =d(g-d).$$

所以当 `n>=4h` 时，令

$$\tau(t) =\frac{n\min(t,1-t)}{hg^2},$$

便得到

$$\boxed{ V^-_{a,d}(t) \le C h\frac{d(g-d)}{g^2} e^{-c\tau(t)}. }$$

## 6. 线性响应与连续积分

第 37、38 篇的 Poisson-binomial 稳定性只要求整数中心 `c_d`，不要求中心等于 binomial 均值。因此逐 interval 仍有

$$\mathbb E|Z^-_{a,d}-c_d| =D_d^-+\theta_d^-\beta^-_{a,d} +R^\mathrm{shift}_{a,d} +R^\mathrm{het}_{a,d},$$

其中

$$-C\min\left\{ \bar\sigma, \frac{V^-_{a,d}}{\bar\sigma} \right\} \le R^\mathrm{het}_{a,d}\le0,$$

$$|R^\mathrm{shift}_{a,d}| \le C\frac{(\beta^-_{a,d})^2} {\max\{1,\bar\sigma\}}.$$

第 3 节消去均匀参考 residue 下的一阶 beta 项。剩余部分与第 39 篇逐项同阶：

- 参考 support-1：`O(g^3h^(3/2)/n)`；
- `epsilon*beta` 交叉项：`O(hg^3/n)`；
- heterogeneity：`O(g^3h^(3/2)/n)`；
- mean-shift 二阶项：`O(g^4sqrt(h)/n)`。

关键连续 multiplier 积分仍为

$$\int_0^1|q^-_\nu(t)|^c\,dt \le C\frac{hg^2}{n\min(\nu,g-\nu)^2}.$$

因为 `g<h`，后二者都包含于目标量级。故对每个位置一致有

$$\boxed{ \int_0^1 |I^-_l(t)-\psi(h,g)|\,dt =O\left(\frac{g^3h^{3/2}}n\right). }$$

## 7. 第三趟 residual 定理

连续条件 identity 对任意互质 `(h,g)` 都成立：

$$M_3(n;h,g) =\sum_{l=0}^{n-1} \int_0^1I_l(t)\,dt.$$

而 `h=mg-1` 自动与 `g` 互质。因此

$$\begin{aligned} |M_3(n;h,g)-\psi(h,g)n| &\le \sum_l\int_0^1 |I^-_l(t)-\psi(h,g)|\,dt\\ &=O(g^3h^{3/2}). \end{aligned}$$

即：

$$\boxed{ M_3(n;mg-1,g) =\psi(mg-1,g)n +O(g^3(mg-1)^{3/2}) }$$

对全部整数 `m>=2`、`g>=2`、`n>=4(mg-1)` 一致成立。

结合第 39 篇，Janson–Knuth §10 的改进误差现在已在两个无限近整除子族

$$\boxed{ h\equiv\pm1\pmod g }$$

上得到证明。在本篇完成时一般互质 `(h,g)` 仍然开放；后续第 42、43 篇已分别完成普适一阶抵消与 `n>=4h` 下的一般互质 residual 界。

## 8. 精确 oracle

新增

`tools/shell_sort_hmg_minus1_identity.py`。

它独立实现 backward-interval observable，并精确核验：

- `D_(g-d)=D_d` 与 `theta_(g-d)=-theta_d`；
- `K^-_(g-d)=K^-_d` 的非零 character 等价；
- uniform zero mode 等于 `psi(h,g)`；
- 连续 Beta integral 等于真实 rank-counter 期望；
- counter 期望等于现有三趟 DP 的 `final_moves`。

完整运行 `n<=10` 的全部 `h=mg-1` 实例：

$$\boxed{ 27\text{ 个实例，0 个预算跳过，全部精确通过。} }$$

其中完成 212 个 uniform zero-mode checks。

例如：

$$(n,h,g)=(8,5,3)$$

时，连续 identity 与 DP 都得到

$$M_3=\frac{29}{6}, \qquad \mathcal R=-\frac{161}{162}.$$

复现：

```powershell
python -B tools\shell_sort_hmg_minus1_identity.py `
    --verify-through 10 `
    --state-budget 20000 `
    --uniform-budget 20000
```

## 9. 结论边界

本篇证明的是两个子族 `h congruent +1 or -1 (mod g)` 上的统一量级。本篇自身尚未证明：

- 一般互质 `(h,g)` 的 `O(g^3h^(3/2))`；
- residual 非正；
- `delta_(r,d)` 对一般 residue `r` 的一阶项总能消失；
- 该量级是 sharp；
- 最优三趟 gaps 的全局 argmin。

本篇之后的直接任务是把一般 `r=h mod g` 的 interval geometry 写成一个 residue permutation kernel，并分类何时

$$\theta_{r,g-d}K_{r,g-d}(\nu) +\theta_{r,d}K_{r,d}(\nu)=0.$$

后续第 42 篇证明这种配对事实上对全部互质 residues 成立，第 43 篇进一步完成一般 residual 界。
