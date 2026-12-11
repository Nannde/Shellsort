# 突破十六：`n=9` 的精确 Pareto 前沿与 20 区参数相图

Closure-active reduction 与紧凑 C++ 后端把四指标精确搜索从 `n=8` 推进到 `n=9`。本篇仍采用均匀随机排列、标准 gapped insertion moves/comparisons、scan work `n-h` 和 pass count 模型；所有期望值都由 `9!=362,880` 个排列上的整数和得到，参数相区全部使用有理数多边形裁剪，没有浮点判定。

## 1. 紧凑后端与 `n=8` 强回归

Python 原实现会为大量 prefixes 缓存长度 `n!` 的稠密 tuples，在 `n=9` 不再合适。新增的 [shell_sort_pareto_compact.cpp](../../tools/shell_sort_pareto_compact.cpp) 使用：

- `uint8_t[10]` 存放排列；
- Lehmer rank 把排列直接映射到 `[0,n!)`；
- 预计算每个 gap 的生成元、move cost 和 comparison cost；
- DFS 只保留当前递归深度上的 transformation 数组；
- 默认跳过 prefix closure 中已经生成的 no-op gaps；
- 以整数分子输出 Pareto frontiers。

先在 `n=8` 与 Python 全枚举逐项对照：

| 项目 | Python | compact C++ | 结果 |
| --- | ---: | ---: | --- |
| closure-active words | 501 | 501 | 相同 |
| distinct four-cost vectors | 501 | 501 | 相同 |
| 四指标 Pareto vectors | 32 | 32 | 相同 |
| `(moves,comparisons,passes)` Pareto vectors | 30 | 30 | 相同 |
| full-dimensional phase regions | 16 | 16 | 相同 |

不仅计数相同：32 个四指标向量及其代表 word 逐项相同；把 C++ frontier 送回 Python 有理几何代码后，16 个相区的全部顶点、面积以及两条 penalty slices 也逐项相同。

## 2. `n=9` 总体计数

完整结果为：

| 项目 | 精确值 |
| --- | ---: |
| permutations | 362,880 |
| 全部不重复 ordered subsets | 13,700 |
| closure-active sorting words | 1,738 |
| distinct four-cost vectors | 1,738 |
| 四指标 Pareto vectors | 48 |
| `(moves,comparisons,passes)` Pareto vectors | 45 |
| full-dimensional weight regions | 20 |
| boundary-only supported vectors | 0 |

因此 closure-active pruning 把 word 候选从 13,700 降到 1,738，减少约 `87.3%`。在这个规模上，每个 active word 恰好具有不同的四指标成本向量；这只是 `n=9` 的有限现象，`n=10` 已出现 8,227 个 active words 对应 8,208 个不同四指标向量。

## 3. Move-only 全局最优 word

当只最小化期望 insertion moves 时，全局最优 word 是

$$\boxed{(8,7,4,5,6,3,2,1)}$$

其 move numerator 为

$$2906496,$$

所以

$$\boxed{ \mathbb E[M]=\frac{2906496}{362880}=\frac{841}{105}. }$$

这个 word 使用全部 gaps，与 move-only 模型下“存在使用全部 gaps 的最优代表”定理一致。它以 `n-1=8` 开头并以 `(2,1)` 结束，但本结果仍不能证明该首尾模式对任意 `n` 成立；此前局部 adjacent-exchange 版本已经有反例。

## 4. 20 个 full-dimensional 最优相区

归一化非负权重

$$\alpha+\beta+\gamma=1, \qquad \alpha,\beta,\gamma\ge0,$$

并最小化

$$C_{\alpha,\beta,\gamma}(w) =\alpha\mathbb E[M_w] +\beta\mathbb E[C_w] +\gamma P_w.$$

45 个三指标 Pareto vectors 中，20 个拥有正面积最优区域，没有只在边界上被支持的 vector：

| 区域 | 期望 moves | 期望 comparisons | 最优代表 word | passes |
| ---: | ---: | ---: | --- | ---: |
| 1 | `841/105` | `16561/420` | `8,7,4,5,6,3,2,1` | 8 |
| 2 | `842/105` | `94429/2520` | `8,5,6,4,3,2,1` | 7 |
| 3 | `844/105` | `15331/420` | `8,7,4,5,3,2,1` | 7 |
| 4 | `170/21` | `1891/56` | `8,6,4,3,2,1` | 6 |
| 5 | `5251/630` | `83249/2520` | `6,4,3,2,1` | 5 |
| 6 | `59/7` | `4237/140` | `8,5,3,2,1` | 5 |
| 7 | `178/21` | `6241/210` | `8,6,3,2,1` | 5 |
| 8 | `26/3` | `13903/504` | `8,6,4,3,1` | 5 |
| 9 | `184/21` | `12389/420` | `5,3,2,1` | 4 |
| 10 | `397/45` | `590/21` | `7,3,2,1` | 4 |
| 11 | `188/21` | `22721/840` | `6,5,2,1` | 4 |
| 12 | `321/35` | `713/28` | `8,5,2,1` | 4 |
| 13 | `1013/105` | `2596/105` | `4,3,1` | 3 |
| 14 | `1054/105` | `28607/1260` | `7,3,1` | 3 |
| 15 | `2231/210` | `5585/252` | `7,4,1` | 3 |
| 16 | `173/15` | `54041/2520` | `8,5,1` | 3 |
| 17 | `117/10` | `671/30` | `3,1` | 2 |
| 18 | `59/5` | `6791/315` | `4,1` | 2 |
| 19 | `13` | `10729/504` | `6,1` | 2 |
| 20 | `18` | `60911/2520` | `1` | 1 |

完整 JSON 保存每个区域的精确有理顶点和面积。上表只列出较容易解释的成本与代表 word；相区不是按 passes 简单分层，同一个 pass count 可以出现多个不同 word，其胜出取决于 move/comparison tradeoff。

这些区域也说明“最优 word 必须以 `n-1` 开头”不是多指标模型的性质。例如 `6,4,3,2,1`、`5,3,2,1` 和 `4,3,1` 都在非空参数区域内全局最优。

## 5. Move 加 pass penalty 的精确相变链

令每个 pass 收费 `lambda>=0`，目标为

$$\mathbb E[M_w]+\lambda P_w.$$

精确下包络为：

| `lambda` 区间 | passes | 期望 moves | 最优 word |
| --- | ---: | ---: | --- |
| `[0,1/105]` | 8 | `841/105` | `8,7,4,5,6,3,2,1` |
| `[1/105,8/105]` | 7 | `842/105` | `8,5,6,4,3,2,1` |
| `[8/105,151/630]` | 6 | `170/21` | `8,6,4,3,2,1` |
| `[151/630,269/630]` | 5 | `5251/630` | `6,4,3,2,1` |
| `[269/630,31/35]` | 4 | `184/21` | `5,3,2,1` |
| `[31/35,431/210]` | 3 | `1013/105` | `4,3,1` |
| `[431/210,63/10]` | 2 | `117/10` | `3,1` |
| `[63/10,infinity)` | 1 | `18` | `1` |

表中临界点允许相邻两个 word 并列；半开/闭端点选择不改变下包络。

随着 pass penalty 增大，最优 pass 数依次从 8 降到 1，没有跳过中间整数。但具体 gaps 并非简单从 move-only word 逐个删除：例如五 pass 最优 `6,4,3,2,1` 不是七 pass 最优 `8,5,6,4,3,2,1` 的直接前后缀。

## 6. Comparison 加 pass penalty 的精确相变链

若目标改为

$$\mathbb E[C_w]+\lambda P_w,$$

只出现两个区间：

| `lambda` 区间 | passes | 期望 comparisons | 最优 word |
| --- | ---: | ---: | --- |
| `[0,173/60]` | 2 | `10729/504` | `6,1` |
| `[173/60,infinity)` | 1 | `60911/2520` | `1` |

纯 comparisons 模型并不偏爱全 gap word；在 `n=9`，先执行 gap `6` 再执行 gap `1` 已经比直接 insertion sort 少 comparisons。只有当每个额外 pass 的 penalty 达到 `173/60` 时，直接 gap `1` 才胜出。

## 7. 精确性边界

本篇结论严格限定在：

- 固定 `n=9`；
- 输入是均匀随机、元素互异的排列；
- moves 是各 gap chains 的 inversion 数；
- comparisons 使用标准 insertion loop 的元素比较公式；
- scan work 是 `n-h`；
- pass count 每次 pass 收费一次。

它给出该模型下的全局精确最优，不等于真实硬件时间的普适最优 gap。缓存、分支预测、向量化、写分配和 gap-dependent 移动距离都可能改变相图；这些指标可以作为新的 action observations 加入相同的 Pareto/Myhill–Nerode 框架。

## 8. 复现

```powershell
$env:PATH='C:\msys64\ucrt64\bin;' + $env:PATH
$env:PYTHONDONTWRITEBYTECODE='1'

& 'C:\msys64\ucrt64\bin\g++.exe' `
    -std=c++20 -O3 -Wall -Wextra -pedantic `
    tools\shell_sort_pareto_compact.cpp `
    -o build\shell_sort_pareto_compact.exe

build\shell_sort_pareto_compact.exe `
    --n 9 `
    --output build\shell-sort-pareto-n9.json

python tools\shell_sort_pareto.py `
    --compact-json build\shell-sort-pareto-n9.json `
    --output build\shell-sort-pareto-n9-phase.json
```

输出 JSON 中的 `moves_numerator` 与 `comparisons_numerator` 统一以 `9!` 为分母；Python 阶段使用 `Fraction` 对 Pareto-supported vectors 做精确半平面裁剪。

## 9. 结论

$$\boxed{ \begin{aligned} &n=9\text{ 的 1,738 条 closure-active words 已被精确穷举；}\\ &\text{四指标 Pareto frontier 有 48 个 vectors；}\\ &\text{三权重参数空间有 20 个正面积全局最优相区；}\\ &\text{move-only 全局最优 word 是 }(8,7,4,5,6,3,2,1). \end{aligned} }$$

这证明 closure-active/convex-geometry reduction 不只是结构语言：它与紧凑状态作用结合后，确实把有限 `n` 的全局最优 gap 搜索推进了一个完整规模。
