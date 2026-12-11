# 连续 independent 恒等式与第三趟 residual 界

本篇绕开离散 rank 表示中的 Bernstein conditioning。仍固定

$$h=mg+1, \qquad n\ge4h.$$

结论是第三趟真实 residual 的平方根改进界

$$\boxed{ |\mathcal R(n;h,g)| =O(g^3h^{3/2}). }$$

## 1. 连续条件模型

令

$$X_0,\ldots,X_{n-1} \stackrel{\mathrm{iid}}\sim U(0,1),$$

以其相对次序生成均匀随机排列。固定位置 `l`。条件于

$$X_l=t,$$

其余指标 `1_(X_i<X_l)` 相互独立，成功概率均为 `t`。因此各 `h`-chain counters 精确满足

$$B_{k,l}(t) \sim\mathrm{Binomial}(c_{k,l},t)$$

且彼此独立。定义

$$I_l(t) =\mathbb EF_l(B_{\cdot,l}(t)).$$

这里不是近似模型，也没有固定总量 conditioning。

## 2. 连续 independent 精确恒等式

令

$$A_{l,s} =\sum_{|y|=s} \left(\prod_k\binom{c_{k,l}}{y_k}\right)F_l(y), \qquad N=n-1.$$

由独立二项展开，

$$I_l(t) =\sum_{s=0}^{N} A_{l,s}t^s(1-t)^{N-s}.$$

Beta 积分给出

$$\int_0^1t^s(1-t)^{N-s}\,dt =\frac{s!(N-s)!}{(N+1)!} =\frac1{n\binom Ns}.$$

因此

$$\boxed{ \int_0^1I_l(t)\,dt =\frac1n\sum_{s=0}^{N} \frac{A_{l,s}}{\binom Ns} =\frac1n\sum_{s=0}^{N}T_{l,s}. }$$

对位置求和即得

$$\boxed{ M_3(n;h,g) =\sum_{l=0}^{n-1} \int_0^1I_l(t)\,dt. }$$

所以第 32、34 篇中的 `Phi_cond` 只是把连续积分人为拆成 endpoint Riemann sum 与校正项时出现的中间量，不是第三趟分布本身的内在误差。

## 3. 连续 rank-local 参数

令

$$q_\nu(t)=1-t+t\omega^\nu, \qquad j_\nu=\min(\nu,g-\nu),$$

并定义

$$\tau(t) =\frac{n\min(t,1-t)}{hg^2}.$$

精确模长公式仍为

$$|q_\nu(t)|^2 =1-4t(1-t)\sin^2\frac{\pi\nu}{g}.$$

当 `n>=4h` 时，所有用于第 36–38 篇估计的非参考基本容量 `L=floor(n/h)` 以及参考容量 `c_(r_l,l)` 都至少是绝对常数乘 `n/h`。所以

$$\boxed{ |q_\nu(t)|^L \le \exp\left( -c\tau(t)j_\nu^2 \right), }$$

参考容量的同类估计也成立。

关键积分为

$$\boxed{ \int_0^1 |q_\nu(t)|^c\,dt \le C\frac{hg^2}{n j_\nu^2}, \qquad c\ge c_0\frac nh. }$$

证明只需使用

$$t(1-t)\ge\frac12\min(t,1-t)$$

后分别积分 `[0,1/2]` 与 `[1/2,1]`。与离散 rank-sum 相比，这里没有 endpoints 产生的额外常数项。

## 4. 第 38 篇线性响应的连续化

第 38 篇的分解逐点适用于任意 `t`：

$$\boxed{ I_l(t)-\psi(h,g) =L_l(t)+Q_l(t). }$$

所有代数恒等式保持不变：

- 均匀参考 residue 下的 beta 一阶响应严格为零；
- 真正的一阶项是参考 support-1；
- `epsilon*beta` 是二阶交叉项；
- `Q` 由 mean-shift 与 fixed-mean heterogeneity 组成。

只需把 `p_s=s/N` 替换为 `t`，并把 rank-sum multiplier 界替换为第 3 节的连续积分界。

## 5. 连续线性项

参考 support-1 项仍为

$$\sum_{\nu=1}^{g-1} C_\nu^{\mathrm{ref}} \omega^{\nu r_l} q_\nu(t)^{c_{r_l,l}},$$

其中

$$|C_\nu^{\mathrm{ref}}| \le Cg\sqrt h.$$

因此

$$\begin{aligned} \int_0^1 |\text{reference support-1}|\,dt &\le Cg\sqrt h \sum_{\nu=1}^{g-1} \frac{hg^2}{n j_\nu^2}\\ &=O\left(\frac{g^3h^{3/2}}n\right). \end{aligned}$$

第 38 篇已经证明

$$|\beta_{a,d}(t)|\le6$$

和

$$\sum_a|\varepsilon_l(a;t)| \le \sum_{\nu=1}^{g-1} |q_\nu(t)|^{c_{r_l,l}}.$$

故交叉项满足

$$\boxed{ \int_0^1|\varepsilon\beta|\,dt =O\left(\frac{hg^3}{n}\right) =O\left(\frac{g^3h^{3/2}}n\right). }$$

于是

$$\boxed{ \int_0^1|L_l(t)|\,dt =O\left(\frac{g^3h^{3/2}}n\right). }$$

## 6. 连续二阶余项

### Heterogeneity

第 37 篇的 Parseval 界逐点变为

$$V_{a,d}(t) \le C h\frac{d(g-d)}{g^2} e^{-c\tau(t)}.$$

由

$$|R^{\mathrm{het}}| \le C\sqrt V$$

并对每个 anchor 的至多 `g-1` 个 intervals 求和，得到

$$\boxed{ \int_0^1 \sum_a\pi_l(a;t) \sum_d|R^{\mathrm{het}}_{a,d}(t)|\,dt =O\left(\frac{g^3h^{3/2}}n\right). }$$

### Mean shift

第 38 篇的 interval Parseval 估计逐点给出

$$\sum_a\sum_d |R^{\mathrm{shift}}_{a,d}(t)| \le C\frac{g^2}{\sqrt h} \sum_{\nu=1}^{g-1} \frac{|q_\nu(t)|^{2L}}{j_\nu^2}.$$

积分后

$$\begin{aligned} \int_0^1 \sum_a\pi_l(a;t) \sum_d|R^{\mathrm{shift}}_{a,d}(t)|\,dt &\le C\frac{g^2}{\sqrt h} \sum_{\nu=1}^{g-1} \frac1{j_\nu^2} \frac{hg^2}{n j_\nu^2}\\ &=O\left(\frac{g^4\sqrt h}{n}\right)\\ &=O\left(\frac{g^3h^{3/2}}n\right), \end{aligned}$$

因为 `g<h`。因此

$$\boxed{ \int_0^1|Q_l(t)|\,dt =O\left(\frac{g^3h^{3/2}}n\right). }$$

## 7. 第三趟 residual 定理

综合第 5、6 节，对每个位置一致有

$$\boxed{ \sup_{0\le l<n} \int_0^1 |I_l(t)-\psi(h,g)|\,dt =O\left(\frac{g^3h^{3/2}}n\right). }$$

由连续 independent 恒等式，

$$\begin{aligned} |\mathcal R(n;h,g)| &= \left| \sum_l\int_0^1 (I_l(t)-\psi(h,g))\,dt \right|\\ &\le \sum_l\int_0^1 |I_l(t)-\psi(h,g)|\,dt. \end{aligned}$$

所以得到

$$\boxed{ |M_3(n;mg+1,g)-\psi(mg+1,g)n| =O(g^3(mg+1)^{3/2}) }$$

对全部 `n>=4(mg+1)` 一致成立。

Janson–Knuth 1997 §10（作者稿 PDF p.15）提出，一般互质 `(h,g)` 上 Theorem 1 的 `O(g^3h^2)` 误差可能改进为 `O(g^3h^(3/2))`。上式在无限互质子族

$$h=mg+1, \qquad n\ge4h$$

上给出严格肯定答案，因此在本篇完成时应定位为该公开改进问题的**部分解决**。后续第 43 篇已把误差界推广到 `n>=4h` 的全部互质情形；同节的 residual 符号猜想仍未证明：

$$\mathcal R(n;h,g)\le0.$$

它同样不证明最优三趟 gaps 的精确渐近，也不证明 `g^3h^(3/2)` 不可进一步改进。统一归属见第 40 篇总账。

## 8. Conditioning 的正确地位

离散恒等式

$$\frac1n\sum_sT_{l,s} =\frac1n\sum_sI_l(s/N) +\frac1n\sum_s(T_{l,s}-I_l(s/N))$$

仍然正确。它可以用于研究 Bernstein curvature、离散求积误差或 residual 符号，但不再是证明第三趟余项量级界的必经步骤。

## 9. 精确核验

`tools/shell_sort_hmg1_identity.py` 新增

`continuous_independent_integral()`，使用精确 Beta 积分

$$\int_0^1t^s(1-t)^{N-s}\,dt =\frac1{n\binom Ns}$$

直接计算连续模型。工具断言其对全部位置的总和等于 rank-counter 真值和现有 DP 的 `final_moves`。

在 `(n,h,g)=(5,4,3)` 上三者精确等于

$$\frac{13}{6}.$$

复现：

```powershell
python -B tools\shell_sort_hmg1_identity.py `
    --n 5 --h 4 --g 3 `
    --boundary-width 1 --fourier-budget 1000
```
