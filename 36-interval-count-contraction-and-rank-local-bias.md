# Interval-count 收缩与 rank-local 均值偏差

本篇不再测量 `Z_g^h` 上的完整联合分布。固定 `h=mg+1`，直接研究

$$D_{l,s}=I_{l,s}-\psi(h,g).$$

## 1. 精确一维收缩

固定位置 `l`、rank `s` 和参考 residue

$$J_{r_l,l}=a.$$

对 `a<b<g` 定义

$$Z_{a,b} =\sum_{k\ne r_l} \mathbf1\{a<J_{k,l}\le b\}.$$

在 independent-binomial model 下，各 `J_(k,l)` 相互独立，所以 `Z_(a,b)` 是一维 Poisson-binomial 随机变量。于是

$$\boxed{ I_{l,s} =\sum_{a=0}^{g-1} \Pr(J_{r_l,l}=a) \sum_{b=a+1}^{g-1} \mathbb E \left|Z_{a,b}-m(b-a)\right|. }$$

这个公式只需要每条 chain 的一维 residue marginal 和 Poisson-binomial convolution，不构造联合 residue tuple。

## 2. 均值偏差与方差

记 `d=b-a`，并令

$$p_{k,a,d}(s) =\Pr(a<J_{k,l}\le a+d).$$

则

$$\boxed{ \beta_{a,d}(s) =\mathbb EZ_{a,a+d}-md =\sum_{k\ne r_l} \left(p_{k,a,d}(s)-\frac dg\right). }$$

方差为

$$\boxed{ \sigma_{a,d}^2(s) =\sum_{k\ne r_l} p_{k,a,d}(s)(1-p_{k,a,d}(s)). }$$

若写

$$\delta_k=p_{k,a,d}(s)-\frac dg,$$

则有精确恒等式

$$\boxed{ \sigma_{a,d}^2(s) =mg\frac dg\left(1-\frac dg\right) +\left(1-\frac{2d}{g}\right)\beta_{a,d}(s) -\sum_{k\ne r_l}\delta_k^2. }$$

所以方差差异由同一个均值偏差和一个非正平方修正控制。

## 3. `h=mg+1` 的 character cancellation

令

$$q_\nu=q_\nu(s/N), \qquad S_\nu(a,d)= \sum_{x=a+1}^{a+d}\omega^{-\nu x}.$$

单链 residue Fourier inversion 给出

$$\beta_{a,d}(s) =\frac1g \sum_{\nu=1}^{g-1} S_\nu(a,d) A_{\nu,r_l}(s),$$

其中

$$A_{\nu,r}(s) =\sum_{k\ne r} \omega^{\nu k}q_\nu^{c_{k,l}}.$$

写

$$n=Lh+t, \qquad0\le t<h.$$

对非参考 chains，容量为 `L+1`（`k<t`）或 `L`（`k>=t`）。又因为

$$\sum_{k=0}^{h-1}\omega^{\nu k}=1 \qquad(h=mg+1),$$

所以

$$\boxed{ A_{\nu,r}(s) =q_\nu^L \left[ 1-\omega^{\nu r} +(q_\nu-1) \left( \sum_{k=0}^{t-1}\omega^{\nu k} -\mathbf1_{r<t}\omega^{\nu r} \right) \right]. }$$

几何和满足

$$|q_\nu-1| \left| \sum_{k=0}^{t-1}\omega^{\nu k} \right| \le2,$$

从而得到不含 `h` 因子的统一界

$$\boxed{ |A_{\nu,r}(s)| \le6|q_\nu(s/N)|^L. }$$

这正是逐 chain 三角不等式中的 `h` 因子被几何抵消消掉的位置。

## 4. Rank-local 衰减

令

$$u_s=\min(s,N-s), \qquad \tau_s=\frac{u_s}{hg^2}.$$

在 `n>=4h` 时，`L>=N/(2h)`。由精确 multiplier 模长公式和

$$\sin\frac{\pi\nu}{g} \ge\frac{2\min(\nu,g-\nu)}g$$

得到

$$|q_\nu(s/N)|^L \le \exp\left( -2\tau_s\min(\nu,g-\nu)^2 \right).$$

因此一个直接但尚未最优化的 envelope 是

$$\boxed{ |\beta_{a,d}(s)| \le 6g\,e^{-2\tau_s}. }$$

它已经具有所需的 rank-local 指数衰减，并且前因子不含 `h`。更精细地保留 `S_nu(a,d)` 与 Gaussian character sum 可以继续改善 `g` 因子。

## 5. 稳定性引理的后续完成

仅靠均值和方差恒等式不能单独推出

$$|D_{l,s}| \le Cg\sqrt h\,P(\tau_s)e^{-c\tau_s}.$$

原因是 Poisson-binomial 的绝对中心矩不只由均值和方差决定。这个一维稳定性问题已在第 37 篇用 Hoeffding convex order、成对均衡和 leave-two-out 局部点概率解决。其结论为

$$\left| \mathbb E|Z-md| -\mathbb E|Z^*-md| \right|$$

可由

$$|\beta| +C\frac{V}{\sqrt{M\bar p(1-\bar p)}}$$

控制，其中 `V=sum_k(p_k-bar p)^2`。第 37 篇还进一步用一维 residue Parseval 证明了 `V` 的 rank-local 衰减。完整的 `(a,d,s)` 求和与 conditioning 曲率仍未完成。

## 6. 精确后端与核验

新增 `tools/shell_sort_hmg1_interval_counts.py`。它使用精确 `Fraction`：

- 计算每条 chain 的 binomial residue marginal；
- 构造每个 `Z_(a,b)` 的 Poisson-binomial law；
- 输出每个 rank 的 `I_(l,s)`、最大 `|beta|` 和最大方差；
- 对全部 positions 求和后与第 32 篇 independent-mixture 后端精确比较。

在 `(n,h,g)=(5,4,3)` 上，收缩后端得到

$$\sum_l\frac1n\sum_sI_{l,s} =\frac74,$$

与旧后端完全一致；该等容量实例的全部 interval mean biases 还恰好为零。

## 7. 复现

```powershell
$env:PYTHONDONTWRITEBYTECODE='1'

python tools\shell_sort_hmg1_interval_counts.py `
    --n 5 --h 4 --g 3 --position 0 --verify
```
