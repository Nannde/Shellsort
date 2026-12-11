# 突破十一：精确 inversion-energy 与 comparison 分解

此前的势函数不等式说明预处理 passes 的移动数不超过直接 insertion sort，但只给出了上界。本篇把余量识别成一个非负整数 crossing bonus，从而得到精确能量守恒式；同时给出标准 gapped insertion loop 的精确比较次数。

## 1. 单 pass crossing bonus

定义

$$B_h(x) =\frac{ \mathrm{inv}(x) -\kappa_h(x) -\mathrm{inv}(F_hx) }{2}.$$

### 定理：bonus 是非负整数

对任意排列 `x` 和 gap `h`，

$$\boxed{B_h(x)\in\mathbb N.}$$

因此有精确等式

$$\boxed{ \mathrm{inv}(x) =\kappa_h(x) +\mathrm{inv}(F_hx) +2B_h(x). }$$

**证明。** 用链上相邻 compare-swaps 完成 `h-sort`。一次交换发生在物理位置 `i` 和 `i+h`，交换逆序值 `a>b`。这次交换使普通 inversion 数下降

$$1+2q, \qquad q=\mathrm{card}\,\{k:i<k<i+h,\;b<x_k<a\}.$$

其中：

- `1` 是被交换的 `(a,b)` 这一对 inversion；
- 每个数值介于 `b,a` 之间的物理中间元素贡献额外两个 inversion 的消除。

完成链排序的交换总数恰为链逆序数总和 `kappa_h(x)`。把所有交换的 `q` 相加记为 `B`，就有

$$\mathrm{inv}(x)-\mathrm{inv}(F_hx) =\kappa_h(x)+2B.$$

所以定义中的 `B_h(x)` 正是这个非负整数 `B`。`□`

这也说明 bonus 不只是由 pass 前后 inversion 数反推出来的形式余量；它可以在执行 long-jump swaps 时直接逐次计数。

## 2. 整条排序路径的能量守恒

令排序 word 为

$$w=(h_1,\ldots,h_m,1),$$

并定义

$$x_0=x, \qquad x_j=F_{h_j}(x_{j-1}).$$

对前 `m` 个 passes 应用单步精确等式并望远镜求和。最终 gap `1` 的链相邻位置在物理上也相邻，没有被跨越的中间位置，所以

$$B_1(x_m)=0, \qquad \kappa_1(x_m)=\mathrm{inv}(x_m).$$

于是得到：

$$\boxed{ c_w(x) =\mathrm{inv}(x) -2\sum_{j=1}^{m}B_{h_j}(x_{j-1}). }$$

这给出 Shellsort 减少 insertion moves 的精确解释：它不是消除了某种未计入的工作，而是用一次 long-jump 链移动的单位成本，同时消除了 `1+2q` 个普通 inversions。超过单位移动本身的 `2q` 就是 crossing bonus。

因此，固定初始输入 `x` 时，最小化总移动数等价于最大化沿路径累计获得的 bonus。

## 3. 均匀分布下的最优目标等价

均匀随机排列 `X` 满足经典公式

$$\mathbb E[\mathrm{inv}(X)] =\frac{n(n-1)}4.$$

它与 gap word 无关，所以

$$\boxed{ \min_w\mathbb E[c_w(X)] \iff \max_w \mathbb E\left[ \sum_j B_{h_j}(X_{j-1}) \right]. }$$

带权 Cayley 图中一条 move 边的价值也可以反向理解为它在当前分布上产生的期望 bonus。一个 pass 的即时移动成本可能不小，但只要它获得更大的 crossing bonus，就会降低整条最终排序路径的总移动。

对 `n=8` 的 move-optimal word

```text
(7,5,4,6,3,2,1)
```

精确期望值为

$$\mathbb E[\mathrm{inv}(X)]=14,$$

$$\mathbb E[c_w(X)]=\frac{697}{105}, \qquad \mathbb E\left[\sum_j B_{h_j}\right]=\frac{773}{210}.$$

它们满足

$$\boxed{ 14 =\frac{697}{105} +2\cdot\frac{773}{210}. }$$

## 4. 标准 insertion loop 的精确比较次数

考虑一条长度为 `ell` 的互异元素链

$$z=(z_0,\ldots,z_{\ell-1}).$$

记 `R(z)` 为从左到右的严格前缀新最小值数，包含第一个元素。标准 insertion loop 的元素间比较次数是

$$\boxed{ \mathrm{cmp}(z) =\mathrm{inv}(z)+\ell-R(z). }$$

证明可以逐个插入元素计数：

- 每个逆序对应一次成功的向左比较和一次 shift；
- 若当前元素不是此前前缀的新最小值，循环最后还有一次失败的终止比较；
- 若它是新最小值，会一直移动到链首，不发生最后那次元素间失败比较。

在除第一个元素外的 `ell-1` 个插入元素中，新最小值有 `R(z)-1` 个，因此失败比较总数为

$$(\ell-1)-(R(z)-1)=\ell-R(z).$$

## 5. 完整 gap pass 的精确 comparisons

对 gap `h` 的第 `r` 条链，记

$$x^{(r)}=(x_r,x_{r+h},x_{r+2h},\ldots),$$

长度为 `ell_r`。完整 pass 的元素比较次数为

$$\boxed{ \chi_h(x) =\kappa_h(x) +\sum_{r=0}^{h-1} \bigl(\ell_r-R(x^{(r)})\bigr). }$$

所以一次 pass 可以精确拆成：

- 成功比较／移动数：`kappa_h(x)`；
- 失败终止比较数：`sum_r(ell_r-R(x^(r)))`；
- outer-loop／链扫描工作：`sum_r(ell_r-1)=n-h`；
- pass 启动次数：`1`。

这四个量不能互相替代。特别地，一个已经 `h`-sorted 的状态虽然移动成本为零，标准 insertion pass 仍会执行 `n-h` 次失败比较和 outer-loop 工作。

## 6. 对代数 reduction 的影响

在 move-only 模型中，重复 gap 是零移动 no-op；加入 comparisons 和 pass overhead 后，它不再是“零成本”，但仍然被删除后的 word 严格支配：

- 删除不改变当前变换和所有未来状态；
- moves 不增加；
- comparisons、scan work 和 pass count 严格减少。

因此寻找这些非负指标的 Pareto 最优完整排序 word 时，仍只需枚举不重复 gap、最终以 `1` 结束的 reduced words。不同的是，缺失 gap 不再能免费补齐，因为一次没有移动的 pass 仍会产生比较与扫描成本。

## 7. 完整计算验证

新增工具 [shell_sort_costs.py](../../tools/shell_sort_costs.py) 使用两套计算交叉验证：

1. 从 pass 前后 inversion 数计算 `B_h`；
2. 实际执行链上相邻 long-jump swaps，直接累计跨过的中间值数 `q`；
3. 用公式计算 comparisons；
4. 用标准 insertion loop 模拟成功和失败比较。

在 `n=8` 的全部

$$8!\cdot7=282,240$$

个“排列–gap”对上，四种结果逐项一致：

- energy identity 全部成立；
- 余量全部为非负偶数；
- 直接 crossing bonus 等于 `B_h`；
- comparison 公式等于 loop 模拟；
- 单 pass 最大 bonus 为 `9`，一个见证是输入 `(5,6,7,3,4,0,1,2)`、gap `5`。

## 8. 复现

```powershell
$env:PYTHONDONTWRITEBYTECODE='1'
python tools/shell_sort_costs.py `
    --n 8 `
    --word 7,5,4,6,3,2,1 `
    --verify-all
```

这条精确能量等式接下来可以用来研究 bonus 的单步上界、给定 gap 的分布期望、不同 gap 次序之间的 bonus 转移，以及实际经典增量序列的平均移动复杂度。

## 9. 第 70 篇后续状态：从单步能量到真实轨道反例

第 70 篇不再把 crossing bonus 当作单 pass 的描述统计，而是沿完整执行轨道逐 swap
记录动态 rectangle occupancy `q`。若 `N_(<T)` 表示 `q<T` 的实际 swaps 数，则
全局 inversion budget 直接给出

$$C_{{\mathrm move},w}(x) \le N_{<T}(w,x) + \left\lfloor\frac{n(n-1)}{2(1+2T)}\right\rfloor.$$

因此取 `T` 为 `n/(K log n)` 量级后，真正剩余的是对 low-crossing swaps 的
schedule-specific 控制，而不是继续改写单步坐标。

第 70 篇还给出一个参数化 actual-orbit adversary。若

$$w=(h_1,\ldots,h_{p-1},1), \qquad d=\gcd(h_1,\ldots,h_{p-1})\ge2, \qquad n=dm,$$

则显式 balanced residue-layered permutation 使全部预处理 passes 零 moves，最终
gap `1` 发生

$$\frac{d(d-1)m(m+1)}4\ge\frac{n^2}{8}$$

次 swaps，并且全部 `q=0`。原始二次幂 Shell schedule 在 `n=2^s` 上是 `d=2`
的直接推论。该结论只解析排除这种 late-gcd 对齐类；prefix-gcd-one sparse
schedules 的跨尺度 packing 问题仍然开放。

## 10. 第 71 篇后续状态：首次 coprime transition

第 71 篇进一步证明，若累计 gcd 在 gap `g` 第一次变成 `1`，则存在合法初始
permutation 经全部 prepasses 零移动地到达该 pass，并满足

$$\kappa_g\ge\frac{n^2}{8g}-\frac n4.$$

reachability 是证明的一部分：每个 residue block order 本身就是初始 permutation，
而所有早期 gaps 都保持其模 `d` residue classes 内的递增次序。一个 block order 与
其反序分别给出两条合法轨道；worst-case lower bound 从两者中选较昂贵者。

当 `n>=4g` 时下界至少为 `n^2/(16g)`，而该 pass 的每个 swap 都有 `q<=g-1`。
因此 worst-case `O(n log n)` 强迫 first-coprime gap

$$g=\Omega(n/\log n).$$

这完成 residue obstruction；剩余 crossing-bonus 问题只针对从 top band 起已
gcd-one 的明确 sparse schedules。
