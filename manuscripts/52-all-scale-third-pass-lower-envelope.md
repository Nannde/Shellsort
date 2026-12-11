# 第三趟的全尺度 coercive lower envelope

第 45 篇计算了临界窗口中的 heat-kernel 极限，但全局 localization 不能直接使用一个只在 `H~sqrt(n), G~n^(1/4)` 下成立的极限定理。本篇建立有限参数、统一于 mixing ratio 的第三趟下界。

主要结论是：存在绝对常数 `c>0`、`C_0<infinity`，使得只要

$$1<G<H, \qquad \gcd(H,G)=1, \qquad n\ge C_0H,$$

就有

$$\boxed{ M_3(n;H,G) \ge c\,nG\sqrt H \min\left\{ 1, \left(\frac{n}{HG^2}\right)^{1/4} \right\}. }$$

这里 `M_3` 是前两趟 `(H,G)` 后、最终 gap-1 insertion pass 的期望 successful moves，也就是前两趟输出的期望 inversion 数。定理没有使用第三趟 residual 的符号，也没有把第 45 篇的渐近 heat kernel 当作有限参数恒等式。

记

$$\Lambda=\frac{n}{HG^2}.$$

则定理分别给出

$$M_3\ge c nG\sqrt H \qquad(\Lambda\ge1),$$

和

$$M_3\ge c n^{5/4}G^{1/2}H^{1/4} \qquad(\Lambda<1).$$

本篇只证明这个第三趟 lower envelope；第二趟统一下界、完整 localization 和全局 `Omega(n^(3/2))` 结论留到后续报告。

## 1. Continuous independent 精确表示

使用独立连续键值

$$X_0,\ldots,X_{n-1} \stackrel{\mathrm{iid}}{\sim}U(0,1)$$

生成均匀随机排列。固定 tagged element `l`，条件于 `X_l=t`。写

$$n=LH+\rho, \qquad 0\le\rho<H.$$

第 `k` 条 `H`-chain 的长度为

$$N_k=L+\mathbf1_{\{k<\rho\}}.$$

若 `b=l mod H` 是参考 chain，则非参考 counters 独立且满足

$$B_{k,l}(t)\sim\mathrm{Binomial}(N_k,t), \qquad k\ne b.$$

令

$$r=H\bmod G.$$

互质假设给出 `gcd(r,G)=1`。第 43 篇的 active step interval 是

$$H^{(r)}_{a,d} =\{a+r,a+2r,\ldots,a+dr\}\pmod G,$$

相应 interval count 为

$$Z^{(r)}_{a,d}(t) =\sum_{k\ne b} \mathbf1_{\{ k+rB_{k,l}(t)\in H^{(r)}_{a,d} \}}.$$

整数中心是

$$c_{r,d}=\left\lfloor\frac{Hd}{G}\right\rfloor.$$

若参考 residue 的条件分布为 `pi_(l,t)(a)`，则

$$I_l(t) = \sum_{a=0}^{G-1}\pi_{l,t}(a) \sum_{d\text{ active at }a} \mathbb E \left|Z^{(r)}_{a,d}(t)-c_{r,d}\right|.$$

第 39、43 篇已经证明精确恒等式

$$\boxed{ M_3(n;H,G) =\sum_{l=0}^{n-1}\int_0^1I_l(t)\,dt. }$$

所以只需在固定正测度的 `t`、anchor 和 distance 区域内给 `I_l(t)` 建立下界。

## 2. 有限圆群的 residue-energy 恒等式

先忽略 chain capacities 的 `L,L+1` 差异。固定

$$t\in\left[\frac14,\frac34\right], \qquad \frac G4\le d\le\frac{3G}4.$$

令

$$B_c\sim\mathrm{Binomial}(c,t).$$

在 intrinsic coordinate `x->r^(-1)x` 下，walk step 变成 `1`，active set 变成普通循环 interval `A_d={1,...,d}`。定义

$$p_{c,d}(u) =\Pr\left(u+B_c\pmod G\in A_d\right),$$

以及一个完整 start-residue layer 的 Bernoulli variance energy

$$\mathcal E_{G,c,t}(d) =\sum_{u=0}^{G-1} p_{c,d}(u)\bigl(1-p_{c,d}(u)\bigr).$$

令

$$q_\nu(t)=1-t+t e^{2\pi i\nu/G},$$

$$S_d(\nu) =\sum_{j=1}^d e^{-2\pi i\nu j/G}.$$

循环 Parseval 给出精确有限恒等式

$$\boxed{ \mathcal E_{G,c,t}(d) =\frac1G \sum_{\nu=1}^{G-1} |S_d(\nu)|^2 \left(1-|q_\nu(t)|^{2c}\right). }$$

这是第 45 篇 heat variance 的非渐近有限圆群版本。右侧每一项非负，因此可以选择一段低 frequencies 建立下界，而不需要先证明局部极限定理。

## 3. 全尺度有限 residue-energy 下界

### 引理 3.1

存在绝对常数 `c_1>0`，使得对所有

$$G\ge2, \qquad c\ge1, \qquad t\in[1/4,3/4], \qquad d/G\in[1/4,3/4],$$

都有

$$\boxed{ \mathcal E_{G,c,t}(d) \ge c_1\min\{G,\sqrt c\}. }$$

### 证明

模长恒等式为

$$|q_\nu(t)|^2 =1-4t(1-t)\sin^2\frac{\pi\nu}{G}.$$

对 `1<=nu<=G/2`，

$$\sin\frac{\pi\nu}{G}\ge\frac{2\nu}{G}, \qquad 4t(1-t)\ge\frac34.$$

所以

$$1-|q_\nu(t)|^{2c} \ge 1-e^{-3c\nu^2/G^2} \ge c_2\min\left\{1,\frac{c\nu^2}{G^2}\right\}.$$

另一方面，

$$|S_d(\nu)|^2 =\frac{\sin^2(\pi\nu d/G)} {\sin^2(\pi\nu/G)} \ge \frac{G^2}{\pi^2\nu^2} \sin^2\frac{\pi\nu d}{G}.$$

若 `c<=G^2/4`，取

$$K=\left\lfloor\frac{G}{2\sqrt c}\right\rfloor\ge1.$$

对 `1<=nu<=K`，multiplier 下界为 `c_3*c*nu^2/G^2`。令 `theta=pi*d/G`；由于 `theta in [pi/4,3pi/4]`，

$$\sum_{\nu=1}^K\sin^2(\nu\theta) =\frac K2 -\frac{\sin(K\theta)\cos((K+1)\theta)} {2\sin\theta} \ge c_4K.$$

最后一个统一下界在 `K=1` 时直接来自 `sin^2(theta)>=1/2`；在 `K>=2` 时由显示公式、`sin(theta)>=1/sqrt(2)` 得到，必要时把 `K=2,3` 单独吸收到绝对常数中。

又有 `K>=c_5*G/sqrt(c)`，故保留前 `K` 项得到

$$\mathcal E_{G,c,t}(d) \ge c_6\sqrt c.$$

若 `c>G^2/4`，只保留 `nu=1`。此时

$$1-|q_1(t)|^{2c}\ge c_7,$$

而 `d/G in [1/4,3/4]` 给出

$$\frac1G|S_d(1)|^2\ge c_8G.$$

因此

$$\mathcal E_{G,c,t}(d)\ge c_9G.$$

两种情形合并即得引理。这里所有常数都是绝对常数。证毕。

### 与 heat variance 的关系

令

$$s=\frac{c}{G^2}t(1-t).$$

引理可重写为

$$\frac1G\mathcal E_{G,c,t}(d) \ge c\min\{1,\sqrt s\}$$

在 central `t,d/G` 区域上一致成立。这正是

$$v_s(y)\ge c\min\{1,\sqrt s\}$$

的有限圆群加强版。

## 4. 两种 chain capacities 只损失常数能量

有限数组中 chains 的 capacities 是 `L` 或 `L+1`。需要证明这种不均匀性不会破坏第 3 节的能量。

令

$$f(x)=x(1-x), \qquad 0\le x\le1.$$

因为 `|f'(x)|<=1`，`f` 在 `[0,1]` 上是 1-Lipschitz。另一方面，增加一个 Bernoulli increment 给出

$$p_{c+1,d}(u) =(1-t)p_{c,d}(u) +t p_{c,d}(u-1).$$

`p_(c,d)` 是 interval indicator 与概率核的循环卷积，所以其循环总变差满足

$$\sum_{u=0}^{G-1} |p_{c,d}(u-1)-p_{c,d}(u)| \le \mathrm{TV}(\mathbf1_{A_d})=2.$$

因此

$$\boxed{ \sum_{u=0}^{G-1} \left| f(p_{c+1,d}(u))-f(p_{c,d}(u)) \right| \le2. }$$

这个常数界是全尺度证明中的关键：若逐 chain 使用粗界，会损失一个 `G`；先对完整 residue layer 求和，capacity perturbation 只损失常数。

## 5. 真实 interval count 的 variance 下界

写

$$H=mG+r, \qquad 1\le r<G.$$

chain starts `k=0,...,H-1` 中，每个模 `G` residue 至少出现 `m` 次。因此可从全部 chains 中选出 `m` 个完整 start-residue layers。

固定参考 chain `b`、anchor `a` 和 central distance `d`。对每个选出的 layer，把 capacity `L+1` 的 chains 暂时替换成 capacity `L`。第 4 节说明每层 variance energy 至多损失 `2`。参考 chain 没有出现在 `Z` 中；从 hypothetical complete layer 中删除这一项再损失至多 `1/4`。其余未选 chains 贡献非负。因此

$$\boxed{ \mathrm{Var} Z^{(r)}_{a,d}(t) \ge m\left( \mathcal E_{G,L,t}(d)-2 \right)-\frac14. }$$

当 `L/G^2` 大于一个充分大的绝对常数时，还可以使用逐 chain mixing。Fourier inversion 与

$$|q_\nu(t)|^L \le e^{-cLj_\nu^2/G^2}, \qquad j_\nu=\min(\nu,G-\nu),$$

给出

$$\left| p_{L,d}(u)-\frac dG \right| \le C\sum_{j\ge1} \frac{e^{-cLj^2/G^2}}j.$$

所以在 sufficiently mixed 区域，每个非参考 Bernoulli probability 都位于一个固定 compact subinterval of `(0,1)`，直接得到

$$\mathrm{Var}Z^{(r)}_{a,d}(t)\ge cH.$$

在其余区域，选择 `C_0` 充分大，使 `L>=C_0-1`，第 3 节的 `E_(G,L,t)(d)` 足以吸收第 4 节每层的常数损失。又因为

$$m\ge\frac{H}{2G},$$

最终得到统一有限参数下界：

$$\boxed{ \mathrm{Var}Z^{(r)}_{a,d}(t) \ge cH \min\left\{ 1, \frac{\sqrt L}{G} \right\}. }$$

该式对全部 reference chains、anchors，以及 central `t,d/G` 一致成立。由于

$$L\le\frac nH<L+1$$

且 `L>=C_0-1`，它等价于

$$\boxed{ \mathrm{Var}Z^{(r)}_{a,d}(t) \ge cH\min\{1,\sqrt\Lambda\}. }$$

## 6. Poisson-binomial 的任意中心绝对偏差下界

### 引理 6.1

令

$$Z=\sum_iX_i, \qquad X_i\sim\mathrm{Bernoulli}(p_i)$$

相互独立，并令 `sigma^2=Var(Z)`。则存在绝对常数 `c>0`，使对每个实数 `a`，

$$\boxed{ \mathbb E|Z-a| \ge c\min\{\sigma,\sigma^2\}. }$$

### 证明

记 `mu=EZ`。若

$$|a-\mu|\ge\frac\sigma{2\sqrt2},$$

Jensen 立即给出

$$\mathbb E|Z-a|\ge|\mu-a|.$$

否则使用

$$\mathbb E(Z-\mu)^4 \le3\sigma^4+\sigma^2.$$

对 `(Z-mu)^2` 应用 Paley--Zygmund，得到

$$\Pr\left( |Z-\mu|\ge\frac\sigma{\sqrt2} \right) \ge c\frac{\sigma^2}{1+\sigma^2}.$$

在剩余情形 `|a-mu|<sigma/(2sqrt(2))` 中，上述 event 蕴含

$$|Z-a|\ge\frac\sigma{2\sqrt2}.$$

把 event 的幅度与其概率相乘，并与前一个 Jensen 情形合并，得到

$$\mathbb E|Z-a| \ge c\frac{\sigma^3}{1+\sigma^2}.$$

当 `sigma>=1` 时右侧为 `c*sigma`；当 `sigma` 位于固定 compact interval away from zero 时，它也给出 `c*sigma^2`。对 `sigma^2` 很小的剩余区域，可对独立副本 `Z'` 使用

$$2\mathbb E|Z-a| \ge\mathbb E|Z-Z'| \ge\Pr(Z\ne Z') \ge c\sigma^2.$$

最后一个不等式可保留“恰有一个 Bernoulli pair 不同”的事件证明。证毕。

本篇实际使用第 5 节的 variance 下界；把 `C_0` 再增大后 `sigma^2>=1`，所以主要结论是

$$\boxed{ \mathbb E \left|Z^{(r)}_{a,d}(t)-c_{r,d}\right| \ge c\sqrt H \min\{1,\Lambda^{1/4}\}. }$$

这里中心 `c_(r,d)` 可以与真实均值有 deterministic bias；引理对任意中心成立，所以无需控制该 bias，也无需 residual 符号。

## 7. 参考 anchor 的平均非退化性

第 6 节的下界对每个 anchor 成立，但一个 anchor 的 active central distances 数量可能很少。取低 anchor 集

$$A_0 =\left\{ 0\le a\le\frac G8 \right\}.$$

对每个 `a in A_0`，central distance 集

$$D_0 =\left\{ \frac G4\le d\le\frac{3G}4 \right\}$$

中至多 `G/8+O(1)` 个 distances 因 endpoint condition 失活。因此存在绝对 `c>0`，使

$$\mathrm{card}\,\{d\in D_0:d\text{ active at }a\} \ge cG.$$

还需证明对位置 `l` 求和后，reference anchor 落入 `A_0` 的总质量是 `Theta(n)`。这里不能直接复用第 4 节的普通 interval 总变差，因为 reference anchor 的低数值区间在 intrinsic coordinate 中可能成为不连续的 step set。正确方法是保留一个逐 residue 的原位质量。

固定 chain start `b` 时，reference counter 的容量是 `N_b-1`，即 `L-1` 或 `L`。统一写成

$$B_{N_b-1} \stackrel d= B_{L-1}+\xi_b,$$

其中：

- 若 `N_b=L`，则 `xi_b=0`；
- 若 `N_b=L+1`，则 `xi_b~Bernoulli(t)`，并与共同的 `B_(L-1)` 独立。

chain starts 中可以选出 `m` 个完整模 `G` layers。对每个选中 start，optional increment 不移动 residue 的概率至少为

$$1-t\ge\frac14.$$

因此在与共同 walk `rB_(L-1)` 卷积之前，选中 starts 所形成的有限测度在每个 residue 上的质量至少为 `m/4`。与任意概率测度卷积保持这个逐点下界，所以对每个 anchor `a` 都有

$$\sum_{b\text{ selected}} \Pr(J_{b,l}(t)=a) \ge\frac m4.$$

特别地，

$$\sum_{b\text{ selected}} \Pr(J_{b,l}(t)\in A_0) \ge\frac m4|A_0|.$$

每个 start `b` 在位置和中出现 `N_b` 次，所以

$$\sum_{l=0}^{n-1}\pi_{l,t}(A_0) =\sum_{b=0}^{H-1} N_b\Pr(J_{b,l}(t)\in A_0).$$

利用 `N_b>=L`、`|A_0|>=cG`、`mG>= H/2` 和 `n<(L+1)H`，直接得到

$$\boxed{ \sum_{l=0}^{n-1}\pi_{l,t}(A_0) \ge cn, \qquad t\in[1/4,3/4]. }$$

这个结论只在位置平均后使用；不要求单个固定 `l` 的 reference residue 分布接近均匀。

## 8. 第三趟下界封口

在 exact continuous identity 中只保留非负贡献满足

$$t\in[1/4,3/4], \qquad a\in A_0, \qquad d\in D_0, \qquad d\text{ active at }a.$$

第 6 节给每个保留 interval count 的贡献下界

$$c\sqrt H\min\{1,\Lambda^{1/4}\}.$$

第 7 节给出 `Theta(n)` 的 reference-anchor 总质量；每个保留 anchor 又有 `Theta(G)` 个 active central distances；`t` 区间具有固定正长度。因此

$$\begin{aligned} M_3(n;H,G) &=\sum_l\int_0^1I_l(t)\,dt\\ &\ge c nG\sqrt H \min\{1,\Lambda^{1/4}\}. \end{aligned}$$

即

$$\boxed{ M_3(n;H,G) \ge c\,nG\sqrt H \min\left\{ 1, \left(\frac n{HG^2}\right)^{1/4} \right\}. }$$

这证明主定理。

## 9. 为什么两个 mixing 区域都必要

若 `Lambda>=1`，完整 residue layer 已具有 `Theta(G)` variance energy：

$$\mathrm{Var}Z\ge cH,$$

所以

$$M_3\ge c nG\sqrt H.$$

若 `Lambda<1`，每层能量只有 `Theta(sqrt(L))`，但不会消失：

$$\mathrm{Var}Z \ge c\frac HG\sqrt L \asymp cH\sqrt\Lambda.$$

因此

$$M_3 \ge c nG\sqrt H\Lambda^{1/4} =c n^{5/4}G^{1/2}H^{1/4}.$$

所以尚未混合的 counters 确实降低了第三趟主阶，但降低因子只能是 `Lambda^(1/4)`，不能任意趋零。

## 10. 结论边界

本篇已经证明：

- 有限圆群 residue-energy 的精确正项恒等式；
- central `t,y` 上的全尺度下界 `E>=c*min(G,sqrt(L))`；
- capacity `L,L+1` 混合每个完整 residue layer 只损失常数；
- Poisson-binomial 对任意中心的绝对偏差下界；
- reference anchor 在位置平均后的固定质量下界；
- 一般互质 `(H,G)`、`n>=C_0H` 下的第三趟 all-scale lower envelope。

本篇没有证明：

- 第二趟的统一 order-statistic lower bound；
- `C_cmp=O(n^(3/2))` 蕴含临界尺度 localization；
- 三趟全局 matching `Omega(n^(3/2))`；
- 非互质 gaps 的全尺度第三趟下界；
- 整数 gaps 的全局 argmin consistency。

因此本篇不能单独写成“三趟最优成本已经是 `Theta(n^(3/2))`”。下一步应单独建立第二趟的全尺度下界，再把第一、第二、第三趟 envelopes 合并并检查其真正的 coercivity。

**后续状态：**第 53 篇已证明不要求互质的第二趟统一下界，并与本篇及第一趟下界合成 `gcd(H,G)=1,n>=C_0H` 正则区域内的 matching `Omega(n^(3/2))` 和临界尺度 localization。第 54 篇又排除了互质短链补集，从而封口全部互质 gaps 的 matching order 与 localization；一般非互质区域仍未覆盖。
