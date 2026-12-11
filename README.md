# 希尔排序研究手稿

本仓库收录作者使用多个 GPT 模型研究希尔排序（Shellsort）时形成的证明手稿及数学核验脚本。[manuscripts/](manuscripts/) 收录手稿和配套数学核验源码。下面是两项主要结果。

- **三趟希尔排序的全局渐近最优性。** 对均匀随机排列，在所有满足 $1<G<H<n$ 的三趟增量表 $(H,G,1)$ 中，确定最小平均键比较数的渐近主项及其常数。最优增量的尺度分别为 $\sqrt n$ 和 $n^{1/4}$。该结果已有 [Lean 4 形式化证明](https://github.com/Nannde/shellsort-three-pass-optimality)。
- **经典希尔排序的最优平均复杂度。** 对每个输入长度 $n$，存在一条在读入键之前确定、严格递减并以 $1$ 结尾的增量表，使标准希尔排序在均匀随机排列上的平均键比较数为 $\Theta(n\log n)$。证明先构造随机增量表，给出每个固定输入上的序列期望上界，再通过平均选出固定表。[dyadic-shellsort-average](manuscripts/dyadic-shellsort-average/README.md) 汇总了这一证明。

本研究最早可追溯至 2026 年 7 月 31 日。其中部分问题可能也已由后来公开的预印本证明。
