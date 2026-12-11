# 突破十：概率成本商是平均优化的精确状态空间

`ShellEQ` 区分两个 gap words 是否定义完全相同的逐输入变换，但平均成本规划不需要保留这么多信息。固定输入分布以后，未来期望成本只依赖当前输出分布，而不依赖每个原输入分别被送到了哪里。

## 1. 推前分布与分布等价

设初始排列服从任意概率分布 `nu`。对变换 `T`，定义当前分布

$$\mu_T=T_*\nu, \qquad \mu_T(A)=\nu(T^{-1}(A)).$$

定义

$$T\equiv_\nu U \iff T_*\nu=U_*\nu.$$

这个等价关系通常比变换相等更粗，因为它允许 `T,U` 在原输入上有不同配对，只要求各输出状态获得的总概率相同。

## 2. 右同余与精确 cost-bisimulation

### 定理：分布等价对任意 continuation 稳定

若 $$T\equiv_\nu U$$，则对任意 gap word `w`，

$$\boxed{ (T F_w)_*\nu=(U F_w)_*\nu. }$$

这里仍采用从左到右的执行顺序，`TF_w` 表示先执行 `T`，再执行 `F_w`。

**证明。** 推前满足复合律：

$$(TF_w)_*\nu=(F_w)_*(T_*\nu).$$

若 $$T_*\nu=U_*\nu$$，对等式两端再施加同一个 $$(F_w)_*$$ 即得结论。`□`

因此 $$\equiv_\nu$$ 是作用中关于右乘 gap words 的右同余。

更一般地，设 action `h` 在当前状态 `y` 上的 pass 成本为任意函数 `a_h(y)`。当前分布为 `mu` 时，下一条边的期望成本是

$$\mathbb E_\mu[a_h] =\sum_y\mu(y)a_h(y),$$

下一状态分布是

$$(F_h)_*\mu.$$

两者都只依赖 `mu`。所以分布等价状态有相同的 action 集、相同的每步期望成本，并转移到相同的下一分布等价类。它是期望成本意义下的精确 cost-bisimulation，而不只是一个启发式压缩。

这里比较的是“从现在开始”的未来成本。两条历史到达同一分布时，过去累计成本仍可能不同；最短路只需为该分布保留累计成本最小的标签。

## 3. 均匀排列下的整数表示

当 `nu` 是 `S_n` 上的均匀分布时，不必保存有理概率。定义 labeled fiber-size vector

$$\lambda_T(y) =|\{x\in S_n:T(x)=y\}|.$$

它的坐标和恒为 `n!`，并且

$$\mu_T(y)=\frac{\lambda_T(y)}{n!}.$$

追加 gap `h` 后：

$$\boxed{ \lambda_{TF_h}(z) =\sum_{y:F_h(y)=z}\lambda_T(y). }$$

若 pass 成本为链逆序数 `kappa_h`，则期望边权分子为

$$\boxed{ W(\lambda_T,h) =\sum_y\lambda_T(y)\kappa_h(y). }$$

这两个公式给出一个完全整数化的分布状态自动机。新增工具 [shell_sort_distribution.py](../../tools/shell_sort_distribution.py) 直接从均匀向量 `(1,...,1)` 出发，在 `lambda` 空间中 BFS，并在同一个商图上运行 Dijkstra；它不需要先构造完整变换幺半群。

## 4. 信息层级

与成本规划有关的几个状态摘要形成严格的信息遗忘链：

$$\boxed{ T \longrightarrow \lambda_T \longrightarrow \mathrm{supp}(\lambda_T)=\mathrm{Im}(T) \longrightarrow |\mathrm{Im}(T)|. }$$

- 完整变换 `T` 记录每个原输入的输出，用于 `ShellEQ`；
- `lambda_T` 记录每个 labeled 输出排列的概率质量，足以进行固定初始分布下的期望成本规划；
- support 只记录哪些输出可达，对应像和截断加法闭包；
- rank 只记录可达输出的数量。

后两层都不知道概率质量如何分配，因而一般不足以决定未来期望成本。

## 5. 概率商严格小于完整幺半群

均匀随机排列下的精确枚举结果为：

| `n` | 完整变换数 `\|M_n\|` | 不同输出分布数 |
| ---: | ---: | ---: |
| 2 | 2 | 2 |
| 3 | 3 | 3 |
| 4 | 6 | 6 |
| 5 | 10 | 10 |
| 6 | 33 | 31 |
| 7 | 65 | 64 |
| 8 | 287 | 265 |

第一个严格碰撞出现在 `n=6`：

$$T_{(3,2)}\ne T_{(5,3,2)},$$

但

$$\boxed{ \lambda_{(3,2)}=\lambda_{(5,3,2)}. }$$

工具同时对两个完整 transformation tuple 做了不等检查，因此这不是 word reduction 造成的同一元素。对任意后续 gap word 和任意只依赖当前排列的 pass 成本，两者未来的期望成本都完全相同。

`n=8` 中有 22 个非平凡分布碰撞类，每类当前都含两个完整变换；状态总数从 287 降到 265。这个压缩还不大，但已经证明平均优化的自然状态对象不是完整 `M_n`。

## 6. support 对成本又确实太粗

在 `n=4` 中取

$$T=T_{(2,3)}, \qquad U=T_{(3,2)}.$$

两者具有相同像，也就是相同的 support closure，但追加最终 gap `1` 时：

$$W(T,1)=28, \qquad W(U,1)=20.$$

共同分母为 `24`，所以未来一步的期望移动分别是

$$\frac76 \qquad\text{和}\qquad \frac56.$$

因此不能把带成本搜索直接商到闭包格或 image lattice。像只给出 `lambda` 的非零坐标位置，不给出这些坐标上的质量。

## 7. 商图上的最短路验证

直接在分布商上运行 Dijkstra，得到与完整变换图完全相同的期望移动最优值：

| `n` | 分布状态数 | 商图最优 word | 最优期望 moves |
| ---: | ---: | --- | ---: |
| 4 | 6 | `(3,2,1)` | `2` |
| 6 | 31 | `(4,5,3,2,1)` | `25/6` |
| 8 | 265 | `(7,5,4,6,3,2,1)` | `697/105` |

这既验证了右同余定理，也验证了 lambda 推前方向、边权公式和商图 Dijkstra 实现。

## 8. 对符号表示路线的影响

若目标是一般 word equality，仍必须研究完整布尔变换或 `ShellEQ`。但若目标是固定输入分布下的平均最优 gap，下一种压缩结构应该优先表示：

$$\text{加权输出分布 }\lambda,$$

而不一定是 `n` 个完整 Boolean coordinate functions。

可能的表示包括：

- 对排列偏序理想的加权计数图；
- 以 comparison pattern、inversion vector 或 count-vector 聚合的概率自动机；
- ADD/MTBDD，其中叶值是 fiber multiplicity；
- 只针对某类对称输入分布构造的 orbit quotient。

必须保留 labeled 输出状态或足够恢复每个 `kappa_h` 期望的统计量；单纯保存 fiber-size multiset 也可能过粗，因为 gap 成本依赖质量落在哪些具体排列上。

## 9. 复现

```powershell
$env:PYTHONDONTWRITEBYTECODE='1'
python tools/shell_sort_distribution.py --n 4 --compare-full-monoid
python tools/shell_sort_distribution.py --n 6 --compare-full-monoid
python tools/shell_sort_distribution.py --n 8 --compare-full-monoid
```

`--compare-full-monoid` 才会额外构造 `M_n`、统计分布碰撞类并验证碰撞中的 transformation tuple 确实不同；不带该选项时，BFS 和 Dijkstra 只在分布状态上运行。

## 10. 后续解决：概率商不是最粗商

[18-cost-myhill-nerode-and-observable-module.md](18-cost-myhill-nerode-and-observable-module.md)
进一步构造了保持全部未来成本的唯一 Myhill–Nerode 最粗右同余。在 moves 下，
`n=8` 的 265 个概率分布状态还能精确合并成 227 个成本行为状态；因此本篇的
概率商是充分而非最小状态。
