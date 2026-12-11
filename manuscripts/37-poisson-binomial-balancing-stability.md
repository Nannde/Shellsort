# Poisson-binomial 成对均衡稳定性与 interval Parseval 界

本篇继续只处理

$$h=mg+1.$$

第 36 篇已把第三趟 independent 部分收缩为一维 interval counts。本篇证明所需的 Poisson-binomial 稳定性引理，并用 residue Fourier Parseval 控制参数的二次不均匀度。完整 rank 求和与 Bernstein conditioning 仍未在本篇完成。

## 1. 稳定性引理

令

$$Z=\sum_{i=1}^{M}X_i, \qquad X_i\sim\mathrm{Bernoulli}(p_i)$$

相互独立。固定 `p in [0,1]`，假设

$$c=Mp\in\mathbb Z, \qquad \delta_i=p_i-p, \qquad \beta=\sum_i\delta_i,$$

并定义

$$\bar p=p+\frac{\beta}{M}, \qquad V=\sum_{i=1}^{M}(p_i-\bar p)^2, \qquad \bar\sigma^2=M\bar p(1-\bar p).$$

再令

$$Z^*\sim\mathrm{Binomial}(M,p), \qquad \bar Z\sim\mathrm{Binomial}(M,\bar p).$$

则存在绝对常数 `C`，使得当 `0<bar p<1` 时

$$\boxed{ \left| \mathbb E|Z-c|-\mathbb E|Z^*-c| \right| \le |\beta|+C\frac{V}{\bar\sigma}. }$$

等价地，右端第二项可写成

$$C\min\left\{ \bar\sigma, \frac{V}{\bar\sigma} \right\},$$

只需改变绝对常数。事实上固定均值给出

$$V =M\bar p(1-\bar p)-\sum_i p_i(1-p_i) \le\bar\sigma^2,$$

所以 `V/bar sigma` 本身已经不大于 `bar sigma`。当 `bar sigma=0` 时全部参数相同且 `V=0`，结论按连续延拓理解。

## 2. 均值平移与凸序方向

用同一组均匀随机数逐坐标耦合两个二项变量，可得

$$\left| \mathbb E|\bar Z-c|-\mathbb E|Z^*-c| \right| \le \mathbb E|\bar Z-Z^*| \le M|\bar p-p| =|\beta|.$$

另一方面，Hoeffding 的 Bernoulli-sum convex-order 定理说明：在参数和固定时，等参数二项分布在凸序中最大。因此

$$\boxed{ \mathbb E|Z-c| \le \mathbb E|\bar Z-c|. }$$

特别地，若 `beta=0`，则

$$\boxed{ \mathbb E|Z-c| \le \mathbb E|Z^*-c|. }$$

这给出了完全中心化 interval count 的严格符号机制。

## 3. 一次成对均衡的精确增量

固定其余 Bernoulli 变量之和 `W`，把参数对

$$(u,v)$$

替换为

$$\left(\frac{u+v}{2},\frac{u+v}{2}\right).$$

对任意函数 `f`，两次期望之差精确为

$$\frac{(u-v)^2}{4}\, \mathbb E\Delta^2f(W), \qquad \Delta^2f(x)=f(x+2)-2f(x+1)+f(x).$$

当

$$f(x)=|x-c|, \qquad c\in\mathbb Z,$$

有

$$\Delta^2f(x)=2\mathbf1_{\{x=c-1\}}.$$

所以一次均衡造成的增量为

$$\boxed{ \frac{(u-v)^2}{2}\Pr(W=c-1). }$$

同一步使参数二次不均匀度减少

$$\frac{(u-v)^2}{2}.$$

因此沿任意收敛到常数向量 `(bar p,...,bar p)` 的成对均衡序列，全部不均匀度下降量之和恰为 `V`。

## 4. 局部点概率与定量凸序差距

任意 Poisson-binomial 变量 `W` 都满足

$$\sup_j\Pr(W=j) \le \min\left\{1,\frac{C_0}{\sqrt{\mathrm{Var}W}}\right\}.$$

一个直接证明来自 Fourier inversion。因为

$$|1-r+re^{it}|^2 =1-4r(1-r)\sin^2(t/2),$$

特征函数的模至多

$$\exp\left(-2\mathrm{Var}(W)\sin^2(t/2)\right),$$

对 `[-pi,pi]` 积分即得该界。

现在估计

$$G= \mathbb E|\bar Z-c|-\mathbb E|Z-c| \ge0.$$

若

$$V\le\frac12\bar\sigma^2,$$

则均衡过程中总方差单调增加，始终至少为 `bar sigma^2/2`。删除正在均衡的两个 Bernoulli 后只会减少至多 `1/2` 的方差。因此：

- 当 `bar sigma^2>=2` 时，所有 leave-two-out sums 的方差至少为 `bar sigma^2/4`；
- 当 `bar sigma^2<2` 时，粗界 `Pr(W=j)<=1` 也至多是绝对常数乘 `1/bar sigma`。

把局部点概率界乘以每步不均匀度下降并求和，得到

$$G\le C_1\frac{V}{\bar\sigma}.$$

若

$$V>\frac12\bar\sigma^2,$$

则 `Z` 与 `bar Z` 具有共同均值 `M bar p`，并且

$$\left| \mathbb E|Y-c|-|M\bar p-c| \right| \le\sqrt{\mathrm{Var}Y}.$$

故

$$G\le2\bar\sigma \le4\frac{V}{\bar\sigma}.$$

两种情形拼接，再与均值平移界合并，就证明了第 1 节的稳定性引理。

## 5. Interval 参数的二次不均匀度

回到第 36 篇的记号。固定位置 `l`、rank `s`、参考 residue `a` 和 interval 长度 `d`，令

$$p_{k,a,d}(s) =\Pr(a<J_{k,l}\le a+d), \qquad k\ne r_l,$$

并令

$$\bar p_{a,d}(s) =\frac1{h-1}\sum_{k\ne r_l}p_{k,a,d}(s).$$

稳定性引理中的正确二阶量是

$$\boxed{ V_{a,d}(s) =\sum_{k\ne r_l} \left(p_{k,a,d}(s)-\bar p_{a,d}(s)\right)^2. }$$

它不是聚合偏差 `beta_(a,d)^2`。

令

$$S_\nu(a,d) =\sum_{x=a+1}^{a+d}\omega^{-\nu x}, \qquad q_\nu=q_\nu(s/N).$$

写

$$n=Lh+t, \qquad0\le t<h.$$

非参考 chain 的容量等于对应原 chain 长度，即 `L+1`（`k<t`）或 `L`（`k>=t`）。把参考坐标临时补回其原 chain 长度，只会增加平方和。Fourier inversion 给出扩展向量

$$\delta_k =\frac1g\sum_{\nu=1}^{g-1} S_\nu(a,d)\omega^{\nu k}q_\nu^{L+\mathbf1_{k<t}}.$$

由于中心化还会减小平方和，

$$V_{a,d}(s) \le\sum_{k=0}^{h-1}|\delta_k|^2.$$

把该向量分成等容量主项和 prefix perturbation。由 `h=mg+1`，

$$\sum_{k=0}^{h-1}\omega^{(\nu-\mu)k} = \begin{cases} h,&\nu=\mu,\; 1,&\nu\ne\mu. \end{cases}$$

因此等容量主项满足

$$\|U\|_2^2 \le \frac{2h}{g^2} \sum_{\nu=1}^{g-1} |S_\nu(a,d)|^2|q_\nu|^{2L}.$$

prefix perturbation 的 Fourier 系数多出 `q_nu-1`。用 `|q_nu-1|<=2`，并把 prefix 平方和放大到全部 `h` 个坐标，得到

$$\|P\|_2^2 \le \frac{8h}{g^2} \sum_{\nu=1}^{g-1} |S_\nu(a,d)|^2|q_\nu|^{2L}.$$

最后使用 `||U+P||^2<=2||U||^2+2||P||^2`：

$$\boxed{ V_{a,d}(s) \le \frac{20h}{g^2} \sum_{\nu=1}^{g-1} |S_\nu(a,d)|^2|q_\nu(s/N)|^{2L}. }$$

这是所需的一维 residue Parseval 界；它避免了逐 chain 绝对值所产生的额外 `h` 因子。

## 6. Rank-local Parseval 衰减

区间 character 满足精确 Parseval 恒等式

$$\sum_{\nu=1}^{g-1}|S_\nu(a,d)|^2 =d(g-d).$$

沿用第 36 篇

$$\tau_s=\frac{\min(s,N-s)}{hg^2}.$$

当 `n>=4h` 时，已有

$$|q_\nu(s/N)|^L \le \exp\left( -2\tau_s\min(\nu,g-\nu)^2 \right).$$

故得到统一但未最优化的界

$$\boxed{ V_{a,d}(s) \le 20h\frac{d(g-d)}{g^2}e^{-4\tau_s}. }$$

把它代入稳定性引理，便把固定 interval 的逐 chain 线性损失降为标准差尺度。尤其当 `beta_(a,d)(s)=0` 时，`bar p=d/g`，从而

$$\boxed{ \mathbb E|Z_{a,d}-md| \le \mathbb E \left| \mathrm{Binomial}\left(h-1,\frac dg\right)-md \right|. }$$

## 7. 完全中心化部分的 rank 求和

先隔离所有 active intervals 都满足

$$\beta_{a,d}(s)=0$$

的稳定性修正。此时 `bar p=d/g`，并且

$$\bar\sigma^2 =(h-1)\frac{d(g-d)}{g^2}.$$

第 1 节与第 6 节合起来给出每个 interval 的差距

$$0\le \mathbb E \left| \mathrm{Binomial}\left(h-1,\frac dg\right)-md \right| -\mathbb E|Z_{a,d}-md| \le C\sqrt h\,e^{-4\tau_s}.$$

固定参考 residue 时至多有 `g-1` 个 active intervals；再对参考 residue 的任意概率分布平均，不会增大该上界。因此完全中心化的 interval-stability 部分满足 pointwise 界

$$Cg\sqrt h\,e^{-4\tau_s}.$$

最后

$$\sum_{s=0}^{N} e^{-4\min(s,N-s)/(hg^2)} =O(hg^2),$$

所以该部分已经达到目标量级

$$\boxed{ O(g^3h^{3/2}). }$$

这不是完整 independent residual 的界：一般情形还必须同时控制非零 `beta_(a,d)`，并比较非均匀参考 residue 权重与定义 `psi(h,g)` 时的均匀基线。

## 8. 当前边界

本篇已经证明：

1. 固定均值下的凸序方向；
2. `V/bar sigma` 量级的定量稳定界；
3. `V_(a,d)(s)` 的一维 Fourier–Parseval rank-local 衰减。

第 38 篇随后联合处理了 mean shift 与参考 residue 权重，并证明

$$\sum_s|I_{l,s}-\psi(h,g)| =O(g^3h^{3/2})$$

对 `h=mg+1`、`n>=4h` 一致成立。因此 independent 部分已经封口；尚未完成的是 Bernstein conditioning 的加权曲率。

## 9. 精确核验

`tools/shell_sort_hmg1_interval_counts.py` 现同时输出：

- interval mean bias；
- 二次不均匀度 `V`；
- Hoeffding convex-order gap；
- gap 相对于 `min(bar sigma,V/bar sigma)` 的最大有限比值；
- `V` 相对于 spectral Parseval 界和 rank-decay 界的最大比值。

在 `(n,h,g)=(5,4,3)` 上，所有 interval mean biases 都为零，全部 convex-order gaps 非负，最大诊断比值约为

$$0.725775.$$

收缩恒等式仍精确复现

$$\sum_l\frac1n\sum_s I_{l,s}=\frac74.$$

另用容量不等且 mean bias 非零的 `(n,h,g,l)=(30,7,3,5)` 检查新上界；所有 ranks 与 intervals 中，实际 `V` 除以第 5 节 spectral 上界的最大比值约为 `0.04891`，除以第 6 节 rank-decay 上界的最大比值约为 `0.03421`。这些数值只作公式回归，不参与证明。

复现命令：

```powershell
python -B tools\shell_sort_hmg1_interval_counts.py `
    --n 5 --h 4 --g 3 --position 0 --verify
```
