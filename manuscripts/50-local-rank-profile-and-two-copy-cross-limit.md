# 局部 rank profile 与两副本 cross 极限

第 49 篇把固定 gcd 问题缩减为 reduced output 的两副本 rank-displacement functional。本篇完成这个期望成本所需的最弱局部极限，并修正一个不必要的强目标：**无需证明随机经验测度收敛到确定测度。**实际 cross expectation 只需要 annealed 的位置—displacement 一点边缘律；两个不同 gcd classes 的 reduced outputs 独立，所以两副本配对自动使用这两个 annealed marginals 的乘积。

最终得到显式一维 functional，并完成 `gamma=2,3` 的数值优化。

## 1. Local rank profile

令 reduced input 长度为 `N`，前两趟输出为

$$Y=XF_hF_g.$$

记 `R_j(Y)` 为 `Y_j` 在该 reduced class 内的零基 value rank，并定义

$$U_{N,j} =\frac{R_j(Y)-j}{\sqrt N}.$$

随机经验测度是

$$\mu_N =\frac1N\sum_{j=0}^{N-1} \delta_{(j/N,U_{N,j})}.$$

本篇证明其 annealed 版本

$$\boxed{ \bar\mu_N:=\mathbb E\mu_N \Longrightarrow dx\,\mu_x(du), }$$

并证明一阶乃至任意固定阶矩的一致可积性。这里不声称随机 `mu_N` 本身依概率收敛到确定测度；第 8 节的单输出诊断显示其局部二阶矩仍有显著 sample-to-sample fluctuation。这个 quenched 问题比计算期望 cross inversions 所需的对象更强。

## 2. 精确 signed counter 恒等式

使用独立连续键值生成随机排列。固定 tagged element `l`，条件于

$$X_l=t.$$

令

$$b=l\bmod h, \qquad r=h\bmod g, \qquad u=r^{-1}\pmod g.$$

第 `k` 条 `h`-chain 中小于 tagged value 的元素数为 `B_(k,l)`；不同 chains 的 counters 条件独立。tagged element 经 `h`-sort 后所属的 `g`-chain residue 是

$$a=b+rB_{b,l}\pmod g.$$

第 `k` 条 chain 中较小元素在 `h`-sort 后位于

$$k+hq, \qquad 0\le q<B_{k,l}.$$

它属于 `g`-chain `a` 当且仅当

$$q\equiv\rho_{a,k}:=u(a-k)\pmod g.$$

定义

$$Q_{k,a} =\mathrm{card}\,\{0\le q<B_{k,l}:q\equiv\rho_{a,k}\pmod g\}.$$

tagged element 的全局 rank 和最终位置分别为

$$S_l=\sum_kB_{k,l}, \qquad P_l=a+g\sum_kQ_{k,a}.$$

因此有精确 signed identity

$$\boxed{ S_l-P_l =-a+\sum_k \left(B_{k,l}-gQ_{k,a}\right). }$$

若写

$$s_k=B_{k,l}\bmod g,$$

则

$$\boxed{ B_{k,l}-gQ_{k,a} =s_k-g\mathbf1\{\rho_{a,k}<s_k\}. }$$

这就是所需 signed sawtooth counter。它与第 45 篇 interval-count observable 使用同一组 wrapped-binomial residues，但不再取绝对值。

## 3. 完整 residue blocks 的 drift cancellation

定义

$$\phi_\rho(s) =s-g\mathbf1\{\rho<s\}, \qquad 0\le\rho,s<g.$$

对每个固定 `s`，有逐有限参数恒等式

$$\boxed{ \sum_{\rho=0}^{g-1}\phi_\rho(s)=0. }$$

所以每个包含全部 chain-start residues 的 block 没有 deterministic sawtooth drift。一般写

$$h=mg+r.$$

前 `mg` 条 chains 构成 `m` 个完整 blocks；剩余 `r` 条 chains 才可能留下 `sqrt(N)` 级 phase drift。两种 chain capacities `L,L+1` 的不完整容量 block 只产生 `O(g)` signed mean，除以 `sqrt(N)` 后消失。

把最后 `r` 个 chain starts 在 intrinsic coordinate `x->r^(-1)x` 下嵌入圆周。再取子列使 `r/g->rho`；其 cell indicators 可弱星收敛到

$$0\le e(z)\le1, \qquad \int_0^1e(z)\,dz=\rho.$$

令 `K_s` 为圆周 heat kernel，并允许 wrapped-binomial 公共 phase `vartheta`。定义 sawtooth mean kernel

$$m_{s,\vartheta}(q) =\int_0^1 \left(w-\mathbf1\{q<w\}\right) K_s(w-\vartheta)\,dw.$$

它满足

$$\boxed{ \int_0^1m_{s,\vartheta}(q)\,dq=0. }$$

以下所有含 `e` 的极限陈述均沿这样选定的 weak-star 子列理解。若

$$\frac h{\sqrt N}\to c, \qquad \frac g{N^{1/4}}\to d, \qquad \lambda=\frac1{cd^2},$$

则不完整 chain-start block 的 subsequential drift 是

$$\boxed{ \Delta_{x,e}(\alpha) =d^2 \int_0^1 m_{\lambda x(1-x),\vartheta}(\alpha-z)e(z)\,dz. }$$

公共 phase 只平移 `alpha`，在 `alpha` 均匀化后不改变 drift mixture。

特别地：

- `h=mg+1` 时 `e=0`，故 `Delta=0`；
- `h=mg-1` 等价于 extra-start density `e=1` 去掉一个可忽略 cell，而 `m` 的圆周均值为零，故同样 `Delta=0`。

一般 residue 可以有非零 phase drift，但它不会改变下一节的 Gaussian fluctuation variance。

## 4. Signed fluctuation variance

令 `S,S'` 是两个独立同分布的模 `g` counters，并写

$$\delta_g(S,S') =\frac{|S-S'|}{g}\in[0,1].$$

直接对 threshold `rho` 求和得到

$$\boxed{ \frac1g\sum_{\rho=0}^{g-1} \left( \phi_\rho(S)-\phi_\rho(S') \right)^2 =g^2\delta_g(S,S') \left(1-\delta_g(S,S')\right). }$$

利用

$$\mathrm{Var}Z =\frac12\mathbb E(Z-Z')^2,$$

每个完整 residue block 的平均 variance 因而只依赖两个 wrapped counters 的圆周距离。若

$$s=\lambda x(1-x),$$

则 counter difference 收敛到时间 `2s` 的 wrapped Gaussian，得到

$$\boxed{ w_s =\frac12\mathbb E[\delta(1-\delta)] =\frac1{12} -\frac1{2\pi^2} \sum_{\nu=1}^\infty \frac{e^{-4\pi^2s\nu^2}}{\nu^2}. }$$

这里使用了

$$x(1-x) =\frac16-\frac1{\pi^2} \sum_{\nu=1}^\infty \frac{\cos(2\pi\nu x)}{\nu^2}.$$

共有 `h/g+o(h/g)` 个完整 blocks，而每个 block 的 variance 为 `g^3w_s+o(g^3)`。所以

$$\boxed{ \sigma_{c,d}^2(x) :=\lim \frac1N \mathrm{Var}(S_l-P_l\mid X_l=x) =cd^2w_{\lambda x(1-x)} =\frac1\lambda w_{\lambda x(1-x)}. }$$

单个 sawtooth summand 的绝对值不超过 `g`，而

$$\frac g{\sqrt N}\to0.$$

因此 bounded triangular-array Lindeberg theorem 给出：条件于宏观 value `x` 和 anchor phase `alpha`，

$$\boxed{ \frac{S_l-P_l}{\sqrt N} \Longrightarrow N\left( \Delta_{x,e}(\alpha), \sigma_{c,d}^2(x) \right). }$$

## 5. Annealed profile 与统一可积性

元素 `l` 到最终位置 `P_l` 的映射是一个 permutation，所以对任意 test function `f`，

$$\frac1N\sum_j f\left(\frac jN,U_{N,j}\right) =\frac1N\sum_l f\left( \frac{P_l}N, \frac{S_l-P_l}{\sqrt N} \right).$$

条件于 `X_l=x`，有

$$\frac{S_l}{N}\to x, \qquad \frac{S_l-P_l}{N}\to0$$

于概率意义成立，故 `P_l/N->x`。tagged key 值本身均匀于 `[0,1]`，reference anchor phase 在对 `l` 平均后均匀。因此第 4 节沿选定的 arithmetic weak-star 子列推出

$$\boxed{ \bar\mu_N \Longrightarrow dx\,\mu_{x,e}(du), }$$

其中

$$\boxed{ \mu_{x,e} =\int_0^1 N\left( \Delta_{x,e}(\alpha), \sigma_{c,d}^2(x) \right)d\alpha. }$$

对 signed counter sum 条件使用 Bernstein inequality。完整 blocks 的总 variance proxy 是 `O(hg^2)=O(N)`，不完整 block drift 是 `O(sqrt(N))`，所以存在只依赖 compact `(c,d)` 区间的常数 `A,B>0`，使

$$\Pr\left( |S_l-P_l|>z\sqrt N \right) \le Ae^{-Bz^2}$$

在 Gaussian range 内一致成立，超出后由 bounded-summand Bernstein 尾继续控制。因此对每个固定 `p<infinity`，

$$\boxed{ \sup_N \frac1N\sum_j \mathbb E|U_{N,j}|^p <\infty. }$$

这给出计算绝对值 cross functional 所需的一致可积性。

## 6. 两副本 cross functional

两个不同模 `gamma` classes 的 reduced relative orders 独立。取

$$U_x,V_x \stackrel{\mathrm{iid}}{\sim}\mu_{x,e}.$$

两类获得的全局 value sets 是均匀随机划分。对物理 separation `z*sqrt(N)` 使用 finite-population order-statistic CLT，额外的 value-allocation bridge 为

$$\sqrt{2x(1-x)}Z, \qquad Z\sim N(0,1),$$

并与两个 reduced relative orders 独立。第 49 篇的 separation 求和及本篇的一致可积性对每个 arithmetic subsequence 严格给出

$$\boxed{ \mathcal B_{c,d,e} =\int_0^1 \iint \mathbb E_Z \left| u-v+\sqrt{2x(1-x)}Z \right| \mu_{x,e}(du)\mu_{x,e}(dv)\,dx. }$$

条件于 phases `alpha,beta`，括号内是均值

$$\Delta_{x,e}(\alpha)-\Delta_{x,e}(\beta)$$

和 variance

$$2\sigma_{c,d}^2(x)+2x(1-x)$$

的 Gaussian absolute moment，因此可以用标准 `E|N(mu,sigma^2)|` 闭式作低维数值积分。

## 7. Zero-drift residues 最小化 cross functional

对固定 `x`，函数

$$a\longmapsto \mathbb E|a+\tau Z|$$

是偶、凸函数，并在 `a=0` 处达到最小值。因此

$$\boxed{ \mathcal B_{c,d,e} \ge \mathcal B_{c,d,0}. }$$

`h=mg±1` 的 zero-drift families 达到等号。可能还有其他 weak-star imbalance densities 使 convolution drift 消失；本篇不作唯一等号分类。

在 zero-drift 情形，`U_x,V_x` 是独立中心 Gaussian，故两副本 functional 化为一维积分：

$$\boxed{ \mathcal B_0(\lambda) =\frac2{\sqrt\pi} \int_0^1 \sqrt{ x(1-x) +\frac1\lambda w_{\lambda x(1-x)} }\,dx. }$$

它只依赖 mixing 参数 `lambda=1/(cd^2)`。完全类内有序极限对应 `w=0`，恢复

$$\mathcal B_\mathrm{sorted} =\frac{\sqrt\pi}{4}.$$

对每个有限 `lambda`，`w_(lambda*x*(1-x))>0` 在几乎处处成立，因此

$$\mathcal B_0(\lambda)>\frac{\sqrt\pi}{4}.$$

## 8. `gamma=2,3` 的完整临界优化

第 49 篇的实际参数与 reduced 参数满足

$$C=\sqrt\gamma\,c, \qquad D=\gamma^{3/4}d.$$

第 48 篇说明前三趟中的 coprime reduced functional 只依赖 `(c,d)`；第 7 节说明 zero-drift residues 最小化新增 cross 项。因此固定 gcd 的最优临界 functional 严格降为

$$\boxed{ \mathcal G_\gamma(\lambda) =\frac1{\sqrt\gamma} \left[ \mathcal G(\lambda) +\frac{\gamma-1}{2} \mathcal B_0(\lambda) \right]. }$$

对固定 `lambda`，cross 项与 `c` 无关，所以第 47 篇的解析最优值保持不变：

$$c_*(\lambda) =\frac{\sqrt2}{\pi^{1/4}\lambda^{1/4}}, \qquad d_*(\lambda) =\frac{\pi^{1/8}}{2^{1/4}\lambda^{3/8}}.$$

数值优化结果为：

| `gamma` | `lambda_*` | reduced `c_*` | reduced `d_*` | actual `C_*` | actual `D_*` | minimum constant |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 0.47243748 | 1.28127232 | 1.28530769 | 1.28127232 | 1.28530769 | 0.60826996 |
| 2 | 1.00857236 | 1.05998755 | 0.96715501 | 1.49904877 | 1.62655436 | 0.63632263 |
| 3 | 1.46623990 | 0.96533104 | 0.84054186 | 1.67200241 | 1.91602111 | 0.67366515 |

因此在当前数值精度下，

$$\boxed{ \mathcal C_{3,2}^* \approx0.63632263 > 0.60826996, }$$

$$\boxed{ \mathcal C_{3,3}^* \approx0.67366515 > 0.60826996. }$$

结合第 49 篇对 `gamma>=4` 的解析排除，互质 family 在所有固定 gcd 临界 families 中数值最优。

### 数值边界

`tools/shell_sort_two_copy_cross_optimize.py` 使用与第 47 篇相同的 Gauss--Legendre/Fourier evaluator。若 rank-variance Fourier series 截断在 `K`，则

$$\boxed{ 0\le \mathcal B_{0,K}(\lambda)-\mathcal B_0(\lambda) \le \frac1{2\pi^3\lambda^{3/2}K^2}. }$$

在搜索区间 `lambda>=0.01`、`K=1200` 上，该界不超过 `1.12*10^(-5)`；在 `gamma=2,3` 的最优点附近约为 `10^(-8)`。80/200、160/500、320/1200 三组分辨率的最优常数分别稳定到：

$$\begin{array}{c|ccc} &80/200&160/500&320/1200\\ \hline \gamma=2&0.63632463&0.63632293&0.63632263\\ \gamma=3&0.67366733&0.67366548&0.67366515 \end{array}$$

这些是 Fourier-tail-controlled、resolution-stable 数值定位，尚不是 interval-arithmetic 全局最小值证书；解析上已经证明的是 functional 公式和 zero-drift 最小化。

## 9. 可复现工具

新增两个工具：

- `tools/shell_sort_two_copy_cross_optimize.py`：计算 `B_0(lambda)` 并优化固定 gcd functional；
- `tools/shell_sort_local_rank_profile.py`：逐 tagged element 精确核验 signed identity，并用随机 permutations 核验 profile 的均值、variance 和单输出波动。

signed identity 已在 `4<=N<=7` 的全部相关 permutations 与 coprime `(h,g)` 上完成 34,104 个实例、234,576 个 tagged-element checks，零失败。

在 `N=10000,h=131,g=13`、120 个随机 permutations 上：

- 十个 position bins 的 pooled means 均接近 `0`；
- bulk pooled variance 与 `sigma_(c,d)^2(x)` 的 Fourier 预测一致；
- 单输出中央区间二阶矩的均值约 `0.1763`，标准差约 `0.0696`。

最后一项说明不能把 annealed profile 的证明自动升级为 deterministic quenched empirical-measure convergence。

复现：

```powershell
python -B tools\shell_sort_two_copy_cross_optimize.py `
    --quadrature-points 320 `
    --fourier-terms 1200 `
    --gcd-values 1,2,3

python -B tools\shell_sort_local_rank_profile.py `
    --length 10000 `
    --first-gap 131 `
    --second-gap 13 `
    --repetitions 120

python -B tools\shell_sort_local_rank_profile.py `
    --length 1000 `
    --first-gap 41 `
    --second-gap 10 `
    --repetitions 1 `
    --verify-through-length 7
```

## 10. 结论边界

已经证明：

- signed rank-counter 的有限精确恒等式；
- 带 arithmetic imbalance phase 的 annealed local profile；
- 所有固定阶矩的一致可积性；
- 每个 arithmetic subsequence 的两副本 expected cross 表示，以及统一的 zero-drift lower functional；
- zero-drift `h=mg±1` families 最小化该 cross functional；
- `gamma=2,3` 的完整一维临界优化公式。

数值上已经得到：

- `gamma=2` 最小常数约 `0.63632263`；
- `gamma=3` 最小常数约 `0.67366515`；
- 二者均高于互质值约 `0.60826996`。

仍未证明：

- 随机 `mu_N` 依概率收敛到确定经验测度；该强结论并非 cross 期望所需，且有限诊断不支持直接作此断言；
- 上述数值优化的 interval-arithmetic 全局证书；
- 非固定 gcd 或临界窗口之外的全局 localization；
- 整数 argmin consistency。

因此固定 gcd 临界分析已经在解析 functional 层面完成；下一步才可以回到临界窗口之外的 localization，同时把 `gamma=2,3` 数值比较升级为严格区间认证。

**后续状态：**第 51 篇已使用 FLINT/Arb outward-rounded balls 完成该认证，严格证明 `inf G_2>0.63`、`inf G_3>0.66`，同时在 `lambda=189/400` 证明互质构造小于 `0.61`。因此本篇“数值上更差”的结论现已升级为全部固定 gcd 临界 families 中互质严格最优的机器辅助定理。

**进一步状态：**第 55 篇结合全尺度 gcd baseline 与 localization，把该临界严格比较升级为全部整数 exact minimizers 的 eventual coprimality 和全局主常数极限。
