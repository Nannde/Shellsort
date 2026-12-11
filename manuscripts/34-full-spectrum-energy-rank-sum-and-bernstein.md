# 全频谱能量、rank-sum 与 Bernstein 曲率恒等式

本篇不再展开单个高支撑 Fourier 系数。仍固定 `h=mg+1`，令

$$f_l=F_l-\psi(h,g), \qquad E_r(l)= \sum_{|\mathrm{supp}\nu|=r} |\widehat f_l(\nu)|^2.$$

## 1. 全频谱 weighted-energy 定理

令 `U` 均匀分布于 `Z_g^h`，并令 `U^(k)` 把第 `k` 个坐标独立重采样。Fourier–ANOVA 恒等式给出

$$\frac12 \mathbb E \left(f_l(U)-f_l(U^{(k)})\right)^2 = \sum_{\nu:\nu_k\ne0} |\widehat f_l(\nu)|^2.$$

对 `k!=l mod h`，改变一个非参考 residue 最多改变 `g` 个区间计数，而绝对值函数是 `1`-Lipschitz，所以

$$|F_l(U)-F_l(U^{(k)})|\le g.$$

对参考坐标，固定其 residue 后写

$$F_l= \sum_d|Q_d-md|, \qquad Q_d\sim\mathrm{Binomial}(mg,d/g).$$

由 Cauchy–Schwarz，

$$\mathbb E F_l^2 \le g\sum_{d=1}^{g-1} \mathrm{Var}(Q_d) = \frac{(h-1)(g^2-1)}6.$$

因此参考坐标重采样满足

$$\mathbb E(F_l-F_l')^2 \le4\mathbb EF_l^2 \le \frac{2(h-1)(g^2-1)}3.$$

对全部坐标求和得到：

$$\boxed{ \sum_{r=1}^{h}rE_r(l) \le \frac{(h-1)(5g^2-2)}6 <\frac56hg^2. }$$

特别地，

$$E_r(l) \le \frac{(h-1)(5g^2-2)}{6r},$$

且整个 energy sequence 已在权重 `r` 下统一可和。这正是把经典逐 counter 的线性损失替换成平方能量控制的入口。

## 2. 精确 multiplier 与先做 rank-sum

对 mode `nu` 定义容量加权谱质量

$$L_l(\nu) = \sum_{k=0}^{h-1} c_{k,l} \sin^2\frac{\pi\nu_k}{g}.$$

由

$$|q_a(p)|^2 =1-4p(1-p) \sin^2\frac{\pi a}{g}$$

以及 `1-x<=e^(-x)`，有

$$\left| \prod_kq_{\nu_k}(p)^{c_{k,l}} \right| \le \exp\left(-2p(1-p)L_l(\nu)\right).$$

令 `p_s=s/N`、`u=min(s,N-s)`。因为

$$p_s(1-p_s)\ge\frac{u}{2N},$$

所以先对全部 ranks 求和得到

$$\boxed{ \sum_{s=0}^{N} \left| \prod_kq_{\nu_k}(s/N)^{c_{k,l}} \right| \le 2\left(1+\frac{N}{L_l(\nu)}\right). }$$

若所有相关 chain capacities 至少为 `N/(2h)`，则对 support 大小 `r>=1`，利用

$$\sin\frac\pi g\ge\frac2g$$

得到

$$L_l(\nu) \ge \frac{2rN}{hg^2},$$

从而

$$\boxed{ \sum_s \left| \prod_kq_{\nu_k}(s/N)^{c_{k,l}} \right| \le 2+\frac{hg^2}{r}. }$$

因此 `hg^2` 确实自然地由 rank-sum 产生，不需要先切出 `hg^2*log(hg)` 的逐-rank一致边界。对数只会在重新退回逐 mode／逐 rank 最大值时出现。

这仍未单独证明总 Fourier remainder 的目标界：下一障碍是把 level energy 与同一 level 的 multiplier `L2` 质量配对，而不能把上式再对所有 modes 做 `L1` 求和。

## 3. Conditioning 是精确 Bernstein smoothing error

由

$$A_{l,q}=\binom NqT_{l,q}$$

立即得到

$$I_{l,s} = \sum_{q=0}^{N} \binom Nq \left(\frac{s}{N}\right)^q \left(1-\frac{s}{N}\right)^{N-q} T_{l,q} =\mathbb E[T_{l,Q_s}],$$

其中

$$Q_s\sim\mathrm{Binomial}(N,s/N).$$

任意离散序列满足 Newton–hinge 展开

$$T_{l,q} =T_{l,0} +q\Delta T_{l,0} +\sum_{u=0}^{N-2} (q-u-1)_+\Delta^2T_{l,u}.$$

Bernstein kernel 保持常数和一次函数，因此

$$\boxed{ T_{l,s}-I_{l,s} = \sum_{u=0}^{N-2} K_N(s,u)\Delta^2T_{l,u}, }$$

其中

$$K_N(s,u) =(s-u-1)_+ -\mathbb E(Q_s-u-1)_+.$$

由于 hinge 函数是凸函数且 `E Q_s=s`，Jensen 不等式给出

$$\boxed{K_N(s,u)\le0.}$$

所以 conditioning 的符号完全由 `T_(l,u)` 的离散曲率组合决定：局部凸区贡献非正，局部凹区贡献非负。第 32 篇最小实例中的正 conditioning 项因此是曲率效应，而不是 convex-order 原理失效的神秘例外。

对 `l,s` 求和后，

$$\Phi_{\mathrm{cond}} =\frac1n \sum_{l=0}^{n-1} \sum_{u=0}^{N-2} \left( \sum_{s=0}^{N}K_N(s,u) \right) \Delta^2T_{l,u}.$$

下一步只需控制二阶差分及其与显式负 kernel 的配对，不再需要抽象猜测联合凸序方向。

## 4. 全频谱核验

新增 `tools/shell_sort_hmg1_energy.py`，直接在小 residue cube 上计算全部 Fourier coefficients，但只输出 support-level energy，不列举高支撑系数。

代表性结果：

| `(h,g)` | `sum_r E_r` | `sum_r r E_r` | 理论上界 `h*g^2` |
| --- | ---: | ---: | ---: |
| `(4,3)` | `0.5871056241` | `1.1851851852` | `36` |
| `(5,2)` | `0.359375` | `0.75` | `20` |

两例中 Parseval、weighted-energy/resampling-influence 和共轭对称均逐项通过；最大数值误差低于 `7e-16`。

## 5. 当前边界

本篇已经证明了可按 `r` 加权求和的全频谱能量界，也证明了单个 mode 在先做 rank-sum 后只产生 `O(1+hg^2/r)` 的 multiplier 质量。

尚缺的是 level-wise 配对不等式：

$$\sum_{|\mathrm{supp}\nu|=r} \widehat f_l(\nu) \sum_s \prod_kq_{\nu_k}(s/N)^{c_{k,l}}.$$

若对该式重新使用 mode 数量乘最大值，就会丢掉本篇获得的能量优势。本篇原本建议估计 multiplier 在每个 ANOVA level 上的 `L2` 质量；第 35 篇随后证明，未经重整化的该 `L2` 质量因端点点质量至少达到指数级，不能直接与 `E_r(l)` 配对。正确后续是先在物理空间移除端点／近端点贡献或对 rank 做 summation by parts，再研究 renormalized multiplier；conditioning 部分仍由 `Delta^2 T` 与 Bernstein kernel 控制。

## 6. 复现

```powershell
$env:PYTHONDONTWRITEBYTECODE='1'

python tools\shell_sort_hmg1_energy.py --h 4 --g 3 --cube-budget 1000
python tools\shell_sort_hmg1_energy.py --h 5 --g 2 --cube-budget 1000
```
