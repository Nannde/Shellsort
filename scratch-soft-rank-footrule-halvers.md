# Scratch：soft rank windows 与 Spearman-footrule halvers

状态：未编号 theorem-finding note；其 coercivity 二分已由
[第 74 篇](74-expander-apery-ratio-zero-soft-escape.md)的参数化 ratio-zero family
解决，随后
[第 75 篇](75-local-band-necessity-for-soft-footrule-scales.md)
证明每个成功尺度仍需 \(\Omega(\log H)\) 个 local-band gaps，并以
\(\Omega(\log^2N)\) pass lower bound 关闭 geometric cumulative-image route。
本 note 保留基础接口、exact evaluator 与发现过程，不改写成正式报告。

第 73 篇已经否定 maximum rank displacement

\[
D(x)=\max_v|\operatorname{pos}_x(v)-v|
\]

的 constant-width geometric halver flags。本 note 只尝试一个真正更软的
\(L^1\) 状态量：

\[
\boxed{
\mathcal F(x)
=
\sum_{v=0}^{N-1}
|\operatorname{pos}_x(v)-v|.
}
\]

本轮完成：

1. footrule-to-pass-cost bound；
2. 任意 gap-sort 下的 footrule monotonicity；
3. footrule 与全部 binary threshold dirtiness 的精确积分恒等式；
4. soft cumulative image sufficient theorem；
5. position-poset subset DP 的 exact \(\mathcal F_N^*(P)\) evaluator；
6. 全部小 additive closures 与既有 prefixes 的第一轮 exact diagnostic；
7. Apéry/Kunz data 与显式 height-extension diagnostic。

随后第 74 篇证明 universal constant coercivity

\[
\mathcal F_N^*(P)\ge c_0W_N(P;1)
\]

为假，并构造

\[
\mathcal F_{N_m}^*(P_m)/W_{N_m}(P_m;1)\to0
\]

的 expander--Apéry prefixes。本 note 中“当前”“未解决”均应按其原始
theorem-finding 时间点阅读；coercivity 结论以第 74 篇为准，最终 multiscale
路线结论以第 75 篇为准。

## 1. Footrule-to-pass-cost bound

记

\[
\delta_v(x)
=
|\operatorname{pos}_x(v)-v|,
\qquad
\mathcal F(x)=\sum_v\delta_v(x).
\]

考虑一个 \(h\)-chain inversion：

\[
i<j,
\qquad
j-i=qh,
\qquad
a=x_i>b=x_j.
\]

写

\[
\delta_a=|i-a|,
\qquad
\delta_b=|j-b|.
\]

由

\[
j-i
=
(j-b)+(b-a)+(a-i)
\]

以及 \(b-a<0\)，得到

\[
j-i
<
(j-b)+(a-i)
\le
|j-b|+|a-i|
=
\delta_b+\delta_a.
\]

因此

\[
\boxed{qh<\delta_a+\delta_b.}
\]

把该 inversion 收费给 \(\delta\) 较大的 endpoint；平局时使用任意固定规则。
若 endpoint \(v\) 收到费用，则另一个 endpoint 与它的物理距离严格小于

\[
\delta_v+\delta_{\rm other}
\le
2\delta_v.
\]

另一个 endpoint 必须位于同一个 \(h\)-residue chain。在 \(v\) 的左右两侧，
距离严格小于 \(2\delta_v\) 的同 residue positions 总数至多

\[
2\left\lfloor\frac{2\delta_v}{h}\right\rfloor
\le
\frac{4\delta_v}{h}.
\]

每个 inversion 只收费一次。因此对全部 values 求和：

\[
\boxed{
\kappa_h(x)
\le
\frac4h\sum_v\delta_v(x)
=
\frac{4\mathcal F(x)}h.
}
\]

所以

\[
\boxed{
\mathcal F(x)=O(Nh)
\Longrightarrow
\kappa_h(x)=O(N).
}
\]

标准 gapped insertion comparisons 满足

\[
\chi_h(x)
\le
\kappa_h(x)+N-h,
\]

故同样有

\[
\boxed{
\mathcal F(x)=O(Nh)
\Longrightarrow
\chi_h(x)=O(N).
}
\]

与 maximum-displacement 条件相比，这只要求平均 displacement 为 \(O(h)\)，
允许少数 elements 保持很大的 displacement。

## 2. Gap-sort 不增加 Spearman footrule

### 定理 2.1

对任意 permutation \(x\) 与任意 gap \(h\)，

\[
\boxed{
\mathcal F(F_hx)\le\mathcal F(x).
}
\]

### 证明

固定一条 \(h\)-chain，其物理 positions 为

\[
p_1<p_2<\cdots<p_\ell,
\]

当前 values 为

\[
a_1,\ldots,a_\ell.
\]

gap-sort 只是在同一组 positions 与同一组 values 之间重新匹配。对任意

\[
p<q,
\qquad
a>b,
\]

绝对值成本满足 Monge uncrossing inequality：

\[
|p-a|+|q-b|
\ge
|p-b|+|q-a|.
\]

所以每次把一个 value inversion \(a,b\) 交换成递增匹配都不会增加该 chain 的
绝对距离总和。反复 uncrossing 得到

\[
\sum_{r=1}^{\ell}
|p_r-a_r^\uparrow|
\le
\sum_{r=1}^{\ell}
|p_r-a_r|.
\]

不同 residue chains 的 positions 与 values 两两不交。对全部 chains 求和即得

\[
\mathcal F(F_hx)\le\mathcal F(x).
\]

\(\square\)

因此一个 block 内无论执行多少 gaps，footrule budget 都不会在 passes 间积累
额外 stability loss。

## 3. Footrule 是 binary threshold dirtiness 的积分

对

\[
0\le t<N-1
\]

定义 threshold word

\[
b_i^{(t)}
=
\mathbf 1_{\{x_i>t\}}.
\]

它有 \(m=t+1\) 个 zeros。定义该 threshold 的 misplaced mass

\[
E_t(x)
=
\#\{i\le t:x_i>t\}.
\]

由左右两侧 cardinality 守恒，

\[
E_t(x)
=
\#\{i>t:x_i\le t\}.
\]

### 定理 3.1

\[
\boxed{
\mathcal F(x)
=
2\sum_{t=0}^{N-2}E_t(x).
}
\]

### 证明

把位置 cut 放在 \(t\) 与 \(t+1\) 之间。一个 value \(v\) 从正确位置 \(v\)
移动到 \(\operatorname{pos}_x(v)\) 时，恰好跨越

\[
|\operatorname{pos}_x(v)-v|
\]

个 cuts。因此对所有 values 求和，\(\mathcal F(x)\) 等于所有 cuts 上跨越该
cut 的 elements 总数。

在 cut \(t\) 上，从右侧 ranks 移到左侧 positions 的 elements 数是 \(E_t(x)\)；
从左侧 ranks 移到右侧 positions 的数量由守恒也是 \(E_t(x)\)。所以该 cut
贡献 \(2E_t(x)\)。对全部 cuts 求和得证。 \(\square\)

于是

\[
\boxed{
\frac{\mathcal F(x)}2
}
\]

正是全部 binary thresholds 相对于各自正确分界点的 integrated dirtiness。
第 73 篇要求每个 threshold 的最远错误位置都受控；这里允许少数 thresholds
较脏，只控制总 misplaced mass。

## 4. Soft cumulative image radius

对 prefix gap set \(P\)，定义

\[
\boxed{
\mathcal F_N^*(P)
=
\max_{x\in\operatorname{Im}(T_P)}
\mathcal F(x).
}
\]

由 gap-order preservation 与 retraction theorem，

\[
\operatorname{Im}(T_P)
=
\operatorname{Fix}(T_P)
=
\mathcal H_P.
\]

所以

\[
\mathcal F_N^*(P)
=
\max_{x\in\mathcal H_P}\mathcal F(x).
\]

新 block \(G\) 对共同像仍是满射：

\[
T_G:\mathcal H_P\longrightarrow\mathcal H_{P\cup G}.
\]

因此 previous guards 的 reachability 问题仍被精确消除；但第 73 篇的
maximum-hole obstruction 不再自动致命。

若 \(d>0\) 是 closure hole，第 73 篇的 fixed witness 满足

\[
y_0>y_d.
\]

写 \(a=y_0\)、\(b=y_d\)。已有证明给出

\[
|0-a|+|d-b|>d.
\]

由于 footrule 是整数，

\[
\boxed{
\mathcal F_N^*(P)\ge d+1.
}
\]

取最大 hole \(L_N(P)\)：

\[
\boxed{
L_N(P)>0
\Longrightarrow
\mathcal F_N^*(P)\ge L_N(P)+1.
}
\]

但 soft scale \(H\) 允许的预算是 \(O(NH)\)。即使 \(L_N(P)=\Theta(N)\)，
单个 hole 只强迫 \(\Theta(N)\) footrule；当 \(H\to\infty\) 时仍可能被预算
\(\Theta(NH)\) 吸收。要否定 soft route，必须让许多 translated incomparable
pairs 在同一个 fixed permutation 中同时贡献 displacement mass。

## 5. 与 weighted closure holes 的已知上界

定义 gap \(1\) 的 physical weighted hole mass

\[
W_N(P;1)
=
\sum_{\substack{1\le d<N\\d\notin C_N(P)}}(N-d).
\]

任意 prefix-fixed permutation \(x\) 的 inversion distance 必须是 closure hole，
所以

\[
\operatorname{inv}(x)
\le
W_N(P;1).
\]

经典 Kendall–Spearman inequality 给出

\[
\operatorname{inv}(x)
\le
\mathcal F(x)
\le
2\operatorname{inv}(x).
\]

因此

\[
\boxed{
\mathcal F_N^*(P)
\le
2W_N(P;1).
}
\]

当前解析区间是

\[
\boxed{
L_N(P)+1
\le
\mathcal F_N^*(P)
\le
2W_N(P;1)
}
\]

（左侧只在 \(L_N(P)>0\) 时调用）。

真正的新问题是：对 additive-closure position posets，\(\mathcal F_N^*(P)\)
在渐近上更接近 maximum hole，还是更接近 total weighted hole mass？

## 6. Soft multiscale sufficient theorem

### 定理 6.1

固定常数

\[
A,b,c,C,\rho_-,\rho_+>0,
\qquad
1<\rho_-\le\rho_+.
\]

假设对每个 \(N\) 存在 scales

\[
H_0>H_1>\cdots>H_K,
\qquad
H_K=O(1),
\qquad
K=O(\log N),
\]

满足

\[
\frac{H_{k-1}}{\rho_+}
\le
H_k
\le
\frac{H_{k-1}}{\rho_-}.
\]

每层 block \(\mathcal G_k\) 至多含 \(b\) 个 gaps，每个 gap 满足

\[
cH_k\le g\le CH_k,
\]

全部 blocks 连接成合法严格递减 schedule。令累计 prefix 为

\[
P_k
=
\mathcal G_1\cup\cdots\cup\mathcal G_k.
\]

若每层共同像满足

\[
\boxed{
\mathcal F_N^*(P_k)
\le
ANH_k,
}
\]

并且初始 scale 覆盖全部 permutations，则标准 Shellsort 的 worst-case moves 与
comparisons 都是 \(O(N\log N)\)。

### 证明

进入 block \(k\) 时，实际 state 属于 \(\mathcal H_{P_{k-1}}\)，所以

\[
\mathcal F(x)
\le
ANH_{k-1}.
\]

由定理 2.1，block 内此前 passes 不会增加 footrule。对任意
\(g\in\mathcal G_k\)，

\[
\begin{aligned}
\kappa_g(x)
&\le
\frac{4\mathcal F(x)}g\\
&\le
\frac{4ANH_{k-1}}{cH_k}\\
&\le
\frac{4A\rho_+}{c}N
=
O(N).
\end{aligned}
\]

每 pass comparisons 至多 \(\kappa_g+N\)，所以也是 \(O(N)\)。总 passes 数
为 \(O(\log N)\)。最后 \(H_K=O(1)\)，故最终 gap \(1\) 前

\[
\mathcal F(x)=O(N),
\]

最终 insertion pass 也只有 \(O(N)\) moves。求和得证。 \(\square\)

这给出唯一值得搜索的 soft construction target：

\[
\boxed{
\mathcal F_N^*(P_k)=O(NH_k)
\quad
\text{at every geometric scale}.
}
\]

## 7. Exact position-poset DP

prefix-fixed permutations 等价于 prefix position poset 的线性扩张。按 value
rank 从小到大构造扩张。若当前 order ideal 为 \(S\)，则下一个 value 是

\[
r=|S|.
\]

选择一个全部 predecessors 已在 \(S\) 中的位置 \(i\)，把 rank \(r\) 放到
位置 \(i\)，新增 footrule cost

\[
|i-r|.
\]

所以 exact recurrence 是

\[
\boxed{
\operatorname{DP}(S\cup\{i\})
=
\max\left(
\operatorname{DP}(S)+\left|i-|S|\right|
\right).
}
\]

终点满足

\[
\operatorname{DP}(\{0,\ldots,N-1\})
=
\mathcal F_N^*(P).
\]

保存 parent transition 即可重建 maximizing prefix-fixed permutation。复杂度为

\[
O(N2^N)
\]

time 与 \(O(2^N)\) memory。

现有工具的 prefix-audit mode 已加入：

- exact \(\mathcal F_N^*(P)\)；
- maximizing fixed permutation；
- exact threshold dirtiness profile；
- \(\mathcal F=2\sum_tE_t\) 检查；
- \(L_N(P)\)、\(W_N(P;1)\)、\(\mathcal F_N^*(P)\) 比较；
- maximum-hole footrule witness；
- \(\mathcal F_N^*(P)\le2W_N(P;1)\) 检查。

另加入 bounded soft-closure scan，只枚举 \(N\le12\) 的不同 truncated additive
closures，不搜索 multiscale schedules。

## 8. 全部小 additive closures 的第一轮诊断

对每个 \(2\le N\le12\)，枚举所有 gap subsets，按 truncated additive closure
去重，并对每个不同 closure 精确计算 \(\mathcal F_N^*(P)\)。总计

\[
378
\]

个不同 closures。

下表记录每个 \(N\) 中非满 closure 的最小两个 ratios；两列的 minimizer 可以不同。

| \(N\) | distinct closures | \(\min\mathcal F^*/W\) | \(\min\mathcal F^*/(NL)\) |
| ---: | ---: | ---: | ---: |
| 4 | 5 | \(6/5\) | \(1/2\) |
| 5 | 7 | \(6/7\) | \(2/5\) |
| 6 | 12 | \(8/9\) | \(1/3\) |
| 7 | 16 | \(4/5\) | \(1/3\) |
| 8 | 27 | \(14/17\) | \(2/7\) |
| 9 | 37 | \(10/13\) | \(2/7\) |
| 10 | 58 | \(10/13\) | \(4/15\) |
| 11 | 80 | \(30/41\) | \(26/99\) |
| 12 | 131 | \(36/49\) | \(3/11\) |

截至该窗口：

- 最小 \(\mathcal F^*/W\) 仍约为 \(0.73\)，没有接近 \(0\)；
- 最小 \(\mathcal F^*/(NL)\) 仍约为 \(0.27\)，而纯 maximum-hole 级别
  \(\mathcal F^*=\Theta(L)\) 会使该 ratio 只有 \(O(1/N)\)；
- maximizing threshold dirtiness 通常跨越多数 cuts，而非集中在一个 threshold。

这里 \(\mathcal F^*/W\) 可以大于 \(1\)，并不违反上界；已证明的统一关系是
\(\mathcal F^*\le2W\)，不是 \(\mathcal F^*\le W\)。

这些是有限 theorem-finding 信号，不是

\[
\mathcal F_N^*(P)
\ge
cW_N(P;1)
\]

的一般证明。特别地，有限窗口不能排除 ratio 在更大 \(N\) 上缓慢趋于 \(0\)。

## 9. 既有 prefixes 的 exact soft anatomy

第一轮只检查已有对象，不构造新 schedules。

| \(N\) | source / prefix gaps | \(L\) | \(W\) | \(\mathcal F^*\) | \(\mathcal F^*/W\) | \(\mathcal F^*/(NL)\) |
| ---: | --- | ---: | ---: | ---: | ---: | ---: |
| 12 | finite \((3,2)\) | 1 | 11 | 12 | \(12/11\) | \(1\) |
| 16 | finite \((4,3)\) | 5 | 40 | 30 | \(3/4\) | \(3/8\) |
| 16 | finite \((5,4,3)\) | 2 | 29 | 24 | \(24/29\) | \(3/4\) |
| 16 | Pratt prefix \((12,9,8,6,4,3,2)\) | 1 | 15 | 16 | \(16/15\) | \(1\) |
| 16 | Report 68 prefix \((15,12,8,5,2)\) | 3 | 28 | 30 | \(15/14\) | \(5/8\) |
| 16 | Report 69 prefix \((15,12,9,8,6,5,4,3,2)\) | 1 | 15 | 16 | \(16/15\) | \(1\) |
| 16 | Tokuda pre-\(1\) prefix \((9,4)\) | 15 | 86 | 74 | \(37/43\) | \(37/120\) |
| 16 | semigroup \((5,7)\) | 13 | 87 | 66 | \(22/29\) | \(33/104\) |
| 16 | semigroup \((4,7)\) | 13 | 79 | 64 | \(64/79\) | \(4/13\) |
| 16 | semigroup \((6,7)\) | 15 | 92 | 70 | \(35/46\) | \(7/24\) |

两个特别清楚的 maximizer patterns 是：

- prefix \((4,3)\) 的 dirtiness profile 为
  \[
  (1,1,\ldots,1),
  \]
  即全部 \(15\) 个 thresholds 同时非零；
- Tokuda pre-\(1\) prefix \((9,4)\) 的 profile 为
  \[
  (1,2,2,2,3,4,3,3,3,4,3,2,2,2,1),
  \]
  呈现跨全部 cuts 的 staircase，而不是单 hole spike。

Report 68 prefix \((15,12,8,5,2)\) 的 maximizing profile 同样是全部
thresholds 上的 \(1\)。这说明 simultaneous realizability 在有限窗口中确实可以
产生广泛 dirtiness；但尚未提炼出一般 Apéry-staircase theorem。

## 10. Exhaustive implementation validation

### 三个基础接口

对全部 \(N\le9\) 的 \(409{,}113\) 个 permutations，并对全部合法 gaps，共完成

\[
3{,}219{,}686
\]

个 gap checks。全部验证：

\[
\mathcal F(x)
=
2\sum_tE_t(x),
\]

\[
\operatorname{inv}(x)
\le
\mathcal F(x)
\le
2\operatorname{inv}(x),
\]

\[
\kappa_h(x)
\le
\frac{4\mathcal F(x)}h,
\]

以及

\[
\mathcal F(F_hx)\le\mathcal F(x).
\]

### Exact soft image DP

对全部 \(2\le N\le8\) 和全部 prefix gap subsets，共 \(254\) 个 sets：

- subset DP 的 \(\mathcal F_N^*(P)\) 与独立枚举全部 prefix-fixed permutations
  的 maximum 完全相等；
- maximizing witness 确实被全部 prefix gaps 固定；
- \(\mathcal F_N^*(P)\le2W_N(P;1)\)；
- 每个正最大 hole 都满足
  \[
  \mathcal F_N^*(P)\ge L_N(P)+1.
  \]

这些穷举只验证实现与边界；一般恒等式来自第 1–6 节的解析证明。

## 11. 第一轮信号与随后解决的二分

第一轮数据没有显示 footrule image radius 可以压到 maximum-hole 级别。相反，
\(\mathcal F^*/W\) 在所有测试 closures 中保持为明显正的常数量级，且 maximizing
dirtiness 往往分布在许多 thresholds。

有限数据本身不能据此宣布 soft route 失败。当时真正需要的是以下二分之一：一个
coefficient-independent simultaneous-realizability theorem，例如

\[
\mathcal F_N^*(P)
\ge
c\frac{W_N(P;1)}{\operatorname{polylog}N},
\]

或者构造一个可同时实现、具有足够 weighted mass 的 hole subset
\(\mathcal D'\)，使

\[
\mathcal F_N^*(P)
\ge
c\sum_{d\in\mathcal D'}(N-d).
\]

或一个明确的 ratio-zero family。完整 soft 正结果则仍需给出 cumulative flags
\(P_k\)，满足

\[
\mathcal F_N^*(P_k)
\le
ANH_k
\]

并同时满足 geometric scales、constant block width 和 \(O(\log N)\) 总 gaps。

第 74 篇随后完成了第二个分支。它用 \(O(\log m)\) 个同尺度 residues 构造 cyclic
small-bias Cayley graphs，证明全部 position-poset order ideals 的 residue-height
\(L^1\) 波动为 \(O(m)\)，但 Apéry genus 为

\[
\Omega\!\left(\frac{m\log m}{\log\log m}\right).
\]

在 \(N_m=2c(S_m)\) 上因此有

\[
\frac{\mathcal F_{N_m}^*(P_m)}{W_{N_m}(P_m;1)}
=
O\!\left(\frac{\log\log m}{\log m}\right)
\to0.
\]

这说明第一轮约 \(0.73\) 的 finite floor 没有渐近 coercivity 含义。

## 12. 第 74 篇门槛及其达成方式

预设门槛是以下两种结果之一：

1. 存在绝对常数 \(c_0>0\)，使全部 gcd-one prefixes 满足
   \(\mathcal F_N^*\ge c_0W_N\)，从而接回 weighted coercivity 与 sparse-tail
   obstruction；
2. 构造参数化 family，使 \(\mathcal F_N^*/W_N\to0\)，并解释 ratio collapse 的
   Apéry/Kunz mechanism。

[第 74 篇](74-expander-apery-ratio-zero-soft-escape.md)达到第二项，因此正式成篇。
它不是完整 schedule construction：每个 single-scale prefix 仍使用
\(O(\log m)\) 个 gaps，尚未满足 constant-width multiscale sufficient theorem。

有限 ratio table、单个 prefix 的 DP 公式、更多 \(N\) 或新的 footrule 坐标都不
达到门槛。

止损约束仍然有效：不因此进入 \(L^2\)、fractional powers、Orlicz norms 或
entropy-weighted displacement。第 75 篇已经证明第 74 篇 ratio-zero prefixes
不能嵌入总长 \(O(\log N)\) 的 geometric cumulative soft flag：每个内部尺度需要
\(\Omega(\log H)\) 个 local gaps，总计 \(\Omega(\log^2N)\)。

## 13. Reproduction

工具：

[shell_sort_arithmetic_halver_search.py](../../tools/shell_sort_arithmetic_halver_search.py)

全部 distinct closures through \(N=12\)：

    python -B tools\shell_sort_arithmetic_halver_search.py --soft-closure-scan-max-n 12

代表性 prefix audits：

    python -B tools\shell_sort_arithmetic_halver_search.py --prefix-audit 12,2,1,1,3,2 --prefix-audit 16,3,1,1,4,3 --prefix-audit 16,3,1,1,5,4,3

工具 SHA-256：

    C7AA9C1BA7CB9067D07AAA8ADF3F20460188CC1EAFCFCC279844018AE40F9DFE

## 14. 当前结论

已严格建立 soft route 的三个直接接口：

\[
\boxed{
\kappa_h(x)
\le
\frac{4\mathcal F(x)}h,
\qquad
\mathcal F(F_hx)\le\mathcal F(x),
\qquad
\mathcal F(x)=2\sum_tE_t(x).
}
\]

因此

\[
\boxed{
\mathcal F_N^*(P_k)=O(NH_k)
}
\]

的 geometric cumulative flag 会直接给出 worst-case \(O(N\log N)\)
Shellsort。

与第 73 篇不同，单个 maximum hole 不足以否定该目标。第一轮 exact data 看似接近
weighted-hole-mass behavior，但第 74 篇的 expander--Apéry family 严格证明
universal constant coercivity 为假：spectral expansion 可以把全部 threshold
dirtiness 同时压低，而 Cayley word distance 仍使 weighted hole mass 多出一个
发散因子。

因此本 scratch 的基础 sufficient theorem 仍有效，但第 74 篇否定 universal
coercivity 后，第 75 篇又证明任何实现该 sufficient theorem 的 geometric
cumulative flag 都需 \(\Omega(\log^2N)\) 个 passes。Soft cumulative-image route
至此关闭；不再把 finite staircase ratios 当作常数 coercivity 的证据，也不继续
新的 rank-potential 阶梯。
