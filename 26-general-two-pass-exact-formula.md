# 突破二十一：任意 gap 的两趟 Shellsort 精确 comparison 公式

第 25 篇只处理 `h>=n/2`、链高度至多为二的两趟 word `(h,1)`。本篇去掉高度限制：对任意 `2<=h<n`，把第一次 `h`-sort 的输出解释成若干不交链偏序的均匀随机线性扩张，并由两链随机 interleaving 给出精确期望。由此，全部两趟 gaps 可以在多项式时间内比较，不再需要枚举 `n!` 个输入排列。

本篇只主张精确标准-comparison 公式和算法由本项目独立推导并验证，不据此宣称相应渐近阶首次发现。后续取得全文后已经确认：Yao 1980 Lemma 0 明确证明了均匀随机输入经 `h`-sort 后均匀落在 `h`-ordered permutations 上；随机二有序排列的 cross-inversion 精确式则由 Hunt/Knuth 给出，并被 Yao 1980、Janson–Knuth 1997 使用。本篇的独立精化是把任意有限 `n,h` 的超几何位置概率与标准 insertion 的 harmonic record correction 合成一个可执行的精确公式。完整归属与全局 argmin 见第 28 篇。

## 1. `h`-sorted 输出是均匀随机线性扩张

固定 `n,h`，第 `r` 条模 `h` 链的长度为

$$\ell_r =1+\left\lfloor\frac{n-1-r}{h}\right\rfloor, \qquad 0\le r<h.$$

若

$$n=qh+s, \qquad 0\le s<h,$$

则

$$\ell_r= \begin{cases} q+1,&r<s,\; q,&r\ge s. \end{cases}$$

设 `X` 是 `S_n` 上的均匀随机排列，`Y=XF_h`。任取一个 `h`-sorted 输出 `y`，其第 `r` 条链中的 `ell_r` 个值可以在输入链内任意排列，随后都被 `h`-sort 送回同一个 `y`。所以每个输出的纤维大小均为

$$\prod_{r=0}^{h-1}\ell_r!.$$

因此（该均匀性命题已有 Yao 1980 Lemma 0 这一先例）：

$$\boxed{ XF_h\text{ 在全部 }h\text{-sorted permutations 上均匀分布。} }$$

等价地，`Y` 是由 `h` 条不交链组成的位置偏序的均匀随机线性扩张。

## 2. 第一趟 comparisons

对长度为 `ell` 的随机排列链，

$$\mathbb E[\mathrm{inv}] =\frac{\ell(\ell-1)}4, \qquad \mathbb E[R]=H_\ell.$$

标准 insertion 元素比较数满足

$$\mathrm{cmp}(z) =\mathrm{inv}(z)+|z|-R(z),$$

所以第一趟的精确期望为

$$\boxed{ A(n,h) =\mathbb E[\chi_h(X)] =\sum_{r=0}^{h-1} \left( \frac{\ell_r(\ell_r-1)}4 +\ell_r-H_{\ell_r} \right). }$$

## 3. 最终 insertion pass 的 record 修正

在 `h`-sorted 输出中，同一链的第二个及以后元素前面已经出现了本链更小的元素，所以它们不可能成为全数组的 left-to-right minimum。只有各链的第一个元素，即前 `h` 个物理位置，可能成为 record。

第 `r` 条链的 minimum 成为当前 record，当且仅当链 `r` 包含前 `r+1` 条链全部原始值中的最小值。最小值落入某条链的概率与链长成比例，故

$$\Pr(Y_r\text{ 是新 record}) =\frac{\ell_r}{\ell_0+\cdots+\ell_r}.$$

因此

$$\boxed{ \mathbb E[R(XF_h)] =\sum_{r=0}^{h-1} \frac{\ell_r}{\ell_0+\cdots+\ell_r}. }$$

当链高度至多为二时，这个公式正好化为第 25 篇的

$$H_m+H_n-H_{2m}.$$

## 4. 两链 interleaving 概率

取长度分别为 `a,b` 的两条链。第一条链的第 `q+1` 小元素记为 `A_(q+1)`，第二条链的第 `t+1` 小元素记为 `B_(t+1)`。把两条链的值合并并按值排序，只保留来源标签，就得到一个从

$$\binom{a+b}{a}$$

个 `A/B` words 中均匀选择的随机 interleaving。

事件

$$A_{(q+1)}>B_{(t+1)}$$

等价于：在合并次序的前 `q+t+1` 个位置中，`A` 的数量不超过 `q`。该数量服从超几何分布，因此

$$\boxed{ p_{a,b}(q,t) =\Pr(A_{(q+1)}>B_{(t+1)}) =\frac{ \displaystyle\sum_{k=0}^{q} \binom ak\binom b{q+t+1-k} }{ \displaystyle\binom{a+b}{q+t+1} }. }$$

约定越界二项式系数为零。高度二报告中用到的四个概率立即成为特例：

$$p_{2,2}(0,0)=\frac12, \qquad p_{2,2}(0,1)=\frac16,$$

$$p_{2,1}(0,0)=\frac13, \qquad p_{1,2}(0,1)=\frac13.$$

## 5. 第一次排序后的精确 inversions

对物理位置

$$i=r+qh<j=s+th,$$

若 `r=s`，两个位置属于同一条已经排序的链，inversion 概率为零；若 `r!=s`，其 inversion 概率为

$$p_{\ell_r,\ell_s}(q,t).$$

于是

$$\boxed{ I(n,h) =\mathbb E[\mathrm{inv}(XF_h)] =\sum_{\substack{i<j\\ i\bmod h\ne j\bmod h}} p_{\ell_{i\bmod h},\ell_{j\bmod h}} \left( \left\lfloor\frac ih\right\rfloor, \left\lfloor\frac jh\right\rfloor \right). }$$

这是一个有限超几何和，没有独立性近似，也没有浮点误差。

## 6. 任意两趟的总公式

最终 gap-1 insertion pass 的 comparisons 为

$$\mathrm{inv}(XF_h)+n-R(XF_h).$$

所以任意两趟 word `(h,1)` 的均匀期望为

$$\boxed{ \begin{aligned} C(n,h)={}& \sum_{r=0}^{h-1} \left( \frac{\ell_r(\ell_r-1)}4 +\ell_r-H_{\ell_r} \right)\\ &+ \sum_{\substack{i<j\\ i\bmod h\ne j\bmod h}} p_{\ell_{i\bmod h},\ell_{j\bmod h}} \left( \left\lfloor\frac ih\right\rfloor, \left\lfloor\frac jh\right\rfloor \right)\\ &+n- \sum_{r=0}^{h-1} \frac{\ell_r}{\ell_0+\cdots+\ell_r}. \end{aligned} }$$

三行分别对应第一趟 comparisons、最终 insertion 前的剩余 inversions，以及最终 pass 的失败比较修正。

## 7. 从位置对公式到多项式全 gap 搜索

直接按位置对求和已经把 `n!` 降为 `O(n^2)`。还可以进一步利用两点：

1. 物理位置按 order-statistic 层排列。若 `q<t`，第 `q` 层所有有效位置都早于第 `t` 层；若 `q=t`，只需比较 residue 顺序。
2. 对固定 `n,h`，链长只有 `floor(n/h)` 与 `ceil(n/h)` 两种，且长链 residue 全部排在短链 residue 之前。

所以可以按“左链类型、右链类型、左层、右层”聚合位置对，只需查询 `O((n/h)^2)` 个不同的层对概率。当前实现直接计算每个超几何 CDF，每次最坏还需 `O(n/h)` 个二项式项；因此对单个 `(n,h)` 的保守算术操作上界为

$$O\!\left(h+(n/h)^3\right),$$

扫描固定 `n` 的全部 `2<=h<n` 时为

$$\sum_{h=2}^{n-1}O\!\left(h+(n/h)^3\right)=O(n^3).$$

若沿固定 prefix length 递推超几何 PMF/CDF，则全部层对概率表可在二次数量的更新内构造，理论上可把全 gap 扫描降到 `O(n^2)` 次有理更新；当前工具优先保留直接公式和交叉验证透明度，尚未采用这项优化。上述均为算术操作复杂度，不包含大整数分子分母的 bit complexity。

## 8. 独立验证

新工具使用三层检查：

1. 聚合层公式与逐物理位置的超几何和逐 gap 相等；
2. 对 `h>=n/2`，与第 25 篇高度二闭式逐 gap 相等；
3. 对 `n=4,...,9`，与全部 `n!` 个输入排列的实际 gapped-insertion comparisons 逐 gap 相等。

无需排列枚举即精确复现：

$$\boxed{ h_2^*(10)=4, \qquad C(10,4)=\frac{1531}{60}. }$$

这同时验证了第 25 篇由紧凑 C++ 后端发现的第一个高度二失效点。

## 9. 复现

```powershell
$env:PYTHONDONTWRITEBYTECODE='1'

python tools\shell_sort_general_two_pass.py `
    --minimum-n 4 `
    --maximum-n 9 `
    --direct-check-through 9 `
    --verify-through 9 `
    --detail-n 8,9
```

精确计算 `n=10` 的全部 gaps：

```powershell
python tools\shell_sort_general_two_pass.py `
    --minimum-n 10 `
    --maximum-n 10 `
    --direct-check-through 10 `
    --detail-n 10
```

实现见 `tools/shell_sort_general_two_pass.py`，所有优化决策均比较 `Fraction`，浮点数只用于输出归一化诊断。
