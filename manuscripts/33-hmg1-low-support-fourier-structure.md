# `h=mg+1` 第三趟 observable 的低支撑 Fourier 结构

本篇继续第 32 篇的有限恒等式，只研究

$$\widehat F_l(\nu), \qquad |\mathrm{supp}\nu|=1,2.$$

不扩大 `n`，也不做 Poisson 或局部极限定理。目标是先判断最低支撑 Fourier modes 是否真实存在，以及它们与 conditioning 项能否自动抵消。

## 1. 记号

仍设

$$h=mg+1, \qquad \omega=e^{2\pi i/g}.$$

参考 chain 为

$$r=l\bmod h.$$

对 `1<=d<g`，令

$$A_d =\mathbb E \left| \mathrm{Binomial}(mg,d/g)-md \right|.$$

再定义区间 character sum

$$S_\nu(j,d) =\sum_{x=j+1}^{j+d}\omega^{-\nu x}.$$

## 2. 单坐标 modes

### 2.1 频率落在参考 chain

直接对其余 `h-1=mg` 个均匀 residues 积分，得到

$$\boxed{ \widehat F_l(\nu e_r) =C_\nu^{\mathrm{ref}} := \frac1g \sum_{d=1}^{g-1} A_d \sum_{j=0}^{g-1-d} \omega^{-\nu j}. }$$

这个系数与 `l` 的具体位置无关，只依赖 `m,g,nu`。它一般不为零。

例如 `h=4,g=3` 时

$$C_1^{\mathrm{ref}} =\frac8{27}-\frac{8\sqrt3}{81}i, \qquad C_2^{\mathrm{ref}}=\overline{C_1^{\mathrm{ref}}}.$$

所以 support-1 modes 不会逐项全部消失。

### 2.2 频率落在非参考 chain

固定一个 `k!=r`。令

$$Z_d\sim\mathrm{Binomial}(mg-1,d/g)$$

并定义一次离散差分

$$\Delta_d =\mathbb E|Z_d+1-md|-\mathbb E|Z_d-md|.$$

因为

$$|z+1-a|-|z-a| = \begin{cases} -1,&z<a,\; 1,&z\ge a, \end{cases}$$

所以

$$\Delta_d =1-2\Pr(Z_d\le md-1).$$

单坐标系数为

$$\widehat F_l(\nu e_k) =\frac1{g^2} \sum_{d=1}^{g-1} \Delta_d K_d(\nu),$$

其中

$$K_d(\nu) =\sum_{j=0}^{g-1-d}S_\nu(j,d).$$

两个精确对称性为

$$\Delta_{g-d}=-\Delta_d$$

和

$$K_{g-d}(\nu)=K_d(\nu).$$

第二式可由

$$K_d(\nu) = \left(\sum_{j=0}^{g-1-d}\omega^{-\nu j}\right) \left(\sum_{x=1}^{d}\omega^{-\nu x}\right)$$

直接看出，因为交换 `d` 与 `g-d` 只交换两个等比和。于是：

$$\boxed{ \widehat F_l(\nu e_k)=0 \qquad(k\ne r,\;\nu\ne0). }$$

所以所有单坐标 Fourier 质量都集中在参考 chain 上。

## 3. 对 `l`、rank 和 phase 求和后仍不普遍消失

令第 `r` 条 `h`-链长度为 `ell_r`，并写

$$q_\nu(p)=1-p+p\omega^\nu, \qquad p_s=\frac{s}{n-1}.$$

全部 support-1 modes 对 independent-minus-uniform 项的贡献为

$$\boxed{ \Phi^{(1)} =\frac1n \sum_{s=0}^{n-1} \sum_{\nu=1}^{g-1} C_\nu^{\mathrm{ref}} \sum_{r=0}^{h-1} \ell_r\omega^{\nu r} q_\nu(p_s)^{\ell_r-1}. }$$

这个和不恒为零。例如

$$(n,h,g)=(5,4,3)$$

时精确得到

$$\boxed{ \Phi^{(1)}=\frac{16}{27}. }$$

因此单坐标 modes 既不逐项全消失，也不在对 `l` 和相位求和后普遍消失。`g=2` 的若干小实例中总单频贡献为零，是额外的二元对称性，不是一般现象。

## 4. 双坐标 modes 的显式公式

双坐标只有两种类型。

### 4.1 一个参考坐标和一个非参考坐标

对 `k!=r`，

$$\boxed{ \widehat F_l(\nu e_r+\mu e_k) = \frac1{g^2} \sum_{d=1}^{g-1} \Delta_d \sum_{j=0}^{g-1-d} \omega^{-\nu j}S_\mu(j,d). }$$

这里的 `Delta_d` 与单坐标分析相同。

### 4.2 两个非参考坐标

令

$$W_d\sim\mathrm{Binomial}(mg-2,d/g)$$

并定义二阶离散差分

$$\Gamma_d =\mathbb E|W_d+2-md| -2\mathbb E|W_d+1-md| +\mathbb E|W_d-md|.$$

则对不同的 `k,k'!=r`，

$$\boxed{ \widehat F_l(\nu e_k+\mu e_{k'}) = \frac1{g^3} \sum_{d=1}^{g-1} \Gamma_d \sum_{j=0}^{g-1-d} S_\nu(j,d)S_\mu(j,d). }$$

这些公式已经利用了非参考 chains 的置换对称性。`nu<->-nu` 给出共轭项，交换 `(k,nu)` 与 `(k',mu)` 不改变第二类系数。

## 5. 低支撑联合量

定义

$$\boxed{ \Phi_{\mathrm{low}} =\Phi_{\mathrm{cond}} +\Phi^{(1)} +\Phi^{(2)}. }$$

两个精确实例说明，conditioning 与低频层之间没有统一的完全抵消。

### `(n,h,g)=(4,3,2)`

$$\Phi_{\mathrm{cond}}=\frac19, \qquad \Phi^{(1)}=0, \qquad \Phi^{(2)}=-\frac5{18},$$

所以

$$\Phi_{\mathrm{low}}=-\frac16=\mathcal R.$$

这个最小实例没有 support `>=3` 的剩余贡献。

### `(n,h,g)=(5,4,3)`

$$\Phi_{\mathrm{cond}}=\frac5{12}, \qquad \Phi^{(1)}=\frac{16}{27}, \qquad \Phi^{(2)}=-\frac89.$$

因此

$$\boxed{ \Phi_{\mathrm{low}}=\frac{13}{108}>0. }$$

但 support `>=3` 的贡献为

$$-\frac{11}{12},$$

最终才得到

$$\mathcal R=-\frac{43}{54}.$$

所以在一般 `g` 下，余项的符号不能只由 conditioning、support-1 和 support-2 决定；高支撑 modes 可能已经在最小非二元实例中承担主导负贡献。

## 6. 计算核验

新增工具：

`tools/shell_sort_hmg1_low_support.py`。

它分别计算 support `1`、`2` 和 `>=3` 的总贡献，并在 `g^h` 预算允许时，把上述低支撑显式公式与完整 residue cube 的直接 DFT 逐系数比较。

对 `(4,3,2)`、`(5,4,3)`、`(7,4,3)` 和 `(8,5,2)` 共完成 3,424 个直接系数核验，最大误差为

$$1.71\times10^{-16}.$$

所有测试中非参考 chain 的单坐标系数均在机器精度下为零，与上面的严格证明一致。

## 7. 下一步边界

当前已确定：

$$\boxed{ \begin{aligned} &\widehat F_l(\nu e_k)=0 &&\text{若 }k\ne l\bmod h,\; &\widehat F_l(\nu e_{l\bmod h})\not\equiv0, &&\text{且总单频贡献不普遍抵消},\; &\Phi_{\mathrm{cond}}+\Phi^{(1)}+\Phi^{(2)} &&\text{没有统一符号。} \end{aligned} }$$

低支撑结果已经说明有限阶截断不可行。下一步不再逐个展开 support `>=3` 的系数，而是：

1. 对 `f_l=F_l-psi(h,g)` 定义 support-level Fourier energy，并用 Parseval、ANOVA、bounded differences、Efron–Stein 或 martingale differences 一次控制全部高支撑 modes；
2. 将 energy 与精确 multiplier `|q_nu(p)|^2=1-4p(1-p)sin^2(pi*nu/g)` 配对，避免对 `g^h` 个 modes 分别取绝对值；
3. 在估计前先对全部 ranks 求和，利用 `sum_s exp(-c*min(s,N-s)/(hg^2))=O(hg^2)`，不先人为切出带对数的 boundary；
4. 把 conditioning 精确写成 Bernstein smoothing error，并用 `T_(l,s)` 的离散二阶差分分析其曲率；
5. `hg^2` 只作为最低 mode 的 mixing onset。若最终仍需逐 mode 一致估计，可能需要 `hg^2*log(hg)`；只有全频谱抵消能够消除这个对数。

## 8. 复现

```powershell
$env:PYTHONDONTWRITEBYTECODE='1'

python tools\shell_sort_hmg1_low_support.py `
    --n 5 --h 4 --g 3 `
    --direct-budget 1000
```
