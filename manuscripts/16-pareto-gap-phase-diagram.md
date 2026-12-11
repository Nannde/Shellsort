# 突破十二：多指标 Pareto frontier 与最优 gap 参数相图

纯移动成本会保证存在一个使用全部 gap 的最优 word，但真实 insertion pass 还包含失败比较、链扫描和启动开销。本篇不先任意指定一组权重，而是精确枚举有限 `n` 的成本向量、删除被全面支配的 words，再计算权重参数空间中的全局最优区域。

## 1. 精确成本向量

对一个排序 word `w`，定义

$$v_w=(M_w,C_w,S_w,P_w),$$

其中：

- `M_w`：均匀随机排列下的期望 gapped-insertion moves；
- `C_w`：标准 insertion loop 的期望元素比较数；
- `S_w=sum_h(n-h)`：确定性的 outer-loop／scan work；
- `P_w`：pass 数量。

前两项使用共同分母 `n!` 的整数分子精确累计，后两项是整数。一个 vector `u` 支配 `v`，当且仅当每个坐标都不大于 `v`，并至少一个坐标严格更小。

由于 preservation：

- 同一 gap 第二次出现时不改变状态；
- gap `1` 后数组已经完全有序；
- 删除这些 passes 不增加 moves，并严格减少 comparisons、scan 和 pass count。

所以 Pareto 最优排序 word 一定有一个不重复 gap、以 `1` 结束的代表。还可以进一步使用 support closure：若当前 prefix 为 `u`，且

$$h\in C_n(u),$$

则已有精确等式

$$T_uF_h=T_u.$$

此 pass 的 moves 为零，而 comparisons 和 scan work 都是 `n-h`，pass count 增加一。删除它不改变任何未来状态和未来成本，并严格改善后三项。因此每个 Pareto-optimal vector 都有一个 closure-active 代表，满足

$$\boxed{ h_j\notin C_n(h_1,\ldots,h_{j-1}) \quad\text{对每个 prefix 成立。} }$$

全部不重复 ordered subsets 的安全候选数是

$$\sum_{k=0}^{n-2}P(n-2,k),$$

其中 `P(m,k)=m!/(m-k)!`。工具现在默认只沿 convex geometry 的 closure-active paths 枚举，精确缩减为：

| `n` | 全部不重复 ordered subsets | closure-active words |
| ---: | ---: | ---: |
| 5 | 16 | 12 |
| 6 | 65 | 41 |
| 7 | 326 | 118 |
| 8 | 1,957 | 501 |
| 9 | 13,700 | 1,738 |
| 10 | 109,601 | 8,227 |

## 2. 有限有理参数相图

先研究三个指标：

$$C_{\alpha,\beta,\gamma}(w) =\alpha M_w+\beta C_w+\gamma P_w,$$

并限制

$$\alpha,\beta,\gamma\ge0, \qquad \alpha+\beta+\gamma=1.$$

对任意两个候选 `u,v`，`u` 不比 `v` 贵的条件是一个有理线性半空间：

$$\alpha(M_u-M_v) +\beta(C_u-C_v) +\gamma(P_u-P_v) \le0.$$

一个 word 的最优区域是有限多个半空间与权重单纯形的交。因此：

$$\boxed{ \text{固定 }n\text{ 时，非负权重空间被划分成有限个精确有理多面体区域，} \text{每个区域对应一个或一组全局最优 gap words。} }$$

新增工具 [shell_sort_pareto.py](../../tools/shell_sort_pareto.py) 使用 `Fraction` 做精确二维半平面裁剪，不用浮点数判断临界边界。相图坐标取 `(beta,gamma)`，并令 `alpha=1-beta-gamma`。

## 3. `n=8` 的完整 Pareto 数据

默认对全部 `501` 个 closure-active sorting words：

| 统计量 | 精确值 |
| --- | ---: |
| Closure-active sorting words | 501 |
| 不同四维成本向量数 | 501 |
| `(moves, comparisons, scan, passes)` Pareto 向量数 | 32 |
| `(moves, comparisons, passes)` Pareto 向量数 | 30 |
| 三权重单纯形中的 full-dimensional 最优区域数 | 16 |
| 只在低维边界最优、没有二维内部的向量数 | 0 |

16 个区域的精确有理面积之和为

$$\frac12,$$

恰好等于归一化权重三角形的面积。这是对半空间方向、裁剪算法和区域覆盖的一项独立一致性检查。

作为回归，使用 `--include-closure-noops` 恢复原来的 1,957 个安全候选后，仍得到完全相同的 32 个四维 Pareto vectors、30 个三指标 Pareto vectors、16 个相区和两条轴向相变链。因此 reduction 只删除严格被支配路径，没有改变旧结论。

完整 JSON 输出包含每个区域的：

- 全局最优 word；
- 四项成本；
- 精确有理顶点 `(alpha,beta,gamma)`；
- 精确区域面积；
- 同一成本向量对应的全部 words。

## 4. move + pass penalty 的精确相变链

令比较权重为零，并把目标写成

$$M_w+\rho P_w, \qquad \rho\ge0.$$

`n=8` 的完整下包络为：

| pass penalty `rho` | 全局最优代表 | passes | 期望 moves |
| --- | --- | ---: | ---: |
| `0 <= rho <= 1/70` | `(7,5,4,6,3,2,1)` | 7 | `697/105` |
| `1/70 <= rho <= 23/210` | `(7,5,4,3,2,1)` | 6 | `1397/210` |
| `23/210 <= rho <= 41/105` | `(6,4,3,2,1)` | 5 | `142/21` |
| `41/105 <= rho <= 22/35` | `(5,3,2,1)` | 4 | `751/105` |
| `22/35 <= rho <= 277/210` | `(5,2,1)` | 3 | `817/105` |
| `277/210 <= rho <= 49/10` | `(3,1)` | 2 | `91/10` |
| `rho >= 49/10` | `(1)` | 1 | `14` |

在临界值上相邻两行并列最优；表中的区间端点应理解为相图边界，而不是唯一归属。

这条链定量解释了 move-only 偏差：只要一次 pass 的固定代价从零增加到 `1/70` 以上，使用全部七个 gaps 的最优 word 就立即让位给六-pass word；penalty 继续增大时，最优 support 逐级变稀疏。

## 5. comparisons + pass penalty 的相图切片

令移动权重为零，目标写成

$$C_w+\rho P_w.$$

完整下包络只有两段：

| pass penalty `rho` | 全局最优代表 | passes | 期望 comparisons |
| --- | --- | ---: | ---: |
| `0 <= rho <= 113/60` | `(5,1)` | 2 | `2923/168` |
| `rho >= 113/60` | `(1)` | 1 | `5399/280` |

所以 comparisons-only 的最优解不是直接 insertion sort，而是先执行 gap `5`；但第三个及更多 passes 带来的额外比较已经超过它们减少最终比较数的收益。

## 6. 经典序列在相图中的位置

一些关键 `n=8` words 的三指标为：

| word / 序列 | 期望 moves | 期望 comparisons | passes | 是否有 full-dimensional 最优区 |
| --- | ---: | ---: | ---: | --- |
| move-optimal `(7,5,4,6,3,2,1)` | `697/105` | `25769/840` | 7 | 是 |
| Pratt `(6,4,3,2,1)` | `142/21` | `22571/840` | 5 | 是 |
| Hibbard `(7,3,1)` | `42/5` | `557/30` | 3 | 是 |
| direct `(1)` | `14` | `5399/280` | 1 | 是 |
| Shell `(4,2,1)` | `874/105` | `4583/210` | 3 | 否，被支配 |

Shell 的 `n=8` 截断 word 被 `(5,3,1)` 在四项指标上同时严格改进或保持：

| word | moves | comparisons | scan | passes |
| --- | ---: | ---: | ---: | ---: |
| `(4,2,1)` | `874/105` | `4583/210` | 17 | 3 |
| `(5,3,1)` | `49/6` | `16687/840` | 15 | 3 |

因此无论给四项指标怎样的非负权重，`(4,2,1)` 都不可能在这个有限 `n` 模型中成为严格全局最优。相反，Pratt 和 Hibbard 虽然不是 move-only 最优，却各自拥有非空二维权重区域。

## 7. 两个局部 gap 排序原则都失败

全局最优样本常把 `n-1` 放在前面、把 `2` 放在最终 `1` 前面，但相应的局部交换引理是假的。

### 把 gap `2` 推迟到最终 `1` 前

最小反例在 `n=6`：

$$(3,2,5,1) \longrightarrow (3,5,2,1).$$

均匀期望移动的共同分母为 `720`，分子从

$$3288$$

增加到

$$3384.$$

### 把最大 gap 推到开头

最小反例在 `n=7`：

$$(5,4,3,6,1) \longrightarrow (6,5,4,3,1).$$

共同分母为 `5040`，分子从

$$28992$$

增加到

$$29400.$$

完整搜索检查了所有更小 `n` 的不重复有序子集。于是不能依靠 adjacent-exchange、冒泡最大 gap 向左或把 gap `2` 向右的简单排序证明建立最优次序。若“至少存在一个最优解以 `n-1` 开头、以 `(2,1)` 结尾”继续在更大样本成立，它也需要全局而非局部交换结构。

## 8. 下一步

当前相图先使用 `(moves,comparisons,passes)`，同时输出四维 Pareto frontier。下一步可以逐层增加：

- scan 权重 `delta S_w`，得到四权重三维多面体复形；
- 距离加权移动 `sum d(h)*moves_h`；
- 成功比较与失败比较的不同权重；
- 缓存线大小、跨页和向量化近似；
- 非均匀输入分布下的概率商状态；
- worst-case 成本函数的 Pareto 标签，而不只保存期望标量。

参数相图比选择一组任意常数更可复核：任何具体机器成本模型只需落入某个区域，就能直接读取对应的全局最优有限 `n` gap word。

## 9. 复现

```powershell
$env:PYTHONDONTWRITEBYTECODE='1'
python tools/shell_sort_pareto.py --n 4
python tools/shell_sort_pareto.py --n 8 --check-local-relocations
python tools/shell_sort_pareto.py --n 8 --include-closure-noops
```

默认输出使用 501 条 closure-active paths；`--include-closure-noops` 恢复 1,957 条旧候选，用于交叉验证 reduction 前后 Pareto frontier 与相图不变。`n=8` 输出包含 32 个四维 Pareto vectors 和 16 个完整有理相区，内容较长；轴向切片也会单独输出为 `move_plus_pass_penalty_slice` 与 `comparison_plus_pass_penalty_slice`。
`--check-local-relocations` 会对所有更小 `n` 和全部不重复有序子集进行搜索，复现本篇两个最小局部换位反例。

后续 [20-n9-exact-pareto-phase-diagram.md](20-n9-exact-pareto-phase-diagram.md) 使用紧凑 C++ 后端把同一精确模型推进到 `n=9`：1,738 条 closure-active words 给出 48 个四指标 Pareto vectors 和 20 个正面积参数相区。
