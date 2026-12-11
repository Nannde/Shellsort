# 临界 residue 的自同构不变性与重排边界

第 47 篇只在 `h=mg+1` 临界构造族内优化了连续 functional。本篇研究一般互质 residue

$$h=mg+r, \qquad 1\le r<g, \qquad \gcd(r,g)=1.$$

原先自然的设想是：把一般 `r` 的 step interval 当作圆上的任意密度，在固定 heat kernel 下用 Riesz 重排证明普通 arcs 最优。这个设想漏掉了一个同步变换：**counter walk 的步长也是 `r`。**真实 observable 同时变换 walk kernel 和 active set，不能只重排后者。

正确结论比所需下界更强：

$$\boxed{ \text{所有互质 residues 在临界主阶上具有同一个第三趟常数。} }$$

因此 `r=±1` 的 arcs 的确不会被任何互质临界 family 改进，但等号并不只由 `r=±1` 达到；在主阶上全部互质 residues 并列。

## 1. Walk 与 active set 的同步群自同构

沿用第 42、43 篇的记号。条件于连续键值 `X_l=t`，第 `k` 条 `h`-chain 的最终 list residue 为

$$J_{k,l}=k+rB_{k,l}\pmod g.$$

对 step distance `1<=q<g`，active set 是

$$H^{(r)}_{a,q} =a+rI_q, \qquad I_q=\{1,2,\ldots,q\}\subseteq\mathbb Z_g.$$

令 `u=r^(-1) mod g`，并定义群自同构

$$\phi_r(x)=ux\pmod g.$$

则

$$\boxed{ \phi_r(J_{k,l}) =uk+B_{k,l}\pmod g, }$$

以及

$$\boxed{ \phi_r(H^{(r)}_{a,q}) =ua+I_q. }$$

所以一般 `r` 的 counter walk 和 step interval 在同一个 intrinsic coordinate 中同时变成步长 `1` 的 walk 与普通循环 interval。乘法 `r` 只重新标记有限循环群；它不会改变真实配对能量。

## 2. 有限参数下的精确能量不变性

先处理所有 chains 容量同为 `L` 的模型。令

$$\mu_{g,L,t}(x) =\Pr(\mathrm{Binomial}(L,t)\equiv x\pmod g)$$

并令 `mu^(r)` 是步长 `r` 的 pushed-forward law：

$$\mu^{(r)}_{g,L,t}(rx)=\mu_{g,L,t}(x).$$

定义

$$p^{(r)}_{a,q} =\sum_{x\in H^{(r)}_{a,q}} \mu^{(r)}_{g,L,t}(x).$$

把 anchor 写成 `a=r alpha`。由第 1 节，

$$\begin{aligned} p^{(r)}_{r\alpha,q} &=\sum_{x\in r(\alpha+I_q)}\mu^{(r)}_{g,L,t}(x)\\ &=\sum_{z\in\alpha+I_q}\mu_{g,L,t}(z)\\ &=p^{(1)}_{\alpha,q}. \end{aligned}$$

因此两个 probability vectors 只差坐标置换。特别地，有限 `g,L,t,q` 下已有精确恒等式

$$\boxed{ \frac1g\sum_{a\in\mathbb Z_g} p^{(r)}_{a,q}(1-p^{(r)}_{a,q}) = \frac1g\sum_{a\in\mathbb Z_g} p^{(1)}_{a,q}(1-p^{(1)}_{a,q}). }$$

这不是渐近 Riesz 界，而是逐有限参数的等式。

同一结论也可直接从 Fourier 侧看出。一般 `r` 的 walk multiplier 和 active-set character 分别含有

$$q_{r\nu}(t)^L \quad\text{和}\quad \widehat{\mathbf1_{I_q}}(r\nu).$$

由于 `nu -> r nu mod g` 是全部 characters 的置换，对完整频谱求和后能量与 `r=1` 完全相同。

## 3. 为什么固定-kernel Riesz 不能直接用于这里

对固定的标准圆周 heat kernel `K_s`，Riesz rearrangement 确实说明：在所有

$$0\le a\le1, \qquad \int_{\mathbb T}a=y$$

中，

$$\langle a,K_{2s}*a\rangle$$

由 interval indicator 最大化。等价地，固定 `K_s` 时 interval 最小化

$$y-\int(K_s*a)^2.$$

但一般 residue 的真实有限模型不是

$$(K_s,\mathbf1_{H^{(r)}}),$$

而是同步变换后的 pair

$$(K_s^{(r)},\mathbf1_{H^{(r)}}).$$

第 2 节证明这个 pair 与

$$(K_s,\mathbf1_{I_q})$$

在有限群上精确同构。若只让 `1_(H^(r))` 弱星收敛、却把 kernel 固定成标准 `K_s`，便丢失了两者共同的 frequency permutation。自然圆坐标中的一般 `r`-walk 未必收敛到标准 `K_s`；只有转入 intrinsic step coordinate 后才恢复第 45 篇的 heat kernel。

因此 Riesz 不等式本身没有问题，问题在于把错误的固定 kernel 与真实 active set 配对。它只能比较一个人为的 mismatched model，不能比较 Shellsort 的一般 residue observable。

## 4. Complement symmetry 与 active-anchor 权重

一般 `r` 下，记

$$t_{r,q}=[rq]_g.$$

距离 `q` 的 active anchors 数量是

$$w_{r,q}=g-t_{r,q}.$$

互补距离满足

$$t_{r,g-q}=g-t_{r,q}, \qquad w_{r,g-q}=t_{r,q},$$

故

$$\boxed{ w_{r,q}+w_{r,g-q}=g. }$$

另一方面，`I_(g-q)` 是 `I_q` 的一个补集平移，所以 interval probability 由 `p` 变成 `1-p`，平均 Bernoulli variance 不变。写

$$A_s(y) =\sqrt{\frac2\pi v_s(y)},$$

则

$$A_s(1-y)=A_s(y).$$

于是对任意 `r`，配对 `q` 与 `g-q` 后有

$$\begin{aligned} \frac1{g^2} \sum_{q=1}^{g-1} w_{r,q}A_s(q/g) &= \frac1{2g} \sum_{q=1}^{g-1}A_s(q/g)\\ &\longrightarrow \frac12\int_0^1A_s(y)\,dy\\ &= \int_0^1(1-y)A_s(y)\,dy. \end{aligned}$$

最后一个等号仍由 `y <-> 1-y` 对称性给出。这正是第 45 篇 `r=1` 三角 active-anchor 域产生的权重。也就是说，一般 residue 的不规则 active-anchor 数量在互补配对后不会留下临界主阶算术项。

## 5. Integer center 只产生低阶位移

一般距离的整数中心是

$$c_{r,q} =\left\lfloor\frac{hq}{g}\right\rfloor.$$

相应 uniform binomial mean 为 `(h-1)q/g`，二者之差精确为

$$\boxed{ c_{r,q}-\frac{(h-1)q}{g} =\frac qg-\left\{\frac{hq}{g}\right\}. }$$

所以

$$\left| c_{r,q}-\frac{(h-1)q}{g} \right|<1$$

对所有互质 `r` 一致成立。临界 interval count 的标准差是 `Theta(sqrt(h))`，故这个有界 centering shift 除以 `sqrt(h)` 后消失。它不会改变绝对 Gaussian fluctuation 的主项。

## 6. 一般互质第三趟临界极限

### 定理

设整数序列满足

$$1<g_n<h_n<n, \qquad \gcd(h_n,g_n)=1,$$

$$\frac{h_n}{\sqrt n}\to c>0, \qquad \frac{g_n}{n^{1/4}}\to d_0>0.$$

不对

$$r_n=h_n\bmod g_n$$

作任何收敛、continued-fraction 或 discrepancy 假设。则

$$\boxed{ \frac{M_3(n;h_n,g_n)}{n^{3/2}} \longrightarrow d_0\sqrt c\,\mathfrak F\!\left(\frac1{cd_0^2}\right). }$$

右侧与第 45 篇 `h=mg+1` 的极限完全相同。

### 证明要点

条件于 `X_l=t`，使用第 43 篇的精确 continuous identity。对每个 `n` 先应用有限群自同构 `phi_(r_n)`，而不是先让 active sets 单独弱星收敛。此后：

1. walk 变成步长 `1` 的 binomial residue walk；
2. 每个 `r_n`-step active set 变成普通 interval `I_q`；
3. chain starting residues `phi_(r_n)(k)` 仍是 `Z_(g_n)` 的置换。

写

$$n=L_nh_n+\rho_n.$$

chain capacities 只取 `L_n` 与 `L_n+1`。由于

$$\frac{L_n}{g_n^2}\to\frac1{cd_0^2}, \qquad \frac1{g_n}\to0,$$

多出的单个 Bernoulli factor 在每个固定 intrinsic frequency 上趋于 `1`；第 45 篇的 Gaussian Fourier envelope 对其余 frequencies 一致可求和。因此两类 capacities 不改变主极限。

又因

$$\frac{h_n}{g_n}\to\infty, \qquad \frac n{h_n}\to\infty,$$

每个模 `g_n` residue 在 chain starts 中出现 `floor(h_n/g_n)` 或 `ceil(h_n/g_n)` 次。乘法置换保持这个 discrepancy；按位置 `l` 加权后，每个 residue 的总权重相对均匀值的误差为

$$O\left(\frac{g_n}{h_n}+\frac{h_n}{n}\right)=o(1).$$

所以 reference anchor 和 nonreference chain starts 都在主阶上均匀，且没有 residue-dependent phase subsequence。

仅用 total-variation discrepancy 粗估 nonreference mean 会留下 `O(g_n)`，在临界尺度上还不够。这里必须保留第 43 篇第 4 节的 exact telescoping：容量前缀、step interval character 与 `r_n`-walk multiplier 先相乘后，aggregate mean shift 满足

$$\boxed{ |\beta^{(r_n)}_{a,q}(t)| \le Ce^{-c\tau(t)}=O(1) }$$

且常数与 `r_n` 无关。由于 `sqrt(h_n)->infinity`，这个剩余 mean shift 在 CLT 归一化后消失。对 variance 而言，每个完整的 `g_n`-block 由第 2 节的精确能量给出；两个容量区间各自至多一个不完整 block，其 `O(g_n)` 贡献除以 `h_n` 后为 `o(1)`。

第 2 节给出 interval-count variance，第 5 节消去 centering shift。Lindeberg CLT 遂给出

$$\frac1{\sqrt{h_n}} \mathbb E|Z_{a,q}^{(r_n)}-c_{r_n,q}| \longrightarrow \sqrt{\frac2\pi v_{\lambda t(1-t)}(y)}, \qquad y=\frac q{g_n}.$$

对 bulk 的收敛由 Fourier Gaussian envelope 一致控制；`t=0,1` 与 `y=0,1` 的边界仍使用第 45 篇的 endpoint domination。最后应用第 4 节的 complement pairing 和 Riemann sum，得到所述极限。

## 7. 第一、第二趟与标准 comparisons

第一趟只依赖 `h_n`，所以仍有

$$\frac{M_1(n;h_n)}{n^{3/2}} \longrightarrow \frac1{4c}.$$

第 46 篇第二趟证明中，`h=mg+1` 只用于保证互质；局部 Beta order-statistic 极限、chain lengths、`g`-spaced Riemann sum 都不依赖 `h mod g`。在本篇的显式 `gcd(h_n,g_n)=1` 假设下，同-chain pairs 仍以 `h_ng_n` 为周期并且只有

$$O\left(\frac{n^2}{h_ng_n}\right) =o(n^{3/2})$$

个。因此一般互质临界 family 同样满足

$$\frac{M_2(n;h_n,g_n)}{n^{3/2}} \longrightarrow \frac{\sqrt{\pi c}}{8d_0}.$$

固定三趟 comparisons 与 moves 的差为 `O(n)`，故：

$$\boxed{ \frac{C_\mathrm{cmp}(n;h_n,g_n)}{n^{3/2}} \longrightarrow \mathcal C_3(c,d_0) }$$

对每个互质临界 family 成立，其中

$$\mathcal C_3(c,d_0) =\frac1{4c} +\frac{\sqrt{\pi c}}{8d_0} +d_0\sqrt c\, \mathfrak F\!\left(\frac1{cd_0^2}\right).$$

## 8. 临界 families 内的最优常数

第 47 篇已经证明

$$\inf_{c,d_0>0}\mathcal C_3(c,d_0) =\min_{\lambda>0}\mathcal G(\lambda).$$

本篇说明：对固定 `(c,d_0)`，任何互质 residue family 都不会低于右侧；事实上它们全部达到同一个极限。另一方面，`h=mg+1` 的显式构造保证每个 `(c,d_0)` 都可实现。因此

$$\boxed{ \inf_{\substack{ \text{全部互质临界 families}\\ h/\sqrt n\to c>0,\; g/n^{1/4}\to d_0>0}} \liminf_{n\to\infty} \frac{C_\mathrm{cmp}(n;h,g)}{n^{3/2}} = \inf_{c,d_0>0}\mathcal C_3(c,d_0). }$$

采用第 47 篇的数值定位，右侧约为

$$\boxed{ 0.6082699596, }$$

对应

$$\lambda\approx0.4724375, \qquad c\approx1.2812723, \qquad d_0\approx1.2853077.$$

解析等式不依赖数值极小点的唯一性。数值本身仍是第 47 篇的 Fourier-tail-controlled、resolution-stable 定位，而不是 interval-arithmetic 唯一性证书。

## 9. 精确有限 oracle

新增工具

`tools/shell_sort_critical_residue_energy.py`。

它使用 `Fraction` 精确计算有限循环群上的 binomial walk，并逐项核验：

- 步长 `r` 的 walk 与 `r`-step interval 同时变换后，完整 probability vector 只是 `r=1` 情形的置换；
- 平均 Bernoulli variance 精确相同；
- 距离 `q` 与 `g-q` 的 complement variance 精确相同；
- 若错误地固定步长 `1` kernel、只打乱 active set，Riesz 型严格差异通常真实出现。

在

$$2\le g\le14, \qquad L=9, \qquad t=2/5$$

上完成 551 个精确能量 checks，零失败；其中 294 个参数显示 fixed-kernel mismatched model 的严格重排差异。

复现：

```powershell
python -B tools\shell_sort_critical_residue_energy.py `
    --through-modulus 14 `
    --trials 9 `
    --success-numerator 2 `
    --success-denominator 5
```

有限 oracle 只验证实现；第 1–8 节的结论来自群自同构、complement pairing 与统一极限证明。

## 10. 结论边界

已经证明：

- `r=±1` arcs 在全部互质临界 families 中不会被改进；
- 更强地，全部互质 residues 对固定 `(c,d_0)` 具有相同的第三趟与总 comparison 主常数；
- 第 47 篇的约 `0.6082699596` 从 `h=mg+1` 子族内部最优值升级为全部互质临界 families 的最优主常数。

没有证明：

- 只有 `r=±1` 才能达到等号；该说法事实上与本篇的主阶不变性冲突；
- 非互质 gaps 具有相同极限；
- `C_cmp=O(n^(3/2))` 强迫 `h=Theta(sqrt(n))`、`g=Theta(n^(1/4))`；
- 临界窗口之外的全局 `Omega(n^(3/2))` 下界；
- 整数 argmin consistency 或全局最优整数 gaps。

所以下一个真正的结构瓶颈是全局 localization，而不是继续分类互质 residue：

$$\boxed{ C_\mathrm{cmp}=O(n^{3/2}) \Longrightarrow h=\Theta(\sqrt n), \quad g=\Theta(n^{1/4}) \;? }$$

**后续状态：**第 49 篇先处理非互质临界 families。它按固定 `gamma=gcd(H,G)` 分解 within/cross 项，证明 common-factor lower baseline 与交换上界，严格排除全部 `gamma>=4`；因此在进入全局 localization 前，只需继续计算 `gamma=2,3` 的两副本 cross functional。

**进一步状态：**第 50、51 篇已严格排除 `gamma=2,3`；第 52–55 篇随后完成全部整数 gaps 的全局 matching order、localization、主常数极限和 argmin-set consistency。
