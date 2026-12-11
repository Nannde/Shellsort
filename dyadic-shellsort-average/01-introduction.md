# 1. 引言

## 1.1 问题背景

经典 Shellsort 依次按增量 $g_1>g_2>\cdots>g_p=1$ 做完整插入排序，每一趟分别排好相应的同余链。最后的增量 1 保证全数组有序。增量的选择决定算法的复杂度。

Jiang、Li 与 Vitányi 给出 $p$ 趟 Shellsort 在均匀随机排列上的平均代价下界 $\Omega(pN^{1+1/p})$。该界在 $p=o(\log N)$ 时适用于移位数，在 $p=\Omega(\log N)$ 且 $p\le N/2$ 时由比较数给出。他们由此确定了达到平均 $O(N\log N)$ 所需的趟数 $p=\Theta(\log N)$，并提出是否存在达到这一量级的增量序列 [JLV00, Theorem 2 与结论]。本文证明，经典模型中存在严格递减的增量序列，使均匀随机排列上的平均计数代价为 $\Theta(N\log N)$。

## 1.2 主要结果

对每个长度 $N\ge2$，随机增量序列分布 $\mathcal R_{N,k}$ 独立于输入，参数 $k\in\{3,4\}$。对每个满足 $h\ge2$ 的二进尺度，从 $[h,2h)$ 中均匀抽取 $k$ 个互异奇数，候选不足时全取。组内按降序执行，组间将尺度减半并向下取整，最后执行增量 1（第 2 节）。支持集有限，每条序列都严格递减。

以成功移位数 $W$、键比较数 $C$ 和插入入口数 $B$（扫描数）之和 $\mathrm{TOTAL}=W+C+B$ 衡量代价。对所有 $N\ge2$ 和每个固定排列 $x\in S_N$，定理 6.2 给出

\[
\begin{aligned}
\mathbb{E}_w\mathrm{TOTAL}(w,x)
&\le2^{33}N\lceil\log_2N\rceil+2^{62}N&& (k=3),\\
\mathbb{E}_w\mathrm{TOTAL}(w,x)
&\le2^{32}N\lceil\log_2N\rceil+2^{60}N&& (k=4).
\end{aligned}
\]

交换对序列和输入取平均的次序，可从支持集中选出一条只依赖 $N$ 的固定序列 $w_N$。扫描数给出匹配的下界，因此 $w_N$ 在均匀随机排列上的平均 $\mathrm{TOTAL}$ 为 $\Theta(N\log N)$（推论 6.3）。

## 1.3 证明思路

证明以排列能量 $Q(x)=\sum_i(x_i-i)^2$ 为势函数。每完成一个高尺度组，期望能量降到下一尺度所需的上界，使每趟的期望移位数保持在线性量级。

1. **二元几何（第 3 节）。** 固定间距的二元逆序数随完整趟单调不增。结合相邻奇数生成的数值半群，可在固定参考尺度上得到单趟漂移。阈值恒等式把二元估计转为排列能量界，footrule 再把能量界转为移位数上界。
2. **Fourier 分解与受限大筛（第 4 节）。** 按本原分母分解趟后的二元矩。高分母贡献由 Montgomery–Vaughan 大筛控制，得到以二元偏差的矩和非零项数表示的上界。
3. **条件抽样下的漂移（第 5 节）。** 降序抽样的条件概率质量单调，据此控制各分母的整除概率。当剩余候选数达到门槛时应用单趟漂移，其余情形用能量单调性。加权势函数把两类估计合成为整组递推。
4. **全尺寸费用（第 6 节）。** 跨尺度归纳控制高尺度各趟，低尺度尾部共用一份逆序预算。移位、比较和扫描均计入总费用。

第 7 节给出保持比较与移位轨迹的带守卫实现，第 8 节记录精确验证的范围和实际性能的评估问题。

## 参考文献

- [JLV00] T. Jiang, M. Li, P. Vitányi. A lower bound on the average-case complexity of Shellsort. *Journal of the ACM* **47**(5) (2000), 905–911. [arXiv:cs/9906008](https://arxiv.org/abs/cs/9906008)
- [MV73] H. L. Montgomery, R. C. Vaughan. The large sieve. *Mathematika* **20** (1973), 119–134. [作者网站 PDF](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf)
