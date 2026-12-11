# 第二趟统一下界与正则互质 localization

第 52 篇完成了第三趟的全尺度 lower envelope。本篇先证明不要求互质的第二趟统一下界，再把第一、第二、第三趟组合，在 `gcd(H,G)=1`、`n>=C_0H` 的正则区域中得到 matching `Omega(n^(3/2))` 下界和临界尺度 localization。

本篇仍不处理 `H>n/C_0` 的短 `H`-chain 区域，也不把结论外推到一般非互质 gaps。

## 1. 第二趟主定理

### 定理 1.1

存在绝对常数 `c>0`、`C_0<infinity`，使对所有

$$1<G<H, \qquad n\ge C_0H,$$

都有

$$\boxed{ M_2(n;H,G) \ge c\frac{n^{3/2}\sqrt H}{G}. }$$

这里不要求 `gcd(H,G)=1`。

证明从第 30、46 篇的精确位置对表示出发：

$$\boxed{ M_2(n;H,G) = \sum_{\substack{i<j\\ i\equiv j\pmod G\\ i\not\equiv j\pmod H}} \Pr\bigl((XF_H)_i>(XF_H)_j\bigr). }$$

所有 summands 非负，所以可以只保留一批 bulk、mesoscopic-separation pairs。

## 2. Order statistics 的统一正概率引理

先建立定理 1.1 所需的唯一概率输入。

### 引理 2.1

固定 `delta in (0,1/2)`。存在只依赖 `delta` 的常数

$$\eta_0>0, \qquad p_0>0, \qquad L_0<\infty,$$

使得：若

$$N_A,N_B\in\{L,L+1\}, \qquad L\ge L_0,$$

并且 one-based order-statistic indices `k,l` 满足

$$\delta L\le k,l\le(1-\delta)L, \qquad |k-l|\le\eta_0\sqrt L,$$

那么两份独立 uniform samples 的 order statistics 满足

$$\boxed{ \Pr(A_{(k)}>B_{(l)})\ge p_0. }$$

### 2.1 Hypergeometric interleaving

把两份样本的 `N_A+N_B` 个连续值合并并从小到大排列。忽略具体值后，`A/B` labels 在所有含 `N_A` 个 `A`、`N_B` 个 `B` 的 words 上均匀。

令 `X` 是前

$$m=k+l-1$$

个 labels 中 `B` 的数量。则

$$X\sim\mathrm{Hypergeometric} (N_A+N_B,N_B,m),$$

并有精确事件等价

$$\boxed{ A_{(k)}>B_{(l)} \quad\Longleftrightarrow\quad X\ge l. }$$

确实，前 `k+l-1` 个 combined values 不可能同时包含第 `k` 个 `A` 和第 `l` 个 `B`；其中已有至少 `l` 个 `B`，恰好等价于 `B_(l)` 先于 `A_(k)` 出现。

### 2.2 统一 finite-population Berry--Esseen

需要使用的标准 hypergeometric 正态逼近形式是：若

$$\frac{N_B}{N_A+N_B}, \quad \frac m{N_A+N_B} \in[\delta',1-\delta']$$

对某个固定 `delta'>0` 成立，且 `mu=EX`、`sigma^2=Var(X)`，则

$$\boxed{ \sup_z \left| \Pr\left(\frac{X-\mu}{\sigma}\le z\right) -\Phi(z) \right| \le\frac{C_{\delta'}}{\sqrt{N_A+N_B}}. }$$

该界可直接由 hypergeometric mass

$$\Pr(X=x) =\frac{ \binom{N_B}{x} \binom{N_A}{m-x}} {\binom{N_A+N_B}{m}}$$

和带统一 remainder 的 Stirling bounds 证明：在 `|x-mu|<=N^(2/3)` 的 central window 中，对数质量具有统一二次展开，逐格求和给出 `O(N^(-1/2))`；window 外由 hypergeometric Hoeffding tail 吸收。由于四个比例均留在固定 compact subinterval of `(0,1)`，所有 remainder constants 只依赖 `delta'`。这给出对全部 `L>=L_0` 的同一个误差界，而不是只作逐序列 CLT。

在引理 2.1 的参数下，

$$\sigma^2\asymp L.$$

同时

$$l-\mu = \frac{lN_A-kN_B+N_B}{N_A+N_B},$$

所以

$$|l-\mu| \le C\bigl(|k-l|+1\bigr) \le C\eta_0\sqrt L+C.$$

先把 `eta_0` 选得足够小，再把 `L_0` 选得足够大，则 threshold `l` 距均值至多一个固定小常数倍的 `sigma`，而 Berry--Esseen remainder 小于另一个固定常数。因此

$$\Pr(X\ge l)\ge p_0>0$$

统一成立，证明引理。

## 3. 选择 bulk position pairs

固定一个稍后选定的绝对常数 `eta>0`。只保留

$$\frac n4\le i\le\frac n2,$$

以及

$$j-i=uG, \qquad 1\le u\le K,$$

其中

$$K =\left\lfloor \eta\frac{\sqrt{nH}}G \right\rfloor.$$

因为 `G<H` 且 `n/H>=C_0`，

$$\frac{\sqrt{nH}}G =\frac HG\sqrt{\frac nH} >\sqrt{C_0}.$$

把 `C_0` 选大后，`K` 非空且

$$K\ge c\frac{\sqrt{nH}}G.$$

再缩小 `eta` 或增大 `C_0`，可保证所有选中终点都满足 `j<=3n/4`。

## 4. 每个有效 pair 的 inversion probability

写

$$i=a+qH, \qquad j=b+sH, \qquad 0\le a,b<H.$$

位置 `i,j` 在 `H`-sort 后分别是对应 chains 中的第 `q+1`、`s+1` 个 order statistics。chain lengths 均属于

$$\left\{ \left\lfloor\frac nH\right\rfloor, \left\lceil\frac nH\right\rceil \right\} =\{L,L+1\}.$$

bulk 起点和终点给出某个固定 `delta>0`，使

$$\delta L \le q+1,s+1 \le(1-\delta)L.$$

此外

$$|s-q| \le\frac{j-i}{H}+1 \le \eta\sqrt{\frac nH}+1 \le C\eta\sqrt L+1.$$

先选 `eta` 使 `C*eta<eta_0/2`，再把 `C_0` 选大以吸收最后的 `+1`。于是引理 2.1 给出：只要 `i,j` 属于不同 `H`-chains，

$$\boxed{ \Pr\bigl((XF_H)_i>(XF_H)_j\bigr) \ge p_0. }$$

这里 floors、两种 chain lengths 和 residue sawtooth 都已包含在 `O(1)` index discrepancy 中，没有被当作渐近上可忽略而省略。

## 5. 同一 `H`-chain 的 separations 至多占一半

令

$$\gamma=\gcd(H,G), \qquad H'=\frac H\gamma, \qquad G'=\frac G\gamma.$$

对 separation `j-i=uG`，

$$i\equiv j\pmod H \quad\Longleftrightarrow\quad H\mid uG \quad\Longleftrightarrow\quad H'\mid u.$$

因为 `H>G`，有 `H'>G'>=1`，所以 `H'>=2`。因此 `1<=u<=K` 中至多 `floor(K/2)` 个 separations 属于同一 `H`-chain；至少一半 separations 有效。

每个有效 separation 有 `Omega(n)` 个 bulk 起点。于是有效 pairs 总数至少为

$$c nK \ge c n\frac{\sqrt{nH}}G.$$

每个 pair 的 inversion probability 至少为 `p_0`，故

$$\boxed{ M_2(n;H,G) \ge c\frac{n^{3/2}\sqrt H}{G}. }$$

这证明定理 1.1。

## 6. 三趟正则互质 lower envelope

现在额外假设

$$\gcd(H,G)=1, \qquad n\ge C_0H,$$

其中增大 `C_0` 使本篇和第 52 篇的两个定理同时适用。

第一趟已有有限下界

$$M_1(n;H) \ge \frac{n^2}{4H}-Cn.$$

本篇给出

$$M_2(n;H,G) \ge c\frac{n^{3/2}\sqrt H}{G}.$$

第 52 篇给出

$$M_3(n;H,G) \ge c nG\sqrt H \min\left\{ 1, \left(\frac n{HG^2}\right)^{1/4} \right\}.$$

令

$$x=\frac H{\sqrt n}, \qquad y=\frac G{n^{1/4}}.$$

把三个绝对常数缩小到共同的 `c>0`，可得

$$\boxed{ \frac{M_1+M_2+M_3}{n^{3/2}} \ge c\mathcal L(x,y)-Cn^{-1/2}, }$$

其中

$$\boxed{ \mathcal L(x,y) =\frac1x +\frac{\sqrt x}{y} +y\sqrt x \min\left\{ 1,(xy^2)^{-1/4} \right\}. }$$

固定三趟 standard insertion comparisons 与 successful moves 只差 `O(n)`，所以同一 normalized lower envelope 适用于 comparisons。

## 7. Coercivity 的一元化

定义

$$z=xy^2.$$

则

$$\frac{\sqrt x}{y} =\frac x{\sqrt z},$$

且第三项等于

$$\phi(z) = \begin{cases} \sqrt z,&0<z\le1,\; z^{1/4},&z\ge1. \end{cases}$$

因此

$$\boxed{ \mathcal L(x,y) =\frac1x+\frac x{\sqrt z}+\phi(z). }$$

前两项由 AM--GM 满足

$$\frac1x+\frac x{\sqrt z} \ge2z^{-1/4}.$$

若 `z<=1`，令 `u=z^(1/4)<=1`，则

$$\mathcal L(x,y) \ge\frac2u+u^2\ge3.$$

若 `z>=1`，令 `u=z^(1/4)>=1`，则

$$\mathcal L(x,y) \ge\frac2u+u\ge2\sqrt2.$$

所以得到纯代数的正下界

$$\boxed{ \inf_{x,y>0}\mathcal L(x,y) \ge2\sqrt2>0. }$$

## 8. Sublevel sets 给出临界尺度 localization

设 `K>=1` 且

$$\mathcal L(x,y)\le K.$$

逐项非负给出

$$x\ge K^{-1}.$$

由 `phi(z)<=K`，无论 `z<=1` 还是 `z>=1`，都有

$$z\le K^4.$$

又由

$$\frac x{\sqrt z}\le K$$

得到

$$z\ge K^{-4}, \qquad x\le K^3.$$

最后使用 `y^2=z/x`，得到显式 polynomial localization：

$$\boxed{ K^{-1}\le x\le K^3, \qquad K^{-7/2}\le y\le K^{5/2}. }$$

指数没有优化；重要的是 sublevel sets 在正象限内紧，并且 bounds 只以 polynomial 方式依赖 `K`。

## 9. 正则互质区域的 matching lower bound

由第 6、7 节，存在绝对 `c>0`，使正则互质区域中的标准 comparisons 满足

$$\boxed{ C_\mathrm{cmp}(n;H,G) \ge c n^{3/2}-Cn. }$$

特别地，对 sufficiently large `n`，

$$\boxed{ C_\mathrm{cmp}(n;H,G)=\Omega(n^{3/2}) }$$

在

$$\gcd(H,G)=1, \qquad n\ge C_0H$$

上一致成立。

若一个该区域内的 gap family 满足

$$C_\mathrm{cmp}(n;H_n,G_n)=O(n^{3/2}),$$

则第 8 节应用于某个固定 sublevel constant，强迫

$$\boxed{ H_n=\Theta(\sqrt n), \qquad G_n=\Theta(n^{1/4}). }$$

结合第 44 篇的显式互质临界构造，可以准确表述为：

> 在 `gcd(H,G)=1` 且 `n>=C_0H` 的正则区域中，三趟标准 insertion comparisons 的最小阶为 `Theta(n^(3/2))`；所有达到 `O(n^(3/2))` 的 families 必须进入临界窗口。

这里的最小值只在该正则互质区域内取，不是所有整数 gap pairs 的全局最小值。

## 10. 结论边界

本篇已经证明：

- 不要求互质的第二趟统一下界；
- 第一、第二、第三趟的正则互质 coercive envelope；
- 正则互质区域内的 matching `Omega(n^(3/2))`；
- 该区域中所有 `O(n^(3/2))` families 的临界尺度 localization。

本篇仍未处理：

- `H>n/C_0` 的短 `H`-chain 区域；
- 一般非互质 gaps 的第三趟 all-scale lower envelope；
- gcd 随 `n` 增长的非临界行为；
- 从全局 localization 到整数 argmin consistency。

因此还不能把本篇结论简写为“所有三趟 Shellsort gaps 的全局最优成本已经是 `Theta(n^(3/2))`”。下一步应处理短链区域和非互质区域，再判断正则互质 lower envelope 能否升级为真正的全局定理。

**后续状态：**第 54 篇已证明短链互质区域具有更强的 `Omega(n^(5/3))` 下界，并与本篇合成全部互质 gaps 的 matching `Theta(n^(3/2))` minimum order 和临界尺度 localization。一般非互质 gaps 仍需单独全局化。

## 11. 证明审计修订（2026-08-19）

原 §2.2 将“统一 finite-population Berry--Esseen”写成了可由 Stirling 展开得到的标准输入，
但没有给出完整 remainder 或完全匹配的文献定理。该表述不足以作为投稿级证明。

本篇定理 1.1 实际只需要一个更弱的结论：在 bulk 参数比例固定远离 `0,1`、且
`|k-l| <= eta_0 sqrt(L)` 时，超几何阈值事件 `Pr(X >= l)` 有统一正下界。该结论可不用
Berry--Esseen 证明：

1. 用精确质量函数
   `p_x = C(N_B,x) C(N_A,m-x) / C(N_A+N_B,m)`；
2. 用相邻比恒等式
   `p_(x+1)/p_x = (N_B-x)(m-x) / ((x+1)(N_A-m+x+1))`；
3. 用 Chebyshev 在 `O(sqrt(N))` 中央窗口内取得常数总质量；
4. 用相邻比在该窗口内的 `1+O(N^(-1/2))` 局部平坦性，把中央质量传播到阈值右侧包含的 `Theta(sqrt(N))` 个格点。

逐项有限代数的 Lean 证明见
`F:\code\math\formal\HypergeometricRatio.lean`，窗口乘积传播见
`F:\code\math\formal\AdjacentProductBound.lean`；完整纸面推导和常数选择见
`F:\code\math\formal\THREE_PASS_FLAGSHIP_AUDIT.zh-CN.md` §3。

因此，原 Berry--Esseen 段落应被上述 elementary lemma 替换后，才能把本篇定理 1.1 标记为
投稿级证明。该修订不改变定理的参数范围和结论，也不自动解决第 43、49--56 篇中的其他
概率、极限或 Arb 证书义务。
