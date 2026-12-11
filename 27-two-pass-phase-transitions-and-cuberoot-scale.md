# 突破二十二：两趟最优 gap 的非单调相变与立方根尺度

第 26 篇使任意两趟 word `(h,1)` 的期望 comparisons 可以被精确、多项式时间计算。本篇用该公式扫描有限规模，并重新推导连续渐近模型。结果同时否定两个自然猜测：最佳链高度并不单调增加；由粗略 `n^2/h+nh` 得到的 `sqrt(n)` gap 尺度也不符合精确结构。正确的两链涨落项指向 `n^(1/3)` gap 和 `n^(5/3)` comparisons。

这里记录的是当时的结论等级：`n<=1000` 的列出点和 `n<=300` 的完整扫描是精确有限结果；`h=Theta(n^(1/3))` 窗口中的主项来自 order-statistic/Brownian-bridge 渐近；本篇写作时全局最优整数 gap 的比值收敛仍是猜想。第 28 篇随后利用经典统一 pass 估计和全区间链对下界完成了证明，因此应以第 28 篇的定理状态为准。

## 1. 链高度相变不是单调的

定义全部两趟 words 中的最小 gap

$$h_2^*(n) =\min\mathrm{arg}\,\min_{2\le h<n}C(n,h),$$

以及相应最大链高度

$$Q^*(n)=\left\lceil\frac{n}{h_2^*(n)}\right\rceil.$$

精确扫描立即给出最小的回跳：

$$Q^*(14)=4, \qquad Q^*(15)=3.$$

具体 gaps 为

$$h_2^*(14)=4, \qquad h_2^*(15)=6.$$

所以“高度三保持最优一段时间，然后永久进入高度四”的简单 phase picture 是假的：

$$\boxed{Q^*(n)\text{ 不是 }n\text{ 的单调函数。}}$$

最佳 gap 本身更早就出现下降：

$$h_2^*(9)=6, \qquad h_2^*(10)=4.$$

到 `n=300`，这种回跳仍频繁存在。其直接来源是

$$n=qh+s$$

中的余数 `s`：改变 `n` 或 `h` 会同时改变长链数量、短链数量、record 修正和每类 interleaving 的权重。因而 phase 不应按单个链高度组织成永久区间，而应视为带明显算术锯齿的下包络。

## 2. 为什么剩余 inversions 不是简单的 `Theta(nh)`

先考虑两条等长链，每条长度为 `L`，且第一条链的 residue 在第二条之前。物理输出的来源词是固定交替词

$$w_0=ABAB\cdots AB.$$

按值合并两条链后得到一个均匀随机的、含 `L` 个 `A` 和 `L` 个 `B` 的词 `W`。两条链对最终 inversion 数的贡献，恰好等于 `w_0` 与 `W` 之间的二元 Kendall 距离。

若 `U_i` 是随机词中第 `i` 个 `A` 的位置，则二元词的 Kendall 距离还可写成

$$D_L=\sum_{i=1}^{L}|U_i-(2i-1)|.$$

`U_i` 是从 `{1,...,2L}` 中均匀选取 `L` 个位置后的第 `i` 个次序统计量。对 `i/L->x`，标准有限总体 order-statistic CLT 给出

$$\frac{U_i-2i}{\sqrt{2Lx(1-x)}} \Longrightarrow N(0,1).$$

结合一致可积性和 Riemann sum，得到

$$\begin{aligned} \mathbb E[D_L] &\sim L^{3/2} \int_0^1 2\sqrt{\frac{x(1-x)}{\pi}}\,dx\\ &= \boxed{\frac{\sqrt\pi}{4}L^{3/2}}. \end{aligned}$$

链长相差一只改变低阶 `O(L)` 项。固定 `h` 时共有约 `h^2/2` 对链，而平衡链长约为 `L=n/h`，所以在 `h->infinity`、`n/h->infinity` 的平衡窗口中，

$$\boxed{ \mathbb E[\mathrm{inv}(XF_h)] \sim \frac{\sqrt\pi}{8} n^{3/2}h^{1/2}. }$$

关键是 `h^(1/2)` 而不是 `h`。它来自随机 interleaving 相对确定性对角线的 Brownian-bridge 横向涨落。

## 3. 两趟成本的主项

第一趟 comparison 公式给出

$$\mathbb E[\chi_h(X)] =\frac{n^2}{4h}+O(n+h\log(n/h)).$$

最终 gap-1 pass 的 record 修正 `n-E[R]` 至多是 `O(n)`。因此在

$$h\asymp n^{1/3}$$

的窗口中，总期望具有主项

$$\boxed{ C(n,h) =\frac{n^2}{4h} +\frac{\sqrt\pi}{8}n^{3/2}h^{1/2} +o(n^{5/3}). }$$

令 `h=c n^(1/3)`，则

$$\frac{C(n,h)}{n^{5/3}} \longrightarrow \phi(c) =\frac1{4c}+\frac{\sqrt\pi}{8}\sqrt c.$$

连续函数 `phi` 的唯一极小点为

$$\boxed{ c_*=\left(\frac{16}{\pi}\right)^{1/3} \approx1.7205080277. }$$

对应的最小主项常数为

$$\boxed{ \phi(c_*) =\frac{3}{4c_*} =\frac34\left(\frac\pi{16}\right)^{1/3} \approx0.4359177568. }$$

因此连续渐近模型预测

$$h_2^*(n)\approx 1.7205080277\,n^{1/3},$$

而不是 `Theta(sqrt(n))`。

## 4. 精确有限数据

全部成本都以有理数精确计算，只有下表的归一化显示转成浮点数：

| `n` | 精确最佳 gap | 最大链高 | `h/n^(1/3)` | `C/n^(5/3)` |
| ---: | ---: | ---: | ---: | ---: |
| 100 | 8 | 13 | 1.723548 | 0.467591 |
| 300 | 11 | 28 | 1.643182 | 0.446130 |
| 500 | 13 | 39 | 1.637897 | 0.440246 |
| 1000 | 16 | 63 | 1.600000 | 0.435664 |

整数 gap 和 `n mod h` 造成的锯齿使 `h/n^(1/3)` 不会单调靠近预测常数；当前范围还不足以把比值收敛当作定理。相比之下，归一化最优成本已经非常接近主项常数 `0.435918`。

因此当前最严谨的总结是：

$$\boxed{ \begin{aligned} &\text{精确数据否定了单调链高 phase；}\\ &h\asymp n^{1/3}\text{ 窗口的成本主项可由两链涨落导出；}\\ &h_2^*(n)/n^{1/3}\to c_*\text{ 仍需全局一致误差界。} \end{aligned} }$$

## 5. 待证明的全局版本

要把局部窗口展开升级为全局 argmin 定理，需要补齐两类一致估计：

1. 对所有可能成为最优的 `h`，给两链 Kendall 距离渐近一个关于 `h` 一致的误差界；
2. 用上下界排除 `h=o(n^(1/3))` 和 `h=omega(n^(1/3))` 的 gap，使最优解必然落入紧的立方根窗口。

若这两步完成，就可严格推出

$$\frac{h_2^*(n)}{n^{1/3}} \longrightarrow \left(\frac{16}{\pi}\right)^{1/3}$$

以及

$$\min_h C(n,h) \sim \frac34\left(\frac\pi{16}\right)^{1/3}n^{5/3}.$$

本篇在完成之前把它们列为由精确公式和局部渐近强烈支持的主猜想；缺失步骤现已在第 28 篇补齐。

## 6. 文献边界

这一路线与经典固定增量数 Shellsort 平均分析很可能重叠。本轮元数据检索直接命中：

- M. A. Weiss, “Shellsort with a Constant Number of Increments”, 1996；
- Marcin Ciura, “Best Increments for the Average Case of Shellsort”, 2001；
- Andrew C.-C. Yao, “An Analysis of (h, k, 1)-Shellsort”, 1980；
- Svante Janson and Donald E. Knuth, “Shellsort with Three Increments”, 1997。

后续已经取得并阅读全文。核查结果是：Yao 1980 已证明均匀 `h`-ordered 输出，并在固定 `h` 下得到随机二有序涨落；Janson–Knuth 1997 Theorem 2、式 (9.2) 给出了完成一致窗口分析所需的统一误差；Weiss 1996 研究固定趟数最坏情况；Ciura 2001 研究实用多-gap 序列的平均 comparisons。详细逐项归属见第 28 篇。不能把 `n^(5/3)` 阶、均匀输出或两链涨落称为本项目首次发现。

## 7. 复现

完整精确扫描到 `n=300`：

```powershell
$env:PYTHONDONTWRITEBYTECODE='1'

python tools\shell_sort_general_two_pass.py `
    --minimum-n 4 `
    --maximum-n 300 `
    --direct-check-through 10 `
    --checkpoint-n 10,20,50,100,200,300 `
    --summary-only
```

单独检查较大规模仍会精确扫描全部 gaps：

```powershell
python tools\shell_sort_general_two_pass.py `
    --minimum-n 500 `
    --maximum-n 500 `
    --direct-check-through 0 `
    --checkpoint-n 500 `
    --summary-only
```

`n=1000` 的全 gap 精确扫描约需两分钟；它得到唯一最佳 gap `16`，没有使用候选窗口剪枝。
