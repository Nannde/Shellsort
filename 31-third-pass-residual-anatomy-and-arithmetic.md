# 突破二十六：第三趟余项的证明解剖、符号证据与算术原型

第 30 篇把三趟标准 comparisons 接到 Yao／Janson–Knuth 的解析主项，但在候选尺度

$$h\asymp n^{7/15}, \qquad g\asymp n^{1/5}$$

上，第三趟误差 `O(g^3h^2)` 与总构造上界 `n^(23/15)` 同阶。因此当前解析 evaluator 只能证明存在 `O(n^(23/15))` 的构造族，不能可靠比较该尺度内不同的 `(h,g)`，更不能据此求连续最优常数。

本篇把真正的对象单独记为

$$\boxed{ \mathcal R(n;h,g) =M_3(n;h,g)-\psi(h,g)n, }$$

其中

$$M_3(n;h,g) =\mathbb E[\mathrm{inv}(XF_hF_g)], \qquad \gcd(h,g)=1.$$

本轮得到三类结果：完整定位 `O(g^3h^2)` 在 Janson–Knuth 证明中的每一个因子；把 Yao 的 `(3,2,1)` 精确公式改写成“常数第二项 + 周期项”的首个余项分解；并建立状态预算内的残差 oracle。有限数据支持 Janson–Knuth 已提出的符号猜想 `R<=0`，但尚不能决定候选渐近尺度上究竟是 `g^3h^2`、`g^3h^(3/2)`，还是带显式周期项的更细结构。

## 1. Janson–Knuth 的随机变量

固定被考察的元素位置 `l`，并条件化其值为 `X_l=t`。对第 `k` 条 `h`-链，令

$$Y_{kl}(t) =\mathrm{card}\,\{k'\equiv k\pmod h:k'\ne l,\;X_{k'}<t\}.$$

它是参数约为

$$m\approx\frac nh, \qquad p=t$$

的 binomial 随机变量。执行 `g`-sort 后，相应元素落入的 residue list 由

$$J_{kl}(t) =\left(k+hY_{kl}(t)\right)\bmod g$$

决定。

对一对最终 `g`-lists `j<j'`，令 `H_(j,j')` 是从 `j` 按步长 `h mod g` 走到 `j'` 时经过的 residues，并令

$$Q_l(t) =\sum_{k=0}^{h-1} \mathbf1[J_{kl}(t)\in H_{j,j'}] \mathbf1[k\ne l\bmod h].$$

元素 `X_l=t` 对 lists `j,j'` 之间 inversions 的条件期望可以写成

$$W_{jj'l}(t) =\Pr(J_{ll}(t)=j) \mathbb E \left| Q_l(t)-\left\lfloor\frac{hd}{g}\right\rfloor \right|,$$

其中 `d` 是从 `j` 到 `j'` 的模步长距离。

若所有 `J_(kl)(t)` 都是独立均匀的，则对全部 `j<j'`、`l` 求和恰好等于

$$\psi(h,g)n.$$

因此余项就是“真实 residue counters”与“独立均匀 counters”之间的可观测差异。

## 2. 模 `g` 近均匀性和边界层

Janson–Knuth Lemma 3 用离散 Fourier 变换证明：若 `Y~Bin(m,t)`，则

$$\left| \Pr(Y\bmod g=j)-\frac1g \right| \le\frac1g\phi_{g,m}(t),$$

其中可以取

$$\phi_{g,m}(t) =2\sum_{a=1}^{\infty} \exp\left( -\frac{8t(1-t)a^2m}{g^2} \right).$$

在 Shellsort 参数中 `m` 至少是 `n/(2h)`，从而得到共同 envelope `phi(t)`。Lemma 6 再证明

$$\boxed{ \int_0^1\phi(t)\,dt =O\left(\frac{g^2h}{n}\right). }$$

这个量有明确概率含义：要让 binomial residue modulo `g` 接近均匀，方差必须至少达到 `g^2`。在 `t=0,1` 附近，约有宽度

$$\frac{g^2h}{n}$$

的边界层尚未混合。因此这一因子不应自动视为纯证明浪费；边界层本身可能具有真实量级。

定义无量纲混合参数

$$\boxed{ \Lambda(n;h,g) =\frac{n}{hg^2}. }$$

则边界层宽度是 `Lambda^(-1)`。在 Janson–Knuth 候选尺度上，

$$\Lambda \asymp n^{1-7/15-2/5} =n^{2/15} \longrightarrow\infty.$$

所以候选渐近区间最终处于“模 `g` 已混合、端点层逐渐收缩”的 regime；小规模 oracle 若 `Lambda<=1`，不能直接代表这一极限。

## 3. `O(g^3h^2)` 的四因子分解

Janson–Knuth 通过 maximal coupling 构造独立均匀变量 `J*_(kl)(t)`，使

$$\Pr(J_{kl}(t)\ne J^*_{kl}(t)) \le\phi(t).$$

相应的 `Q*` 满足

$$|Q_l(t)-Q_l^*(t)| \le \sum_{k=0}^{h-1} \mathbf1[J_{kl}(t)\ne J^*_{kl}(t)].$$

然后利用绝对值函数的 `1`-Lipschitz 性，对固定 `j,j',l,t` 得到式 (6.2)：

$$\boxed{ |W_{jj'l}(t)-W^*_{jj'l}(t)| =O\left(\frac hg\right)\phi(t). }$$

最后的 Theorem 1 依次求和：

$$\underbrace{O(g^2)}_{j<j'\text{ 的 list pairs}} \cdot \underbrace{n}_{l\text{ 的数量}} \cdot \underbrace{O(h/g)}_{\text{逐 counter 绝对值放大}} \cdot \underbrace{O(g^2h/n)}_{\int\phi} =O(g^3h^2).$$

所以粗界并非来自 `psi` 的 normal approximation，而是在 `psi` 已经精确求出以后，由真实 counters 到均匀 counters 的 perturbation 产生。

## 4. 哪些因子可能真实，哪些最可疑

### 4.1 可能真实：模混合边界层

`g^2h/n` 是 binomial modulo `g` 的自然混合尺度。在端点层中，residue 分布确实可能高度非均匀，所以若要改进余项，不能只把 Fourier envelope 换一个更好常数。

### 4.2 可疑一：对 `h` 个 counter changes 的三角不等式

式 (6.1) 只使用

$$|Q-Q^*| \le\mathrm{card}\,\{k:J_k\ne J_k^*\},$$

完全忽略不同 counters 对 `Q` 的正负贡献可能抵消。若真实 fluctuation 只有平方根规模，这里正好可能从 `h` 降为 `sqrt(h)`。

### 4.3 可疑二：先逐 pair 取绝对值，再对 `g^2` 对 lists 求和

真正的余项是

$$\sum_{j<j'}(W_{jj'l}-W^*_{jj'l}),$$

但证明把它放大成

$$\sum_{j<j'}|W_{jj'l}-W^*_{jj'l}|.$$

不同 `(j,j')` 对共享同一组 counters，存在系统性守恒或反对称抵消的可能。

### 4.4 可疑三：Fourier 相位被取模

精确 residue 偏差为

$$\Pr(Y\bmod g=j)-\frac1g =\frac1g \sum_{a=1}^{g-1} \omega^{-aj} (1-t+t\omega^a)^m.$$

Lemma 3 只保留各 Fourier mode 的绝对值。若先对 `j,j'` 和 residue geometry 求和，再估计 modes，非零字符可能大量消失。要得到算术第二主项，最自然的切口就是保留这些相位，而不是继续优化 `phi(t)` 的绝对上界。

## 5. 经典文献已经提出的两个余项猜想

Janson–Knuth §10 已明确提出：

$$\boxed{ \mathcal R(n;h,g) =O(g^3h^{3/2}) \quad\text{可能成立。} }$$

这相当于比已证界节省一个 `sqrt(h)` 因子，与上一节对 counter fluctuations 的判断一致。在候选尺度上，

$$g^3h^{3/2} \asymp n^{3/5+7/10} =n^{13/10},$$

会成为严格低于 `n^(23/15)` 的余项。

他们还提出了更强的符号猜想：

$$\boxed{ M_3(n;h,g)\le\psi(h,g)n, \quad\text{即}\quad \mathcal R(n;h,g)\le0. }$$

他们给出的直觉是：真实 `h`-chains 具有最终容量平衡约束，而独立均匀 counter 模型没有；这种 balance 应倾向于减少最终 imbalance/inversions。这里还不能直接调用 convex order：在 Janson–Knuth 的条件 `X_l=t` 下，各 chain counters 实际上相互独立；只有进一步条件于 `X_l` 的离散 rank 时，才得到固定总量的 multivariate-hypergeometric law。相应 observable 是否具有所需的联合凸性、以及 conditioning 的比较方向，都需要另行证明。

因此，本项目的计算若支持这两条命题，应定位为对经典公开猜想的新验证和结构解释，不能把猜想本身宣称为本项目首次提出。

## 6. 第一个完全可解的余项：`(3,2,1)`

当

$$(h,g)=(3,2),$$

Yao 1980 Theorem 3 给出第三趟精确公式。此时

$$\psi(3,2)=\frac14.$$

写

$$n=3m+r, \qquad r\in\{0,1,2\},$$

则

$$M_3(n;3,2) =\frac n4-\frac18+\rho_r(m),$$

其中

$$\rho_0(m)=\frac1{8(2m+1)},$$

$$\rho_1(m)=-\frac1{8(2m+1)},$$

$$\rho_2(m)=\frac3{8(2m+3)}.$$

所以余项精确为

$$\boxed{ \mathcal R(n;3,2) =-\frac18+\rho_{n\bmod3}(\lfloor n/3\rfloor). }$$

特别地：

$$\mathcal R(n;3,2)<0 \quad(n\ge4),$$

并且

$$\boxed{ \mathcal R(n;3,2) \longrightarrow-\frac18. }$$

这已经给出所寻结构的第一个严格原型：

$$\boxed{ \text{连续主项 }\frac n4 +\text{常数边界项 }-\frac18 +\text{模 }3\text{ 周期修正 }O(1/n). }$$

该公式属于 Yao 的既有精确结果；本篇的新作用是把它识别成一般第三趟 residual decomposition 的模型案例，并与 `psi` 接口、符号猜想和周期项语言统一起来。

## 7. `psi(h,g)` 本身的显式 residue 分解

即使余项暂时攻不动，`psi` 中的算术依赖也可以先精确拆开。写

$$h=mg+r, \qquad 0\le r<g.$$

对 `d=1,...,g-1`，令

$$Z_d\sim\mathrm{Binomial} \left(h-1,\frac dg\right).$$

其均值为

$$\mu_d =md+\frac{(r-1)d}{g},$$

而 `psi` 使用的整数中心为

$$a_d =\left\lfloor\frac{hd}{g}\right\rfloor =md+\left\lfloor\frac{rd}{g}\right\rfloor.$$

定义中心偏移

$$\boxed{ \delta_{r,d} =a_d-\mu_d =\left\lfloor\frac{rd}{g}\right\rfloor -\frac{(r-1)d}{g}. }$$

则

$$\boxed{ \psi(h,g) =\frac12\sum_{d=1}^{g-1} \mathbb E \left| (Z_d-\mu_d)-\delta_{r,d} \right|. }$$

而且

$$-1<\delta_{r,d}<1.$$

特别地，当

$$h=mg+1$$

时，`r=1`，全部 `d` 都满足

$$\boxed{ \delta_{1,d}=0. }$$

于是

$$\boxed{ \psi(mg+1,g) =\frac12 \sum_{d=1}^{g-1} \mathbb E \left| \mathrm{Binomial}(mg,d/g)-md \right|. }$$

这里每个绝对偏差都以整数均值为中心；该均值也是 binomial 的一个 median。因此 `h=mg+1` 不仅自动互质，还消除了全部 deterministic centering bias。这给近 `+1` 构造一个比“方便保证 gcd=1”更深的概率解释。

若

$$h=mg-1,$$

则

$$\delta_{g-1,d}=\frac{2d}{g}-1,$$

呈现一个关于 `d<->g-d` 反对称的线性偏移。这为比较 `mg+1` 与 `mg-1` 提供了显式算术变量。

## 8. 状态预算内的精确 residual oracle

新增工具：

`tools/shell_sort_three_pass_residual.py`。

它只处理互质 `(h,g)`，并计算

$$\mathcal R(n;h,g) =M_3^{\mathrm{DP}}(n;h,g)-\psi(h,g)n$$

的精确有理值。每个实例都记录：

- `h mod g`、`n mod h`、`h/g`；
- `h/g` 的 continued fraction；
- `mg+1`、`mg-1` 或其他 family；
- 混合参数 `Lambda=n/(hg^2)`；
- `R/(g^3h^2)` 与 `R/(g^3h^(3/2))`；
- count-vector 状态数和路径数。

完整扫描

$$6\le n\le14, \qquad N_{\mathrm{state}}\le20000$$

实际上没有跳过任何互质 pair，共得到 187 个实例：

$$\boxed{ 187\text{ 个 residual 全部严格为负。} }$$

按 family 分类：

| family | 实例数 | 正 residual 数 | `R/(g^3h^2)` 范围 |
| --- | ---: | ---: | ---: |
| `mg+1` | 76 | 0 | `[-0.0018261,-0.0001685]` |
| `mg-1` | 37 | 0 | `[-0.0018820,-0.0004335]` |
| 同时为 `+1/-1`（主要是 `g=2`） | 34 | 0 | `[-0.0020833,-0.0009921]` |
| 其他 residues | 40 | 0 | `[-0.0011755,-0.0002057]` |

一个额外的预算受限诊断把范围推进到 `n<=16`，共 263 个已计算互质实例，也没有出现正 residual。它不是完整渐近验证，不应与上面的完整 `n<=14` 表混写。

程序还把 `(3,2,1)` 的 DP residual 与 Yao Theorem 3 逐项核验到 `n=30`，全部相等。

## 9. 为什么当前有限证据不能判定候选尺度

上述符号证据很强，但尺度证据仍弱。完整 `n<=14` 数据中的混合参数大多满足

$$\Lambda=\frac{n}{hg^2}\lesssim1,$$

例如 `(n,h,g)=(14,13,12)` 时只有

$$\Lambda\approx0.00748.$$

这意味着小规模实例仍深处“边界层占主导、模 `g` 尚未混合”的区域。Janson–Knuth 候选尺度则要求

$$\Lambda\asymp n^{2/15}\to\infty.$$

因此当前数据可以支持：

- residual 的符号可能总为非正；
- `mg+/-1` family 存在清晰 residue 差异；
- 已证 `g^3h^2` 界在小实例上非常宽松。

但它不能支持：

- `R=o(g^3h^2)` 在候选共同增长尺度上已经得到验证；
- `R=Theta(g^3h^(3/2))`；
- 某个从小 `n` 拟合的幂次就是渐近幂次；
- 当前 normalized ratios 可以外推到 `n^(7/15),n^(1/5)` 窗口。

## 10. 更合适的余项分解目标

证明结构提示不应只寻找一个更小的黑箱 `O`，而应尝试

$$\boxed{ \mathcal R(n;h,g) =\Phi_{\mathrm{per}}(n;h,g) +\Phi_{\mathrm{bdry}}(n;h,g) +\Phi_{\mathrm{corr}}(n;h,g). }$$

这一行在本篇中只是研究纲领，不是已经建立的数学恒等式。此时三项尚无规范定义，也没有证明它们可以彼此分离；尤其不能把后面的量级或符号直觉当作三项各自满足的定理。

三个候选部分分别是：

1. `Phi_per`：由 `h mod g`、`n mod h`、floor functions 和非零 Fourier characters 产生的周期算术项；
2. `Phi_bdry`：来自 `t=0,1` 附近、宽度约 `g^2h/n` 的模混合边界层；
3. `Phi_corr`：真实 balanced chain occupancies 相对于独立均匀 counters 的相关性／条件化修正。

`(3,2,1)` 只严格给出 residual 本身的等式

$$\mathcal R(n;3,2) =-\frac18+\rho_{n\bmod3};$$

它提示“常数边界项 + 周期项”的语言，但在建立有限 counter 恒等式以前，不能据此把两项规范地命名为 `Phi_bdry` 与 `Phi_per`。更一般参数中，不同机制也可能不可分地混合。

## 11. 几种可并行使用的语言

### 格路径／流量不平衡

`Q_l-floor(hd/g)` 是 residue counters 穿过模 `g` 弧段时的流量偏差。若采用“条件于 `X_l` 的离散 rank”表示，真实过程具有固定总量约束，可以与 free occupancy 及 conditioned bridge 比较；若采用 Janson–Knuth 的连续 `X_l=t` 表示，counters 则是独立 binomials。两种语言等价，但 conditioning 不是后者中额外存在的依赖结构。

### 离散 discrepancy

集合

$$\{hd/g\}, \qquad d=1,\ldots,g-1$$

以及步长 `h mod g` 生成的 residue 顺序决定 list-pair geometry。保留 Fourier 相位后，可能出现类似 Dedekind sums、sawtooth sums 或 continued-fraction 控制的 discrepancy 项。

### 非交换投影误差

`F_h` 与 `F_g` 是幂等 retractions，但通常不交换。`R` 不是简单的算子交换子，因为 `psi n` 是一个均匀化 counter model；不过可以把它理解为真实非交换投影路径与“均匀化后的平均投影”之间的 observable defect。crossing energy 和 cross-gap response matrix 可用于寻找可加的交换能量。

### Tropical 下包络

若最终得到带 residue-dependent `Phi` 的候选成本，则不同 `(h,g)` 给出带周期扰动的曲面。全局最优 pair 是这些曲面的 tropical lower envelope；相区边界可能同时包含连续权重超平面与算术跳变。

### 主动信息获取

选择下一 gap `g` 可以看成主动细分 `h`-sorted 概率状态。一个 gap 的价值不仅是立即删除多少 inversions，还包括它把哪些 counter profiles 分开、使最终 `F_1` 成本下降多少。这与成本 Myhill–Nerode 可观测量的实验设计解释一致。

## 12. 下一步证明路线

按当前证据，最优先的解析路线是：

1. 不再对 Fourier modes 逐项取绝对值，先完成 `j,j'` 求和，寻找非零 characters 的精确消失；
2. 先严格写出条件于离散 rank 的 multivariate-hypergeometric law，证明它等于独立 binomials 在固定总量上的条件分布；只有再证明 inversion observable 的联合凸性和正确的比较方向后，才尝试用 convex order 研究 `R<=0`；
3. 对 `h=mg+1` 使用 `delta_(1,d)=0` 的完全中心化，先求一个统一 residual bound；
4. 对 `h=mg-1` 保留反对称偏移 `2d/g-1`，检查 `d<->g-d` 抵消是否产生显式周期项；
5. 将 `t` 积分分成 bulk 与两个 boundary layers，在 bulk 中使用带相位的谱隙，在边界层中做 Poisson／局部极限定理展开；
6. 若无法改进上界，则反向构造让多个 Fourier modes 同相、且 list-pair contributions 同号的参数族，尝试证明 `Omega(g^3h^2)`。

在得到

$$M_3(n;h,g) =\psi(h,g)n +\Phi(n;h,g) +o(n^{23/15})$$

或证明现有误差阶真实之前，不继续讨论三趟连续最优常数和全局 argmin。

## 13. 复现

完整 `n<=14` 状态预算扫描：

```powershell
$env:PYTHONDONTWRITEBYTECODE='1'

python tools\shell_sort_three_pass_residual.py `
    --minimum-n 6 `
    --maximum-n 14 `
    --state-budget 20000
```

只看近整除 families，并同时核验 Yao `(3,2,1)` 精确余项：

```powershell
python tools\shell_sort_three_pass_residual.py `
    --minimum-n 6 `
    --maximum-n 14 `
    --state-budget 20000 `
    --near-only `
    --verify-h3-g2-through 30
```
