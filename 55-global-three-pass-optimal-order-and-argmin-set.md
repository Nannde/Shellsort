# 三趟全局最优阶、主常数与 argmin 集合一致性

第 54 篇已经封口全部互质 gap pairs 的 matching order 和临界尺度
localization。本篇补上一个全尺度 common-factor baseline，把非互质
gaps、增长 gcd、全局主常数和整数 exact minimizers 一次合并。

记

$$C_n^* = \min_{1<G<H<n}C_\mathrm{cmp}(n;H,G),$$

其中 `C_cmp` 是三趟 word `(H,G,1)` 在均匀随机排列上的标准 insertion
元素 comparisons 期望。定义第 47 篇的一维临界 functional

$$\mathcal G_1(\lambda) = \frac{(\pi\lambda)^{1/4}}{2\sqrt2} +\frac{\mathfrak F(\lambda)}{\sqrt\lambda},$$

及

$$\boxed{ \mathcal C_{3,*} = \min_{\lambda>0}\mathcal G_1(\lambda). }$$

本篇证明：

$$\boxed{ C_n^*=\Theta(n^{3/2}), }$$

$$\boxed{ C_\mathrm{cmp}(n;H_n,G_n)=O(n^{3/2}) \Longrightarrow H_n=\Theta(\sqrt n), \quad G_n=\Theta(n^{1/4}), \quad \gcd(H_n,G_n)=O(1), }$$

$$\boxed{ \frac{C_n^*}{n^{3/2}} \longrightarrow \mathcal C_{3,*}, }$$

并且 exact minimizers 到连续 argmin 集合的距离趋于零。第 47 篇的
数值定位为

$$\mathcal C_{3,*}\approx0.6082699596,$$

但这个十位小数仍是 Fourier-tail-controlled 数值定位，不是逐位 Arb
证书；本篇的极限定理以解析定义 `min G_1` 为准。

## 1. 模 common factor 的有限分解

令

$$\gamma=\gcd(H,G), \qquad H=\gamma h, \qquad G=\gamma g, \qquad \gcd(h,g)=1.$$

前两趟只在模 `gamma` 的位置类

$$P_a=\{j:0\le j<n,\;j\equiv a\pmod\gamma\}$$

内部移动元素。令 `Y=XF_HF_G`。第三趟 moves 是 `inv(Y)`，并精确分成

$$M_3 = M_\mathrm{within}^{(\gamma)} +M_\mathrm{cross}^{(\gamma)}.$$

把每个 `P_a` 内部完全升序排列、但保持各类的物理位置不变，所得变换
记为 `S_gamma`。第 49 篇的逐输入交换定理给出

$$I_\mathrm{cross}(Y) \ge I_\mathrm{cross}(S_\gamma Y).$$

定义完全类内排序后的 expected cross baseline

$$B_\gamma(n) = \mathbb E I_\mathrm{cross}(S_\gamma Y).$$

各类获得的 value sets 是均匀随机划分，且不受类内前两趟排列方式
影响，因此

$$\boxed{ M_\mathrm{cross}^{(\gamma)}(n;H,G) \ge B_\gamma(n). }$$

下面把第 49 篇固定 `gamma` 的渐近式升级为同时统一于 `n,gamma` 的
有限下界。

## 2. 两条相邻高度有序链的统一下界

固定两个 residue classes。它们在物理位置中的 labels 交替出现；把两类
各自升序后，cross inversions 等于：均匀随机 value-order label word 与
该固定 alternating word 之间的 binary Kendall distance。

### 引理 2.1

令 `D_(a,b)` 是长度分别为 `a,b`、`|a-b|<=1` 的两条有序链的上述
expected distance。存在绝对常数 `c_0>0`，使

$$\boxed{ D_{a,b} \ge c_0\min(a,b)^{3/2} }$$

对全部 `a,b>=1` 成立。

### 证明

当 `a=b=L` 时，Hunt--Knuth 精确式为

$$\boxed{ D_L = \frac{L2^{2L-2}}{\binom{2L}{L}}. }$$

由 Wallis／central-binomial bound

$$\binom{2L}{L} \le \frac{4^L}{\sqrt{\pi L}}$$

立即得到

$$D_L\ge\frac{\sqrt\pi}{4}L^{3/2}.$$

再设两类长度为 `L,L+1`。固定 physical label word 是长度 `2L` 的
alternating word 后接较长类的一个额外 label。均匀随机 value-order
word 的最后一个 label 属于较长类的概率为

$$\frac{L+1}{2L+1}>\frac12.$$

条件于此事件，删除两边最后的较长类 label 后，随机前缀在所有含
`L` 个两类 labels 的 words 上均匀，而固定前缀正是等高 alternating
word。删除共同末位不改变前缀的 Kendall distance，所以

$$D_{L,L+1} \ge \frac{L+1}{2L+1}D_L \ge \frac12D_L.$$

交换两类 labels 得到 `D_(L+1,L)` 的同一结论。证毕。

这个引理同时处理 `n/gamma` 非整数以及 `gamma=2` 时两类高度恰好
不同的情形，不需要把小 gcd 排除为有限例外。

## 3. Uniform common-factor baseline

### 定理 3.1

存在绝对常数 `c>0`，使对所有

$$n\ge3, \qquad 2\le\gamma\le n,$$

都有

$$\boxed{ B_\gamma(n) \ge c,n^{3/2} \frac{\gamma-1}{\sqrt\gamma}. }$$

### 3.1 `gamma<=n/2`

每个非空 residue class 的长度属于

$$\{L,L+1\}, \qquad L=\left\lfloor\frac n\gamma\right\rfloor \ge2.$$

任意 class pair 都由引理 2.1 贡献至少 `c*L^(3/2)`，共有
`binom(gamma,2)` 个 pairs。因此

$$\begin{aligned} B_\gamma(n) &\ge c\binom\gamma2L^{3/2}\\ &\ge c\gamma(\gamma-1) \left(\frac n{2\gamma}\right)^{3/2}\\ &= c n^{3/2} \frac{\gamma-1}{\sqrt\gamma}. \end{aligned}$$

### 3.2 `gamma>n/2`

此时每个非空 class 的长度为 `1` 或 `2`。两种长度中至少一种出现
`ceil(gamma/2)` 次。除去 `n,gamma` 的有限小边界后，可只保留该组
中的 class pairs；每对由引理 2.1 贡献一个绝对正常数，所以

$$B_\gamma(n) \ge c\gamma^2 \ge c n^2.$$

有限小边界中每个 `B_gamma(n)>0`，缩小绝对常数即可统一吸收。又因

$$n^{3/2}\frac{\gamma-1}{\sqrt\gamma} \le n^{3/2}\sqrt\gamma \le n^2,$$

定理在该区域同样成立。证毕。

对合法 gaps 其实总有 `H=gamma*h`、`h>=2`，故
`gamma<H<n` 并自动有 `gamma<n/2`；保留第 3.2 节是为了使 baseline
本身成为对任意 residue partition 都成立的独立有限定理。

## 4. 全部整数 gaps 的 matching `Theta(n^(3/2))`

若 `gamma=1`，第 54 篇给出全部互质 gaps 上的统一下界

$$C_\mathrm{cmp}(n;H,G) \ge c n^{3/2}$$

（短链区域实际有更强的 `n^(5/3)` 下界）。

若 `gamma>=2`，第三趟 comparisons 至少包含第三趟 successful moves，
而第三趟 moves 是 `inv(Y)`，所以

$$\begin{aligned} C_\mathrm{cmp}(n;H,G) &\ge M_3(n;H,G)\\ &\ge M_\mathrm{cross}^{(\gamma)}(n;H,G)\\ &\ge B_\gamma(n)\\ &\ge c n^{3/2}. \end{aligned}$$

因此对全部整数 gap pairs，

$$\boxed{ C_\mathrm{cmp}(n;H,G) \ge c n^{3/2}. }$$

第 44 篇给出显式互质 gaps 的 `O(n^(3/2))` 构造，故

$$\boxed{ \min_{1<G<H<n}C_\mathrm{cmp}(n;H,G) = \Theta(n^{3/2}). }$$

这里第一次得到的是全部整数 gaps 的全局 matching order，而不只是在
互质或临界窗口内部的结论。

## 5. 增长 gcd 的全尺度排除

设某个 family 满足

$$C_\mathrm{cmp}(n;H_n,G_n) \le K n^{3/2}.$$

若 `gamma_n=gcd(H_n,G_n)>=2`，第 3、4 节给出

$$c\frac{\gamma_n-1}{\sqrt{\gamma_n}} \le K.$$

函数 `(gamma-1)/sqrt(gamma)` 随 `gamma>=1` 单调递增并趋于无穷，
所以

$$\boxed{ \gamma_n=O_K(1). }$$

这不要求预先知道 `(H_n,G_n)` 已处于临界窗口，加强了第 49 篇只在
临界尺度内作出的增长 gcd 排除。

## 6. Reduced class 的成本继承

现在写

$$H=\gamma h, \qquad G=\gamma g, \qquad \gcd(h,g)=1.$$

选取一个长度

$$N=\left\lceil\frac n\gamma\right\rceil$$

的非空 residue class。因为 `H<n`，有

$$h<\frac n\gamma<N+1,$$

而 `h` 是整数，所以 `h<N`。该类内部的前两趟精确压缩为 `(h,g)`；
第三趟前该类内部的 inversions 正是 reduced word `(h,g,1)` 的第三趟
moves。

令 `C_move(N;h,g)` 是 reduced 三趟 successful moves 的期望。全局
第一、第二趟 moves 是各 residue classes 对应 moves 的和，全局第三趟
inversions 包含每一类的全部 within inversions。因此逐输入求和后

$$\boxed{ C_\mathrm{move}(N;h,g) \le C_\mathrm{move}(n;H,G) \le C_\mathrm{cmp}(n;H,G). }$$

为了应用以标准 comparisons 表述的第 28、54 篇，必须再使用第 30 篇
的固定趟数 transfer：

$$0\le C_\mathrm{cmp}(N;h,g)-C_\mathrm{move}(N;h,g) \le3N.$$

所以正确的继承式是

$$\boxed{ C_\mathrm{cmp}(N;h,g) \le C_\mathrm{cmp}(n;H,G)+3N. }$$

不能省略这个 `3N` 后直接把 reduced moves 与 global comparisons 写成
同一成本。

## 7. 全部整数 gaps 的全局 localization

继续假设 global family 的成本为 `O(n^(3/2))`。第 5 节给出
`gamma=O(1)`，所以

$$N=\Theta(n)$$

且第 6 节给出

$$C_\mathrm{cmp}(N;h,g)=O(N^{3/2}).$$

若 `g=1`，reduced word `(h,1,1)` 的前两趟 `(h,1)` 已经完成排序；
最后一个 `1`-pass 没有 successful moves，但标准模型仍可能产生
`O(N)` 个失败 comparisons。无论如何，三趟 comparisons 不小于前两趟
`(h,1)` 的 comparisons。第 28 篇证明后者的全局最小阶为
`Theta(N^(5/3))`，所以这与上式矛盾。因此对充分大的 `n` 必有

$$g>1.$$

现在 `(h,g)` 是合法互质三趟 gaps。第 54 篇的全部互质 localization
应用于 reduced length `N`，得到

$$h=\Theta(\sqrt N), \qquad g=\Theta(N^{1/4}).$$

乘回有界的 `gamma`，并使用 `N=Theta(n)`，便有

$$\boxed{ H=\Theta(\sqrt n), \qquad G=\Theta(n^{1/4}), \qquad \gcd(H,G)=O(1). }$$

这证明全部整数 gaps 的全局 localization。

## 8. 全局主常数

### 定理 8.1

$$\boxed{ \lim_{n\to\infty} \frac{C_n^*}{n^{3/2}} = \mathcal C_{3,*}. }$$

### 8.1 上极限

第 44、47 篇的 `h=mg+1` 显式互质构造可以实现任意固定临界
`(c,d)`。先取 `(c,d)` 使 `C_3(c,d)` 任意接近
`C_(3,*)`，再作整数构造，得到

$$\limsup_{n\to\infty} \frac{C_n^*}{n^{3/2}} \le \mathcal C_{3,*}.$$

### 8.2 下极限

对每个 `n` 取一个 exact minimizer `(H_n,G_n)`。上极限说明它们的
成本一致为 `O(n^(3/2))`，所以第 7 节给出

$$\gamma_n=O(1), \qquad \frac{H_n}{\sqrt n}=\Theta(1), \qquad \frac{G_n}{n^{1/4}}=\Theta(1).$$

从任意子序列再取子列，可使

$$\gamma_n\equiv\gamma, \qquad \frac{H_n}{\sqrt n}\to C>0, \qquad \frac{G_n}{n^{1/4}}\to D>0.$$

若 `gamma=1`，第 48 篇的一般互质临界极限给出

$$\frac{C_\mathrm{cmp}(n;H_n,G_n)}{n^{3/2}} \longrightarrow \mathcal C_3(C,D) \ge \mathcal C_{3,*}.$$

若 `gamma=2,3`，第 50 篇的 phase-drift convexity 和第 51 篇的 Arb
全局证书给出

$$\liminf \frac{C_\mathrm{cmp}(n;H_n,G_n)}{n^{3/2}} \ge \inf_{\lambda>0}\mathcal G_\gamma(\lambda) > \mathcal C_{3,*}.$$

其中严格性可由认证链

$$\mathcal C_{3,*}<0.61<0.63<\inf\mathcal G_2,$$

$$\mathcal C_{3,*}<0.61<0.66<\inf\mathcal G_3$$

直接读出。若 `gamma>=4`，第 49 篇的解析 lower envelope 同样给出

$$\liminf \frac{C_\mathrm{cmp}}{n^{3/2}} > \mathcal C_{3,*}.$$

因此每个 exact-minimizer 子序列都含有一个归一化成本下极限至少为
`C_(3,*)` 的子列，故

$$\liminf_{n\to\infty} \frac{C_n^*}{n^{3/2}} \ge \mathcal C_{3,*}.$$

与上极限合并即证明定理。

## 9. Exact minimizers 最终互质

上一节还给出严格的算术结论。若 exact minimizers 中有无穷多个
`gamma_n>=2`，由 `gamma_n=O(1)` 可取固定 `gamma>=2` 子列，再由临界
尺度 compactness 取 `(C,D)` 收敛子列。第 8.2 节给出该子列归一化成本
严格大于 `C_(3,*)`，与定理 8.1 矛盾。

所以存在 `n_0`，使对所有 `n>=n_0`，每个 exact minimizer 都满足

$$\boxed{ \gcd(H_n,G_n)=1. }$$

这里用到的不是十位小数的数值差，而是第 49、51 篇对每个固定
`gamma>=2` 的严格解析／Arb 分离。由于第 5 节已先把 `gamma` 限制在
有限集合中，逐固定 `gamma` 的正间隔足以推出 eventual coprimality。

## 10. Argmin 集合一致性

定义

$$\boxed{ \mathcal A = \mathrm{arg}\,\min_{\lambda>0}\mathcal G_1(\lambda). }$$

第 47 篇证明 `G_1` 连续且在 `lambda->0,infinity` 两端发散，所以
`A` 是非空紧集。定义 lifted continuous argmin set

$$\boxed{ \mathcal K = \left\{ \bigl(c_*(\lambda),d_*(\lambda)\bigr): \lambda\in\mathcal A \right\}, }$$

其中

$$c_*(\lambda) = \frac{\sqrt2}{\pi^{1/4}\lambda^{1/4}}, \qquad d_*(\lambda) = \frac{\pi^{1/8}}{2^{1/4}\lambda^{3/8}}.$$

第 47 篇的严格降维说明：固定 `lambda=1/(cd^2)` 时，
`C_3(c,d)` 关于 `c` 有唯一极小点 `c_*(lambda)`。所以

$$\mathrm{arg}\,\min_{c,d>0}\mathcal C_3(c,d) = \mathcal K.$$

令 `(H_n,G_n)` 是任意选择的 exact minimizers，并记

$$c_n=\frac{H_n}{\sqrt n}, \qquad d_n=\frac{G_n}{n^{1/4}}, \qquad \lambda_n=\frac1{c_nd_n^2}.$$

第 7 节使 `(c_n,d_n)` 留在正象限的一个紧矩形中；第 9 节使它们最终
互质。若

$$\mathrm{dist}((c_n,d_n),\mathcal K) \not\longrightarrow0,$$

则可取一个距离至少 `epsilon>0` 的收敛子列。第 48 篇的临界极限把
该子列的归一化成本送到 `C_3(C,D)`；第 8 节主常数极限迫使
`C_3(C,D)=C_(3,*)`，所以 `(C,D) in K`，矛盾。因此

$$\boxed{ \mathrm{dist} \left( \left( \frac{H_n}{\sqrt n}, \frac{G_n}{n^{1/4}} \right), \mathcal K \right) \longrightarrow0. }$$

连续映射 `(c,d)->1/(cd^2)` 进一步给出

$$\boxed{ \mathrm{dist} \left( \frac1{(H_n/\sqrt n)(G_n/n^{1/4})^2}, \mathcal A \right) \longrightarrow0. }$$

同一证明适用于任何满足

$$\frac{C_\mathrm{cmp}(n;H_n,G_n)}{n^{3/2}} \longrightarrow \mathcal C_{3,*}$$

的 asymptotically optimal gap family，而不只适用于逐 `n` exact
minimizers。

本篇自身只使用集合一致性，尚不能把它改写为数值逐点收敛。第 56 篇
随后以 FLINT/Arb 严格证书证明

$$\mathcal A=\{\lambda_*\}$$

从而现在已经可以严格写成

$$\frac{H_n}{\sqrt n}\to1.28127\ldots, \qquad \frac{G_n}{n^{1/4}}\to1.28531\ldots.$$

## 11. 结论与边界

本篇已经证明：

- 对全部 `n,gamma` 统一的 common-factor baseline；
- 全部整数三趟 gaps 的 matching `Theta(n^(3/2))` 最优阶；
- 所有 `O(n^(3/2))` families 的
  `H=Theta(sqrt(n)),G=Theta(n^(1/4)),gcd(H,G)=O(1)` localization；
- 全局最优归一化成本收敛到解析常数 `C_(3,*)=min G_1`；
- 所有 exact minimizers 最终互质；
- exact minimizers 与所有 asymptotically optimal families 的连续
  argmin-set consistency。

本篇自身没有证明：

- `A` 或 `lambda_*` 的解析唯一性；
- 第 47 篇十位小数的逐位 interval certification；
- exact integer gaps 在临界预测附近的二阶 rounding law；
- residual 非正；
- `n^(3/2)` 主项之后的有限尺寸修正。

就第 55 篇自身而言，规范表述是：

> 三趟标准 insertion comparisons 在全部整数 gap pairs 上的最小平均
> 成本为 `C_(3,*)n^(3/2)+o(n^(3/2))`。全部 exact minimizers 对充分大
> `n` 互质，并在归一化后趋近连续 argmin 集合；不预设该集合是单点。

下一步若继续最优 gap 主线，真正剩余的问题已从全局 localization 转为：

$$\boxed{ \text{连续极小点唯一性} \quad\text{与}\quad \text{整数 rounding／二阶成本展开}. }$$

**第 56 篇的后续升级：**第 56 篇已经证明

$$\mathcal A=\{\lambda_*\}, \qquad \mathcal K=\{(c_*,d_*)\}.$$

因此对任意 exact minimizers 以及任意归一化成本趋于
`C_(3,*)` 的 asymptotically optimal family，现有项目结论已经升级为

$$\frac{H_n}{\sqrt n}\to c_*, \qquad \frac{G_n}{n^{1/4}}\to d_*, \qquad \frac{n}{H_nG_n^2}\to\lambda_*.$$

这里极限常数的存在性与唯一性是严格结论；第 47 篇十位小数中心的
逐位 interval certification、`n^(5/4)` 次主项和整数 rounding law 仍未解决。
