# 突破二十七：`h=mg+1` 的有限 counter–conditioning–Fourier 恒等式

第 31 篇提出把第三趟 residual

$$\mathcal R(n;h,g)=M_3(n;h,g)-\psi(h,g)n$$

理解成周期、边界和相关性三类机制，但那只是研究纲领。本篇退回有限参数，只处理

$$\boxed{h=mg+1}, \qquad m\ge1, \quad 1<g<h<n,$$

并给出一个没有渐近 `O`、没有丢弃 Fourier 相位的精确恒等式。这里的三项分解依赖一个显式选择的 boundary-rank 集合；它是可核验的 bookkeeping identity，不是已经证明唯一或规范的渐近分解。

## 1. 两种严格等价的 counter 表示

数组位置从 `0` 到 `n-1`。令第 `k` 条 `h`-链为

$$C_k=\{i:0\le i<n,\;i\equiv k\pmod h\}, \qquad 0\le k<h.$$

固定被考察的位置 `l`，记

$$r_l=l\bmod h, \qquad c_{k,l}=|C_k\setminus\{l\}|, \qquad \sum_{k=0}^{h-1}c_{k,l}=n-1=:N.$$

令

$$S_l=\mathrm{card}\,\{i\ne l:X_i<X_l\}$$

是 `X_l` 的零基 rank。对均匀随机排列，`S_l` 在 `0,...,N` 上均匀。再令

$$Y_{k,l} =\mathrm{card}\,\{i\in C_k\setminus\{l\}:X_i<X_l\}.$$

### 定理 1：固定 rank 的真实联合分布

对任意 `s=0,...,N`，

$$\boxed{ \Pr(Y_{\cdot,l}=y\mid S_l=s) = \mathbf1_{\{\sum_ky_k=s\}} \frac{\prod_{k=0}^{h-1}\binom{c_{k,l}}{y_k}} {\binom Ns}. }$$

证明只需观察：给定 `X_l` 的 rank 为 `s`，其余 `N` 个位置中恰有一个均匀随机的 `s`-子集装有更小元素；按 `h`-链分块即得到 multivariate-hypergeometric law。

固定 `0<s<N`，任取 `0<p<1`，并令独立随机变量

$$B_{k,l}^{(p)}\sim\mathrm{Binomial}(c_{k,l},p).$$

则

$$\boxed{ Y_{\cdot,l}\mid S_l=s \stackrel d= B_{\cdot,l}^{(p)}\mid\sum_kB_{k,l}^{(p)}=s. }$$

因为在条件 `sum y_k=s` 下，乘积概率中的 `p^s(1-p)^(N-s)` 完全约掉。端点 `s=0,N` 分别取 `p=0,1` 时同样成立。

这也澄清了两个视角：

- 条件于连续值 `X_l=t` 时，Janson–Knuth 的各 chain counters 是独立的 `Binomial(c_(k,l),t)`；
- 条件于离散 rank `S_l=s` 时，它们是上述固定总量的 hypergeometric 向量。

conditioning 只属于第二种表示，不能不加说明地塞回第一种表示。

## 2. `h=mg+1` 时真实 observable 的简化

Janson–Knuth 定义

$$J_{k,l}(y)=(k+hy_k)\bmod g.$$

因为 `h=mg+1`，所以

$$\boxed{J_{k,l}(y)=(k+y_k)\bmod g.}$$

固定两个最终 lists `j<j'`。沿步长 `h mod g=1` 从 `j` 到 `j'` 的距离是 `d=j'-j`，经过的 residue 集合为

$$H_{j,j'}=\{j+1,\ldots,j'\},$$

并且

$$\left\lfloor\frac{hd}{g}\right\rfloor=md.$$

定义整数值 observable

$$\boxed{ F_l(y) = \sum_{b=J_{r_l,l}(y)+1}^{g-1} \left| \sum_{\substack{0\le k<h\\ k\ne r_l}} \mathbf1\!\left\{ J_{r_l,l}(y)<J_{k,l}(y)\le b \right\} -m\bigl(b-J_{r_l,l}(y)\bigr) \right|. }$$

它已经先对全部 `j<j'` list pairs 求和。后续比较真实模型与理想模型时，不再对每个 pair 的误差分别取绝对值；上式内部的绝对值是原始 inversion observable 自身的一部分。

由 Janson–Knuth Lemma 1–2 得到有限等式

$$\boxed{ M_3(n;h,g) =\frac1n \sum_{l=0}^{n-1} \sum_{s=0}^{N} \frac{ \displaystyle \sum_{\substack{0\le y_k\le c_{k,l}\\ \sum_ky_k=s}} \left(\prod_k\binom{c_{k,l}}{y_k}\right)F_l(y) }{\binom Ns}. }$$

这是有限 `n,h,g` 下的精确第三趟公式，不包含排列枚举，也不包含渐近误差。

## 3. conditioned 与 independent 的精确差

定义

$$A_{l,q} =\sum_{\substack{0\le y_k\le c_{k,l}\\ \sum_ky_k=q}} \left(\prod_k\binom{c_{k,l}}{y_k}\right)F_l(y).$$

真实 rank-`s` 期望为

$$T_{l,s}=\frac{A_{l,s}}{\binom Ns}.$$

取 `p_s=s/N` 并去掉固定总量条件，得到独立 binomial 参照期望

$$\boxed{ I_{l,s} =\sum_{q=0}^{N} A_{l,q}p_s^q(1-p_s)^{N-q}. }$$

所以 conditioned 与 independent 的精确差为

$$\boxed{ \Phi_{\mathrm{cond}} =\frac1n\sum_{l=0}^{n-1}\sum_{s=0}^{N} (T_{l,s}-I_{l,s}). }$$

这里没有使用 convex order，也没有预设 `Phi_cond` 的符号。

## 4. 保留复相位的有限 Fourier 等式

令

$$\omega=e^{2\pi i/g}, \qquad q_\nu(p)=1-p+p\omega^\nu.$$

对独立 `B_(k,l)~Binomial(c_(k,l),p)`，有限 Fourier inversion 给出

$$\boxed{ \Pr\bigl((k+B_{k,l})\bmod g=a\bigr) =\frac1g\sum_{\nu=0}^{g-1} \omega^{\nu(k-a)}q_\nu(p)^{c_{k,l}}. }$$

把 `F_l` 视为 `Z_g^h` 上的函数，定义

$$\widehat F_l(\nu) =g^{-h}\sum_{a\in\mathbb Z_g^h} F_l(a)\omega^{-\sum_k\nu_ka_k}.$$

由于各 binomial counters 独立，先对完整 residue tuple 和全部 list pairs 求和，得到

$$\boxed{ I_{l,s} =\sum_{\nu\in\mathbb Z_g^h} \widehat F_l(\nu) \omega^{\sum_k\nu_k k} \prod_{k=0}^{h-1} q_{\nu_k}(p_s)^{c_{k,l}}. }$$

零频项为

$$\widehat F_l(0) =\mathbb E[F_l(U_0,\ldots,U_{h-1})] =\psi(h,g),$$

其中 `U_k` 独立均匀于 `Z_g`。最后一个等号也可由 `h-1=mg`、`d<->g-d` 对称以及 `Binomial(mg,d/g)` 的绝对中心偏差直接推出。因此

$$\boxed{ I_{l,s}-\psi(h,g) =\sum_{\nu\ne0} \widehat F_l(\nu) \omega^{\sum_k\nu_k k} \prod_k q_{\nu_k}(p_s)^{c_{k,l}}. }$$

这里没有对单个 Fourier mode 取模。`nu` 与 `-nu` 项互为共轭，因此总和严格为实数；零和、共轭及算术抵消都仍然可见。

## 5. 参数化的精确三项恒等式

取任意显式集合

$$\mathcal B\subseteq\{0,\ldots,N\},$$

称为 boundary ranks，但不假设它有唯一正确的渐近宽度。定义

$$\Phi_{\mathrm{bdry}}(\mathcal B) =\frac1n\sum_l\sum_{s\in\mathcal B} (I_{l,s}-\psi),$$

以及

$$\Phi_{\mathrm{Fourier}}(\mathcal B) =\frac1n\sum_l\sum_{s\notin\mathcal B} \sum_{\nu\ne0} \widehat F_l(\nu) \omega^{\sum_k\nu_k k} \prod_kq_{\nu_k}(p_s)^{c_{k,l}}.$$

于是得到主恒等式：

$$\boxed{ \mathcal R(n;mg+1,g) =\Phi_{\mathrm{cond}} +\Phi_{\mathrm{bdry}}(\mathcal B) +\Phi_{\mathrm{Fourier}}(\mathcal B). }$$

证明只是逐项插入 `I_(l,s)`，再把 `s` 按 `B` 与补集分开。它的价值不在形式上的加减同一项，而在于三部分现在都有明确有限概率和／Fourier 和，可以逐项计算，也可以分别寻找估计。

工具采用参数化端点集合

$$\mathcal B_b =\{0,\ldots,b-1\} \cup\{N-b+1,\ldots,N\}.$$

默认 `b=1`。将来若证明自然边界宽度是 `Theta(hg^2)`，再让 `b` 随参数增长；本篇不预设这一结论。

## 6. 最小实例否定“conditioning 项自动非正”

对

$$(n,h,g)=(4,3,2), \qquad \mathcal B=\{0,3\},$$

精确计算得到

$$\psi(3,2)=\frac14, \qquad M_3=\frac56, \qquad \mathcal R=-\frac16.$$

三项分别为

$$\boxed{ \Phi_{\mathrm{cond}}=\frac19, \qquad \Phi_{\mathrm{bdry}}=-\frac14, \qquad \Phi_{\mathrm{Fourier}}=-\frac1{36}. }$$

确有

$$\frac19-\frac14-\frac1{36}=-\frac16.$$

因此，即使总 residual 为负，固定总量 conditioning 相对同参数独立 binomials 的修正也可以为正。任何 convex-order 路线都必须研究完整 `F_l` 的联合几何和 Fourier/mixing 项，不能只凭“容量更平衡”判断符号。

## 7. 精确工具与交叉验证

新增 `tools/shell_sort_hmg1_identity.py`。它完成：

1. 枚举 counter totals 并验证 multivariate Vandermonde 恒等式；
2. 用有理数计算 `T_(l,s)`、`I_(l,s)` 和全部三项；
3. 与现有 chain-counter DP 的 `final_moves` 精确比较；
4. 在 `g^h` 预算允许时，用复数有限 DFT 重算每个 independent expectation；
5. 不扩大 `n`，只把现有小规模 oracle 用于逐分量验证。

完整核验到 `n<=10` 的全部 `h=mg+1` 实例：

$$\boxed{ 41\text{ 个实例，0 个预算跳过，全部有理恒等式与 DP 精确一致。} }$$

其中完成了 171 个零频项 `hat(F_l)(0)=psi(h,g)` 的精确有理核验，以及 1,401 个 position-rank Fourier checks；后者的最大复数舍入误差为

$$2.94\times10^{-15}.$$

主分解和 DP 比较全部使用 `Fraction` 精确完成；复数 DFT 只是对保留相位公式的独立数值交叉验证。

## 8. 下一步估计对象

本篇尚未证明新的 residual 上界或符号定理。现在可以合法研究：

1. 对 `nu != 0` 的完整 tuple Fourier 和先利用共轭、平移及 `sum_(j<j')` 结构，再估计绝对值；
2. 研究 `Phi_cond` 与非零频项之间是否存在精确抵消，而不是分别猜符号；
3. 把 `b=Theta(hg^2)` 只视为最低非零 mode 开始获得常数谱衰减的 mixing onset；若仍需对大量 modes 逐项取绝对值，boundary width 可能要达到 `hg^2*log(hg)`，只有先证明低支撑 modes 消失或联合抵消后，才可能把宽度压回纯 `Theta(hg^2)`；
4. 在端点 ranks 中使用 Poisson／beta-binomial 展开，寻找显式常数或周期项；
5. 只有证明 `F_l` 具有所需的离散联合凸性并确定 conditioning 比较方向后，才使用 convex order。

当前严格边界是：

$$\boxed{ \text{有限三项恒等式已经建立；} \quad \text{三项的独立符号和渐近阶仍然开放。} }$$

## 9. 复现

最小精确实例：

```powershell
$env:PYTHONDONTWRITEBYTECODE='1'

python tools\shell_sort_hmg1_identity.py `
    --n 4 --h 3 --g 2 `
    --boundary-width 1 `
    --fourier-budget 1000
```

核验现有小规模范围：

```powershell
python tools\shell_sort_hmg1_identity.py `
    --verify-through 10 `
    --state-budget 20000 `
    --fourier-budget 1000
```
