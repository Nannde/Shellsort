# 短第一链区域的排除与互质 gaps 全局 localization

第 53 篇在

$$\gcd(H,G)=1, \qquad n\ge C_0H$$

的正则区域中建立了 matching `Omega(n^(3/2))` 下界和临界尺度
localization。本篇处理其补集

$$H>\frac n{C_0}.$$

记

$$L=\left\lfloor\frac nH\right\rfloor.$$

此时 `1<=L<C_0`，所以第一次 `H`-sort 只在长度有统一上界的
chains 内排序。主要结论是：存在只依赖 `C_0` 的常数 `c_(C_0)>0`，
使得对全部

$$1<G<H<n, \qquad \gcd(H,G)=1, \qquad H>\frac n{C_0},$$

都有

$$\boxed{ M_2(n;H,G) \ge c_{C_0}\left(\frac{n^2}{G}-n\right), }$$

以及

$$\boxed{ M_3(n;H,G) \ge c_{C_0}n^{3/2}\sqrt G. }$$

因此

$$\boxed{ M_2(n;H,G)+M_3(n;H,G) \ge c_{C_0}n^{5/3}. }$$

这里第二趟下界中的 `-n` 不是技术噪声，而是不可删除的有限尺寸
边界项。当 `G` 接近 `n` 时，一个 `G`-chain 只有一至两个位置，全部
同 `G`-chain 位置对可能只有 `O(n-G)` 个。例如

$$H=n-1, \qquad G=n-2$$

时第二趟只有常数个候选位置对，因此不存在统一的
`M_2>=c_(C_0)n^2/G`。本篇保留正确边界项；在 `G<=n/2` 区域它自动
恢复所需的 `M_2>=c_(C_0)n^2/G`，而 `G>n/2` 区域由第三趟单独给出
更强的 `Omega(n^2)` 下界。

## 1. 短 chains 中任意两层仍有正 inversion 概率

使用独立连续键值

$$X_0,\ldots,X_{n-1} \stackrel{\mathrm{iid}}{\sim}U(0,1)$$

生成均匀随机排列。`H`-chains 的长度属于

$$\{L,L+1\} \subseteq\{1,\ldots,C_0\}.$$

若位置 `i,j` 属于不同 `H`-chains，则 `(XF_H)_i,(XF_H)_j` 是两份
独立 uniform samples 中的某两个 order statistics。这里不需要 bulk
CLT：样本长度有统一上界，任何层号组合都有统一正的逆序概率。

### 引理 1.1

若

$$1\le N_A,N_B\le C_0, \qquad 1\le q\le N_A, \qquad 1\le s\le N_B,$$

且 `A_(q),B_(s)` 来自两份独立的 `U(0,1)` samples，则

$$\boxed{ \Pr(A_{(q)}>B_{(s)})\ge4^{-2C_0}. }$$

### 证明

保留事件

$$A_1,\ldots,A_{N_A}>\frac34, \qquad B_1,\ldots,B_{N_B}<\frac14.$$

它蕴含每个 `A` order statistic 都大于每个 `B` order statistic，且其
概率为

$$4^{-(N_A+N_B)}\ge4^{-2C_0}.$$

证毕。

这个有限参数引理同时处理 `L,L+1`、任意层号和全部 floor/sawtooth
偏差；不需要先选出相同 chain length 的连续 residue 子区间。

## 2. 第二趟：正确的有限尺寸位置对计数

第 30、46、53 篇的精确位置对公式为

$$M_2(n;H,G) = \sum_{\substack{i<j\\ i\equiv j\pmod G\\ i\not\equiv j\pmod H}} \Pr\bigl((XF_H)_i>(XF_H)_j\bigr).$$

令

$$P_q(n) = \mathrm{card}\,\{0\le i<j<n:i\equiv j\pmod q\}.$$

若模 `q` 的 class sizes 为 `N_0,\ldots,N_(q-1)`，则 Cauchy--Schwarz
给出

$$P_q(n) =\frac12\left(\sum_aN_a^2-n\right) \ge \frac12\left(\frac{n^2}{q}-n\right).$$

也可以把同一个数写成

$$P_q(n) = \sum_{k\ge1}(n-kq)_+.$$

因为 `gcd(H,G)=1`，同时属于同一 `H`-chain 和同一 `G`-chain 等价于
位置差是 `HG` 的倍数。因此有效位置对恰有

$$P_G(n)-P_{HG}(n)$$

个。

若 `HG>=n`，第二项为零。若 `HG<n`，则由递减线性函数的积分上界，

$$P_{HG}(n) =\sum_{k\ge1}(n-kHG)_+ \le\frac{n^2}{2HG}.$$

另一方面，`HG<n` 蕴含 `G<n/H`。由于 `1<G<H` 强迫 `H>=3`，

$$\frac{n^2/(2HG)} {(n^2/G-n)/2} = \frac{n}{H(n-G)} < \frac1{H-1} \le\frac12.$$

所以两种情形统一给出

$$\boxed{ P_G(n)-P_{HG}(n) \ge \frac14\left(\frac{n^2}{G}-n\right). }$$

每个有效 pair 属于不同 `H`-chains，引理 1.1 因而给出

$$\boxed{ M_2(n;H,G) \ge \frac{4^{-2C_0}}4 \left(\frac{n^2}{G}-n\right). }$$

特别地，当 `G<=n/2` 时，

$$\boxed{ M_2(n;H,G) \ge c_{C_0}\frac{n^2}{G}. }$$

## 3. 短容量的 robust residue-energy 引理

第 52 篇证明了固定容量 `c` 的有限圆能量

$$\mathcal E_{G,c,t}(d) = \sum_{u\in\mathbb Z_G} p_{c,d,t}(u)\bigl(1-p_{c,d,t}(u)\bigr),$$

其中

$$p_{c,d,t}(u) = \Pr\bigl(u+\mathrm{Binomial}(c,t)\pmod G \in A_d\bigr), \qquad A_d=\{1,\ldots,d\}\pmod G.$$

它满足

$$\mathcal E_{G,c,t}(d) \ge c\min\{G,\sqrt c\}$$

于 central `t,d/G` 区域。但第 52 篇用来统一 `L,L+1` capacities 的
估计

$$|\mathcal E_{G,L+1,t}(d)-\mathcal E_{G,L,t}(d)|\le2$$

在 `L` 有界时不足以给出正下界：主能量本身也只有常数量级。短链
区域需要下面更适合的有限参数版本。

### 引理 3.1（混合短容量并删除一个坐标）

固定整数 `C_0>=2`。存在 `kappa_(C_0)>0`，使得对所有

$$G\ge2, \qquad 1\le c\le C_0-1,$$

所有

$$t\in\left[\frac14,\frac34\right], \qquad \frac dG\in\left[\frac14,\frac34\right],$$

任意 choices `epsilon_u in {0,1}` 以及任意被删除坐标 `u_0`，都有

$$\boxed{ \sum_{u\ne u_0} p_{c+\varepsilon_u,d,t}(u) \bigl(1-p_{c+\varepsilon_u,d,t}(u)\bigr) \ge\kappa_{C_0}. }$$

### 证明

循环 interval `A_d` 是非空真子集，所以恰有两个 oriented boundary
starts `u`，使 `u` 与 `u+1` 中恰有一个属于 `A_d`。固定其中任意一个
boundary start，并令 `C=c+epsilon_u`。事件

$$\mathrm{Binomial}(C,t)=0$$

和

$$\mathrm{Binomial}(C,t)=1$$

会把 `u+B_C` 放在 boundary 的相反两侧。二者概率分别为

$$(1-t)^C, \qquad Ct(1-t)^{C-1}.$$

由于 `1<=C<=C_0` 且 `t in [1/4,3/4]`，二者都至少为
`4^(-C_0)`。所以在每个 boundary start 上，命中与不命中概率都至少
为 `4^(-C_0)`，从而

$$p_{C,d,t}(u)(1-p_{C,d,t}(u)) \ge4^{-2C_0}.$$

两个 boundary starts 不同；删除任意一个坐标后至少还保留另一个。
因此可取 `kappa_(C_0)=4^(-2C_0)`。证毕。

引理的实质是：短 walk 只影响 interval 边界的有限邻域，但不能同时
抹掉圆周 interval 的两个边界。它不要求容量 pattern 在 residue
coordinate 中连续，也不要求先把 `L+1` chains 排成一个区间。

## 4. 真实 interval count 的 variance

写

$$H=mG+r, \qquad 1\le r<G.$$

互质假设给出 `gcd(r,G)=1`。在第 43、52 篇的 intrinsic coordinate
`x->r^(-1)x` 中，active set 是普通循环 interval，而一个容量为 `c`
的 chain 贡献概率 `p_(c,d,t)(u)`。

`H` 个 chain starts 中每个模 `G` residue 至少出现 `m` 次。因此可把
其中 `mG` 个 starts 分成 `m` 个完整 residue layers；每个 layer 在
每个 residue 上恰有一条 chain。真实 capacities 任意属于

$$\{L,L+1\}, \qquad 1\le L<C_0.$$

固定 reference chain、anchor `a`、central distance `d` 和
`t in [1/4,3/4]`。非参考 chain indicators 条件独立，所以 interval
count `Z` 的 variance 是逐 chain Bernoulli variances 之和。至多一个
完整 layer 因删除 reference chain 而缺一个坐标。对该 layer 使用
引理 3.1 的删除版，对其余 layers 使用同一引理的不删除版；未选 starts
只贡献非负项。于是

$$\mathrm{Var}Z \ge \kappa_{C_0}m.$$

因为 `G<H`，有 `m>=1` 且

$$\frac HG<m+1\le2m.$$

再用 `H>n/C_0`，得到

$$\boxed{ \mathrm{Var}Z \ge c_{C_0}\frac HG \ge c_{C_0}\frac nG. }$$

这也澄清了 normalization：`L` 是每条 `H`-chain 中的 key 数，不是
Bernoulli summands 总数。总共有 `H=Theta_(C_0)(n)` 条短 chains，
完整 residue layers 的数量是 `m=Theta(H/G)`，所以聚合 variance 是
`Theta_(C_0)(n/G)`，不是 `Theta(L)`。

## 5. 从 variance 到第三趟绝对偏差

第 52 篇的 Poisson-binomial 任意中心引理给出：若

$$\sigma^2=\mathrm{Var}Z,$$

则对每个实数中心 `a`，

$$\mathbb E|Z-a| \ge c\min\{\sigma,\sigma^2\}.$$

这里 `x=n/G>1` 且 `sigma^2>=c_(C_0)x`。若
`c_(C_0)x>=1`，使用 `c*sigma`；否则 `x` 留在一个只依赖 `C_0` 的
紧区间中，`c*sigma^2` 仍控制 `sqrt(x)`。所以

$$\boxed{ \mathbb E|Z-a| \ge c_{C_0}\sqrt{\frac nG}. }$$

该式对真实整数中心成立；无需控制 mean bias，也无需 residual 的符号。

## 6. Reference anchors 与 active distances

还需保证有固定正比例的 reference anchors 和 list distances 使用第 5 节
的下界。第 52 篇第 7 节的 anchor argument 不要求 `L` 很大，因而可
直接用于短链区域。

具体地，取一个固定低 anchor arc `A_0`。每个 `a in A_0` 有
`Theta(G)` 个 central active distances

$$\frac dG\in\left[\frac14,\frac34\right].$$

对 reference counter 写

$$B_{N_b-1} \stackrel d= B_{L-1}+\xi_b,$$

其中 `xi_b` 是零或 `Bernoulli(t)`。在
`t in [1/4,3/4]` 时，optional increment 以至少 `1/4` 的概率不移动。
从 starts 中取 `m` 个完整 residue layers，再与共同的
`B_(L-1)` walk 卷积，便得到逐 anchor 的正下密度。由于每条 chain
至少含一个 reference position，

$$\boxed{ \sum_{l=0}^{n-1}\pi_{l,t}(A_0) \ge c_{C_0}n, \qquad t\in\left[\frac14,\frac34\right]. }$$

这里使用了

$$mG\ge\frac H2, \qquad H>\frac n{C_0}.$$

因此 continuous independent identity

$$M_3(n;H,G) = \sum_{l=0}^{n-1}\int_0^1I_l(t)\,dt$$

中可以只保留：

- `t in [1/4,3/4]`；
- `a in A_0`；
- `Theta(G)` 个 central active distances。

每个保留 interval count 由第 5 节贡献
`c_(C_0)sqrt(n/G)`。故

$$\begin{aligned} M_3(n;H,G) &\ge c_{C_0} nG\sqrt{\frac nG}\\ &= \boxed{ c_{C_0}n^{3/2}\sqrt G. } \end{aligned}$$

## 7. 短链区域的 `Omega(n^(5/3))`

若 `G<=n/2`，第 2、6 节给出

$$M_2+M_3 \ge c_{C_0}\left( \frac{n^2}{G} +n^{3/2}\sqrt G \right).$$

令 `u=G/n^(1/3)`，右侧除以 `n^(5/3)` 后为

$$c_{C_0}\left(u^{-1}+u^{1/2}\right),$$

其在 `u>0` 上有严格正的下界。因此

$$M_2+M_3\ge c_{C_0}n^{5/3}.$$

若 `G>n/2`，第三趟单独给出

$$M_3 \ge c_{C_0}n^{3/2}\sqrt{n/2} \ge c_{C_0}n^2,$$

当然也强于 `c_(C_0)n^(5/3)`。两区合并得到

$$\boxed{ H>\frac n{C_0}, \quad \gcd(H,G)=1 \quad\Longrightarrow\quad C_\mathrm{cmp}(n;H,G) \ge c_{C_0}n^{5/3}. }$$

标准 insertion comparisons 至少包含全部 successful moves，所以从
`M_2+M_3` 到 `C_cmp` 不需要 comparisons--moves 上界。

## 8. 全部互质 gaps 的 matching order 与 localization

固定一个足够大的绝对 `C_0`，使第 52、53 篇在 `n>=C_0H` 区域
同时适用。任意互质 gap pair 恰落入以下至少一个区域：

1. `n>=C_0H`：第 53 篇给出
   `C_cmp>=c*n^(3/2)-O(n)`，并证明每个 `O(n^(3/2))` family 必须满足
   `H=Theta(sqrt(n)),G=Theta(n^(1/4))`；
2. `H>n/C_0`：本篇给出更强的
   `C_cmp>=c_(C_0)n^(5/3)`。

结合第 44 篇的显式互质构造上界，得到

$$\boxed{ \min_{\substack{1<G<H<n\\ \gcd(H,G)=1}} C_\mathrm{cmp}(n;H,G) = \Theta(n^{3/2}). }$$

此外，若一列互质 gaps 满足

$$C_\mathrm{cmp}(n;H_n,G_n)=O(n^{3/2}),$$

则它不可能无穷多次落入短链区域，否则本篇的 `n^(5/3)` 下界与该
上界矛盾。因此它最终进入第 53 篇的正则区域，进而

$$\boxed{ H_n=\Theta(\sqrt n), \qquad G_n=\Theta(n^{1/4}). }$$

这就是全部互质 gaps 的全局 localization。

## 9. 结论边界

本篇已经证明：

- 短 `H`-chains 下任意两层 order statistics 的统一正 inversion 概率；
- 正确带边界项的第二趟下界
  `M2>=c_(C0)(n^2/G-n)`；
- 混合 `L,L+1` 短容量且删除 reference coordinate 后仍保留常数的
  residue-energy 引理；
- 短链第三趟下界 `M3>=c_(C0)n^(3/2)sqrt(G)`；
- 短链区域的 `Omega(n^(5/3))` 排除；
- 全部互质 gaps 上的 matching `Theta(n^(3/2))` minimum order 和
  `O(n^(3/2))` families 的临界尺度 localization。

本篇没有证明：

- 非互质 gaps 的全局 lower envelope；
- `gcd(H,G)` 随 `n` 增长时的 cross-class 下界；
- 所有整数 gap pairs 上的全局 matching theorem；
- 整数 argmin consistency 或全局最优常数；
- residual 非正。

所以规范表述是：

> 在全部互质 gap pairs 中，三趟标准 insertion comparisons 的最小平均
> 成本阶为 `Theta(n^(3/2))`；任何达到 `O(n^(3/2))` 的互质 family 都
> 必须满足 `H=Theta(sqrt(n))`、`G=Theta(n^(1/4))`。

下一步才是非互质全局化：按 `gamma=gcd(H,G)` 分解，控制增长 gcd 的
cross-class contribution，并把 reduced coprime lower envelope 与第 51
篇的 fixed-gcd 临界严格比较衔接起来。

**后续状态：**第 55 篇已用统一 common-factor baseline 一次完成上述
非互质全局化，并证明全部整数 gaps 的 matching order、全局主常数、
eventual coprimality 和 argmin-set consistency。
