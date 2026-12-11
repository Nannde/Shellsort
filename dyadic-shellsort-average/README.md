# 严格递减二进 Shellsort 的平均复杂度

**摘要。** 我们对每个数组长度 $N$ 定义一个与输入无关、支持集有限的随机增量序列分布：在每个二进尺度区间 $[h,2h)$ 中均匀抽取 3 或 4 个互异奇数作为增量，按降序执行，最后执行增量 1。支持集中每条序列都严格递减。我们证明，对每个固定排列 $x\in S_N$，成功移位数、键比较数与扫描数之和的期望为 $O(N\log N)$。由此得到：存在只依赖 $N$ 的严格递减增量序列，使 Shellsort 在均匀随机排列上的平均代价为 $\Theta(N\log N)$。证明中唯一调用的专门外部结果是 Montgomery–Vaughan 大筛定理。

## 目录

1. [引言](01-introduction.md)
2. [模型、算法与量词](02-preliminaries.md)
3. [二元几何、参考漂移与真实移动费用](03-binary-geometry.md)
4. [Fourier 恒等式与受限大筛](04-fourier-large-sieve.md)
5. [条件抽样、动态好趟与加权势函数](05-conditional-drift.md)
6. [全尺寸主定理与精确常数](06-main-theorem.md)
7. [带守卫插入的实现引理](07-guarded-implementation.md)
8. [有限验证与讨论](08-verification-and-discussion.md)

## 代码

- `implementation/dyadic.py`：增量序列生成器与带计数的插入排序；
- `implementation/guarded_shellsort.hpp`、`implementation/guarded_example.cpp`：第 7 节的 C++ 实现与检验；
- `audits/`：第 8 节的有限验证与文档语法检查，`python audits/run_all.py --katex KATEX_PATH` 一次执行全部检查。
