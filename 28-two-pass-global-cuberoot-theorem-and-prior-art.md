# 突破二十三：两趟 Shellsort 的全局立方根最优定理

第 27 篇在立方根窗口内得到成本主项，但尚未证明全局最优 gap 一定进入该窗口。本篇补上这一缺口。证明由三部分组成：第一趟 comparison 成本排除过小 gap；同长度 residue-chain 对的随机 interleaving 下界排除全部过大 gap；Janson–Knuth 的统一误差式在剩余紧窗口内给出一致收敛。于是离散最优 gap 的 argmin 收敛成为定理，而不再是有限扫描支持的猜想。

文献归属必须同时说明：均匀 `h`-ordered 输出、随机二有序排列的 `L^(3/2)` 渐近，以及本证明使用的统一 pass 估计都来自经典工作。本文的新工作是把精确标准元素比较口径、全局定位与 argmin consistency 拼合成一个明确的最优-gap 定理。我们在本轮取得的四篇全文中没有找到下述最优 gap 与常数被明确陈述，但这不等于完整文献范围内的首次性证明。

## 1. 模型与主定理

令 `X` 是 `S_n` 上的均匀随机排列，`F_h` 是一次标准 gapped insertion `h`-sort。记

$$C(n,h) =\mathbb E[\chi_h(X)+\chi_1(XF_h)], \qquad 2\le h<n,$$

其中 `chi` 只计元素之间的比较，不计循环边界测试。取最小的最优整数 gap：

$$h_2^*(n) =\min\mathrm{arg}\,\min_{2\le h<n}C(n,h).$$

则有：

$$\boxed{ \frac{h_2^*(n)}{n^{1/3}} \longrightarrow c_*=\left(\frac{16}{\pi}\right)^{1/3} }$$

以及

$$\boxed{ \frac{\min_{2\le h<n}C(n,h)}{n^{5/3}} \longrightarrow \frac{3}{4c_*} =\frac34\left(\frac{\pi}{16}\right)^{1/3}. }$$

数值上，

$$c_*\approx1.7205080277, \qquad \frac{3}{4c_*}\approx0.4359177568.$$

这一定理允许 `n mod h`、长短链数量和最优链高在有限规模上发生锯齿或回跳；它断言的是归一化全局最优解的极限。

## 2. 精确成本分解

第 `r` 条模 `h` 链长度记为

$$\ell_r=1+\left\lfloor\frac{n-1-r}{h}\right\rfloor.$$

第一趟标准 insertion 元素 comparisons 的精确期望为

$$A(n,h) =\sum_{r=0}^{h-1} \left( \frac{\ell_r(\ell_r-1)}4 +\ell_r-H_{\ell_r} \right).$$

令

$$I(n,h)=\mathbb E[\mathrm{inv}(XF_h)], \qquad R(n,h)=\mathbb E[R(XF_h)],$$

其中右侧的 `R` 是 left-to-right minima 数。最终 insertion pass 满足 `cmp=inv+n-R`，故

$$\boxed{ C(n,h)=A(n,h)+I(n,h)+n-R(n,h). }$$

显然 `0<=R(n,h)<=h<n`，所以 record correction 是非负的 `O(n)` 项；它会改变精确有限最优 gap，却不改变本篇的 `n^(5/3)` 主阶。

## 3. 第一趟的一致估计与小 gap 排除

若 `n=qh+s`、`0<=s<h`，则

$$\sum_r\ell_r^2 =s(q+1)^2+(h-s)q^2 =\frac{n^2}{h}+s\left(1-\frac{s}{h}\right).$$

因此

$$A(n,h) =\frac{n^2}{4h} +O\!\left(n+h\log\left(1+\frac nh\right)\right)$$

一致成立。另一方面，`H_ell<=ell` 与 Cauchy–Schwarz 给出无需渐近的下界

$$\boxed{ A(n,h)\ge\frac{n^2}{4h}-\frac n4. }$$

取任意固定 `epsilon>0`。若

$$h\le\varepsilon n^{1/3},$$

则

$$C(n,h)\ge A(n,h) \ge \left(\frac1{4\varepsilon}-o(1)\right)n^{5/3}.$$

只要 `epsilon` 足够小，这就严格差于在 `h` 取常数倍 `n^(1/3)` 时可达到的成本。因此全局最优 gap 不可能落入任意足够小的立方根倍数以下。

## 4. 同长度链对下界与大 gap 排除

这是全局证明中不依赖渐近误差符号的关键一步。

考虑两条长度同为 `L` 的 residue chains。它们在物理位置中交替出现，而它们的值合并后形成一个均匀随机的、含 `L` 个 `A` 和 `L` 个 `B` 的 interleaving。两链之间的期望 inversions 等于固定交替词与该随机词的二元 Kendall 距离。Hunt–Knuth 的精确式为

$$D_L =\frac{L\,2^{2L-2}}{\binom{2L}{L}},$$

从而

$$D_L =\frac{\sqrt\pi}{4}L^{3/2}+O(L^{1/2}).$$

特别地，存在与 `L` 无关的常数 `d>0`，使全部 `L>=1` 都满足

$$D_L\ge dL^{3/2}.$$

`h` 条链只有 `floor(n/h)` 与 `ceil(n/h)` 两种长度，所以至少有一类包含 `h/2` 条同长度链。对 `h>=4`，该类含有至少 `h^2/16` 个无序链对。其链长 `L` 满足

$$L\ge\left\lfloor\frac nh\right\rfloor \ge\frac{n}{2h}.$$

只保留这些非负的链对贡献，便得到某个绝对常数 `a>0`，使

$$\boxed{ I(n,h)\ge a n^{3/2}\sqrt h \qquad(4\le h<n). }$$

因此若

$$h\ge M n^{1/3},$$

则

$$C(n,h)\ge I(n,h) \ge a\sqrt M\,n^{5/3}.$$

取 `M` 足够大，就能排除全部过大 gap，包括 `h` 与 `n` 同阶的区域。固定的 `h=2,3` 在 `n` 足够大时已经包含在上一节的小-gap 区间中。

## 5. 全局最优 gap 的紧性

取

$$h_0(n)=\left\lfloor c_*n^{1/3}\right\rceil.$$

下一节的一致公式特别给出某个固定 `B`，使充分大 `n` 时

$$C(n,h_0(n))\le Bn^{5/3}.$$

先取 `epsilon` 足够小，使 `1/(4epsilon)>B+1`；再取 `M` 足够大，使 `a sqrt(M)>B+1`。前两节的下界便推出

$$\boxed{ \varepsilon n^{1/3} \le h_2^*(n) \le M n^{1/3} }$$

对充分大 `n` 成立。这就是第 27 篇缺少的全局 localization。

## 6. 紧窗口内的一致渐近

Yao 1980 对固定 `h` 给出了两趟剩余 inversions 的渐近。Janson–Knuth 1997 Theorem 2、式 (9.2) 把相应误差统一化。令其中 `c=g=1`，第二 pass 就是对 `h`-sorted 数组执行 gap `1`，所以

$$\boxed{ I(n,h) =\frac{\sqrt\pi}{8} \frac{h-1}{\sqrt h}\,n^{3/2} +O(hn), }$$

且 `O` 常数不依赖 `h,n`。

结合第一趟估计和 record correction，在

$$\varepsilon n^{1/3}\le h\le Mn^{1/3}$$

上一致得到

$$C(n,h) =\frac{n^2}{4h} +\frac{\sqrt\pi}{8}n^{3/2}\sqrt h +O(nh) +o(n^{5/3}).$$

这里 `hn=O(n^(4/3))=o(n^(5/3))`。更准确地，若

$$c_h=\frac{h}{n^{1/3}}, \qquad \phi(c)=\frac1{4c}+\frac{\sqrt\pi}{8}\sqrt c,$$

则

$$\boxed{ \sup_{\varepsilon n^{1/3}\le h\le Mn^{1/3}} \left| \frac{C(n,h)}{n^{5/3}}-\phi(c_h) \right| \longrightarrow0. }$$

## 7. Argmin consistency

函数

$$\phi(c)=\frac1{4c}+\frac{\sqrt\pi}{8}\sqrt c$$

在 `(0,infinity)` 上只有一个驻点。由

$$\phi'(c) =-\frac1{4c^2}+\frac{\sqrt\pi}{16\sqrt c}=0$$

得到唯一全局极小点

$$c_*^3=\frac{16}{\pi}.$$

由紧性，任取 `h_2^*(n)/n^(1/3)` 的收敛子列，其极限都在 `[epsilon,M]`。一致收敛与最优性说明该极限必须最小化 `phi`，故只能等于 `c_*`。于是整个序列收敛。再把最优 gap 代回一致成本式，得到

$$\phi(c_*) =\frac{3}{4c_*} =\frac34\left(\frac\pi{16}\right)^{1/3}.$$

这完成了两个主极限的证明。

## 8. Prior-art 对照

本轮实际阅读全文，而不是只核对元数据。结果如下：

| 项目 | 本项目使用或得到的结论 | 四篇全文中的覆盖情况 |
| --- | --- | --- |
| 成本口径 | 标准 insertion 元素 comparisons，含终止失败比较 | Ciura 2001 使用相同实用口径；Yao 与 Janson–Knuth 主要计 exchanges/inversions |
| `h`-sort 后均匀输出 | 等纤维、均匀 `h`-ordered permutation | Yao 1980 Lemma 0 已明确证明，不是新结果 |
| 两链 interleaving | 超几何有限式与 Kendall-distance 解释 | Hunt/Knuth 的随机 2-ordered 精确式由 Yao、Janson–Knuth 引用；Kendall 语言是解释性重述 |
| 任意有限 `(n,h)` comparison 公式 | 第 26 篇的超几何和，加上 harmonic record correction | 四篇中未找到相同的任意有限 `n,h` 标准-comparison 公式 |
| 统一剩余 inversion 式 | `sqrt(pi)/8 * (h-1)/sqrt(h) * n^(3/2) + O(hn)` | Janson–Knuth 1997 Theorem 2、式 (9.2) 已有，是本证明的经典输入 |
| 两趟 gap 阶 | `h_2^*(n)=Theta(n^(1/3))` | 可由上述经典 pass 式与本篇全局下界推出；四篇中未见明确 argmin 定理 |
| 最优 gap 常数 | `(16/pi)^(1/3)` | 四篇中未见明确陈述；本篇作为经典统一式的全局 comparison-optimal 推论给出 |
| 最小成本常数 | `3/4*(pi/16)^(1/3)` | 四篇中未见明确陈述，仍不据有限文献核查宣称世界首次 |
| 固定趟数背景 | 三趟/更多 gap 的平均或最坏界 | Yao 1980、Janson–Knuth 1997、Weiss 1996 已有大量结果 |
| 实用增量搜索 | 多 gap、有限样本、平均 comparisons | Ciura 2001 已有，并得到著名 Ciura 序列；这不是精确两趟 argmin |

Weiss 1996 研究固定趟数的最坏情况，三 increments `{1,ceil(n^(1/3)),ceil(n^(1/3))+1}` 得到 `O(n^(5/3))` 最坏界，但对象是三趟且成本与本篇不同。Yao 1980 的结尾明确说其一般 `(h,k,1)` 渐近把 `h,k` 视为固定整数；Janson–Knuth 才提供随参数统一的误差控制。Ciura 2001 用统计测试寻找实用多-gap 序列，不给本篇的精确有限公式或全局两趟定理。

## 9. 结论边界与下一步

现在可以严格写成：

$$\boxed{ \begin{aligned} &h_2^*(n)\sim(16/\pi)^{1/3}n^{1/3},\; &\min_hC(n,h)\sim\frac34(\pi/16)^{1/3}n^{5/3}. \end{aligned} }$$

不能写成“`n^(5/3)`、随机二有序涨落或均匀 `h`-sorted 输出均由本项目首次发现”。本篇已经满足退出两趟问题的理论条件；后续不再把主线投入商余锯齿扫描，而转向 `(h,k,1)` 中第二次排序造成的非均匀 fiber weights。
