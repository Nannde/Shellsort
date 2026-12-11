# First-coprime transition adversary：首次 gcd-one pass 的真实轨道下界

第 70 篇处理最终 gap `1` 以前仍保留公共 position residue partition 的 schedules。
本篇把同一个 actual-orbit mechanism 推到它的自然终点：累计 gcd 第一次变成 `1`
的 pass。

主要结论不要求 `dg|n`。若

$$w=(h_1>\cdots>h_{j_*-1}>g>\cdots>1),$$

$$d=\gcd(h_1,\ldots,h_{j_*-1})\ge2, \qquad \gcd(d,g)=1,$$

则存在显式可构造的 residue-layered permutation，使所有 `g` 以前的 passes 零
moves，并使首次 coprime pass 满足

$$\boxed{ \kappa_g \ge \frac{n^2}{8g}-\frac n4. }$$

特别地，若 $$n\ge4g$$，则

$$\boxed{ \kappa_g\ge\frac{n^2}{16g}. }$$

所以任何 worst-case $$O(n\log n)$$ schedule family 的 first-coprime gap 必须满足

$$\boxed{ g=\Omega\!\left(\frac n{\log n}\right). }$$

这比只在 `n=dgm` 上计数更强，也真正完成了 residue obstruction 的 top-band
localization。证明研究标准 Shellsort 的真实 moves；不使用 closure holes、semigroup
genus 或逐 pass surrogate。

## 1. First-coprime transition

设 schedule 严格递减并以 `1` 结束：

$$w=(h_1>h_2>\cdots>h_p=1).$$

令 $$j_*$$ 是累计 gcd 第一次变成 `1` 的位置。写

$$d=\gcd(h_1,\ldots,h_{j_*-1})\ge2, \qquad g=h_{j_*}.$$

于是

$$d\mid h_j\quad(j<j_*), \qquad \gcd(d,g)=1.$$

第 70 篇的 late-gcd theorem 是特殊情形 $$g=1$$。本篇允许 gcd 在最终 pass
以前已经变成 `1`，但定量控制它第一次发生的物理尺度。

## 2. Residue-layered input

把位置按 residue modulo $$d$$ 分成

$$R_r=\{i:0\le i<n,\ i\equiv r\pmod d\}, \qquad 0\le r<d.$$

选择 residues 的一个 total order $$\pi$$。给每个 $$R_r$$ 分配一个与其他
residues 不相交的 consecutive value interval，使 block heights 按 $$\pi$$ 从高到
低排列；在每个 $$R_r$$ 内，values 随物理位置严格递增。

所得数组是 `0,...,n-1` 的 permutation。因为每个早期 gap $$h_j$$ 都是 $$d$$
的倍数，每条 $$h_j$$-chain 完全位于某个 $$R_r$$ 内，并且是其递增子序列。因此

$$\boxed{ F_{h_j}(x)=x, \qquad \kappa_{h_j}(x)=0 \quad(j<j_*). }$$

所以首次 gcd-breaking pass `g` 看到的仍是原始 residue-layered input。这里没有把
早期轨道替换成静态近似；早期真实执行恰好是 no-op。

### 引理 71.1：residue-order reachability

对每个 residue block total order $$\pi$$，上述 $$x_\pi$$ 都是一个合法的初始输入
permutation，并且

$$\boxed{ F_{h_{j_*-1}}\cdots F_{h_1}(x_\pi)=x_\pi. }$$

证明不是从一个抽象中间状态反推输入。我们直接以 $$x_\pi$$ 作为初始输入；每个
早期 $$h_j$$-chain 都是某个递增 $$R_r$$ 的子序列，所以每一趟逐项 no-op。因而
任意 residue order 都真实可达，而且恰以零 preprocessing moves 到达首次 coprime
pass。

后文比较 $$\pi$$ 与 $$\pi^{\mathrm rev}$$ 时，它们对应两个不同但都合法的初始输入
轨道。worst-case lower bound 只需证明两者至少有一个昂贵，不要求两个 arrangements
出现在同一条轨道中。

## 3. Gap-g chains 中的 residue cycle

gap $$g$$ 的第 $$a$$ 条 chain 是

$$a,\ a+g,\ a+2g,\ldots, \qquad 0\le a<g.$$

沿 chain 前进一步时，position residue 变成

$$r\longmapsto r+g\pmod d.$$

因为 $$\gcd(d,g)=1$$，该 map 是一个长度 $$d$$ 的 cycle。若第 $$a$$ 条 chain
长度为 $$\ell_a$$，并令

$$c_{a,r} = \mathrm{card}\{i\text{ in chain }a:i\equiv r\pmod d\},$$

则每个 $$c_{a,r}$$ 等于

$$\left\lfloor\frac{\ell_a}{d}\right\rfloor \quad\text{或}\quad \left\lceil\frac{\ell_a}{d}\right\rceil.$$

特别地，各 residue counts 相差至多 `1`。

## 4. 不同-residue position pairs

同一个 residue 中的 values 已经按物理位置递增，所以同-residue pairs 不会成为
chain inversions。第 $$a$$ 条 chain 中不同 residues 的 position pairs 数为

$$\boxed{ D_a = \binom{\ell_a}{2} - \sum_{r=0}^{d-1}\binom{c_{a,r}}2. }$$

这里 position pair 总按 chain 中的先后顺序定向。对每个不同-residue pair，其是否
为 inversion 只取决于较早位置的 residue block 是否高于较晚位置的 block。

## 5. Opposite-order lemma

固定任意 residue block order $$\pi$$，并考虑完全反序 $$\pi^{\mathrm rev}$$。由引理
71.1，它们分别是两条合法真实轨道在首次 coprime pass 前的精确状态。对每一个
不同-residue position pair，恰好有一个 order 把较早位置的 block 放在较高处。
所以两个 inputs 的 `g`-chain inversion 总数满足精确恒等式

$$\boxed{ \kappa_g(x_\pi) + \kappa_g(x_{\pi^{\mathrm rev}}) = \sum_{a=0}^{g-1}D_a. }$$

因此选取两者中较大的一个，得到一个确定性 adversary：

$$\boxed{ \kappa_g(x) \ge \frac12\sum_{a=0}^{g-1}D_a. }$$

这不需要随机输入。只需构造 canonical residue order 与其反序，精确比较两次
`g`-chain inversion counts，再选择较大者。

## 6. Uniform pair lower bound

由 counts 的平衡性，

$$\max_r c_{a,r} \le \frac{\ell_a}{d}+1.$$

所以

$$\sum_r c_{a,r}^2 \le \left(\frac{\ell_a}{d}+1\right)\sum_rc_{a,r} = \frac{\ell_a^2}{d}+\ell_a.$$

利用

$$D_a = \frac12\left(\ell_a^2-\sum_rc_{a,r}^2\right),$$

得到

$$D_a \ge \frac12 \left[ \left(1-\frac1d\right)\ell_a^2-\ell_a \right].$$

全部 `g` 条 chains 覆盖所有 positions，因此

$$\sum_a\ell_a=n.$$

Cauchy--Schwarz 给出

$$\sum_a\ell_a^2\ge\frac{n^2}{g}.$$

与 opposite-order lemma 合并：

$$\begin{aligned} \kappa_g(x) &\ge \frac14 \left[ \left(1-\frac1d\right)\sum_a\ell_a^2-n \right]\\ &\ge \frac{d-1}{4d}\frac{n^2}{g}-\frac n4\\ &\ge \boxed{ \frac{n^2}{8g}-\frac n4 }. \end{aligned}$$

标准 gapped insertion 的 successful moves 精确等于 pass 开始时的 chain inversion
数，所以这已经是实际 move lower bound。

## 7. 主定理

### 定理 71.2：first-coprime transition adversary

设标准 Shellsort schedule 的累计 gcd 第一次在 gap $$g$$ 变成 `1`，且此前累计
gcd 为 $$d\ge2$$。则对每个 $$n>g$$，存在一个显式可构造的 permutation，使：

1. 所有 gap $$g$$ 以前的 passes 都是零 moves；
2. 首次 coprime pass 满足

   $$\boxed{ C_{{\mathrm move},g}(x) = \kappa_g(x) \ge \frac{n^2}{8g}-\frac n4. }$$

特别地，当 $$n\ge4g$$ 时，

$$\boxed{ C_{{\mathrm move},g}(x) \ge \frac{n^2}{16g}. }$$

该结论不依赖 schedule 的总 pass 数，也不要求 `d`、`g` 或它们的乘积整除 `n`。

## 8. Aligned complete-cycle specialization

若

$$n=dgm, \qquad m\ge1,$$

则恰有 `g` 条 `g`-chains，每条长度 $$dm$$，每个 residue 在每条 chain 中恰出现
$$m$$ 次。因此

$$D_a = \binom d2m^2.$$

opposite-order lemma 给出比固定 block order 的粗界更强的 aligned estimate：

$$\boxed{ \kappa_g(x) \ge \frac g2\binom d2m^2 = \frac{d-1}{4d}\frac{n^2}{g} \ge \frac{n^2}{8g}. }$$

如果预先固定任意一个 block order 而不在 opposite orders 中择优，则逐 residue pair
仍至少有 $$m(m-1)/2$$ 个 inversions，从而恢复较弱但同阶的

$$g\binom d2\frac{m(m-1)}2.$$

因此用户建议的 complete-cycle argument 是本定理的直接子证明；opposite-order
symmetry 负责去掉 alignment，并改善常数。

## 9. Top-band necessary condition

假设一个 schedule family 满足逐输入

$$C_{{\mathrm move},w_n}(x)\le Cn\log n$$

对所有充分大 $$n$$ 和所有 inputs 成立。令 $$g_n$$ 为累计 gcd 第一次变成 `1` 的
gap。

若 $$g_n\ge n/4$$，它已经位于 top band。若 $$g_n<n/4$$，定理 71.2 给出

$$Cn\log n \ge \frac{n^2}{16g_n},$$

所以

$$g_n \ge \frac{n}{16C\log n}.$$

由此得到：

$$\boxed{ \text{worst-case }O(n\log n) \Longrightarrow g_n=\Omega\!\left(\frac n{\log n}\right). }$$

comparisons 至少等于 successful moves，所以同一必要条件也适用于标准 comparison
cost。`p_n=O(log n)` 是目标 schedule 的 overhead 条件，但本 lower bound 本身不
需要 pass-count 假设。

## 10. Low-crossing consequence

首次 coprime pass 的每个真实 swap 发生在物理位置 $$i,i+g$$，其开位置区间只有
$$g-1$$ 个点。因此

$$\boxed{0\le q\le g-1.}$$

令

$$T_n = \left\lfloor\frac{n}{K\log n}\right\rfloor.$$

若 $$g<T_n$$，则该 pass 的每个 swap 都计入 $$N_{<T_n}$$，故

$$\boxed{ N_{<T_n}(w_n,x) \ge \kappa_g(x) \ge \frac{n^2}{8g}-\frac n4. }$$

特别地，若 $$g=o(n/\log n)$$，则最终有 $$g<T_n$$、$$n\ge4g$$，并且

$$\boxed{ N_{<T_n}(w_n,x) = \omega(n\log n). }$$

所以本篇不只是 moves lower bound；它直接击穿第 70 篇的 low-crossing packing
目标。

## 11. Tool extension

继续使用：

    tools/shell_sort_crossing_bonus_adversary.py

SHA-256：

    24C3EC0946AE03A8EEE44F98DB8A8CF5B9E6DBCB78AA78FB39B055193D092153

没有新增搜索器。工具增加：

- 任意 residue block order 的 layered permutation constructor；
- canonical order 与 reverse order 的 complement check；
- 每条 `g`-chain 的 exact distinct-residue pair count；
- first-coprime transition index 与 cumulative gcd check；
- canonical 与 reverse 两个合法输入的所有 prepasses 零 moves check；
- exact transition $$\kappa_g$$；
- complete-cycle lower bound；
- uniform $$n^2/(16g)$$ lower bound；
- transition swaps 的 $$q\le g-1$$ check；
- aligned、unaligned 与 user-requested parameter modes。

命令行可重复提供

    --first-coprime-case D,G,M[,H...]

其中 `D,G,M` 分别是 $$d,g,m$$，可选的 `H` 是全部 pre-gaps；它们必须严格大于
`g`、均被 `d` 整除且 gcd 恰为 `d`。省略 `H` 时工具生成 canonical pre-gaps。

## 12. Parameterized regression

回归窗口使用

$$2\le d\le6, \qquad 1\le g\le7, \qquad \gcd(d,g)=1, \qquad 2\le m\le4,$$

并在 $$n\le256$$ 内同时检查 aligned `n=dgm` 与 tails `1,dg-1`。结果为：

    status = first_coprime_transition_verified
    cases = 198
    aligned_cases = 66
    unaligned_cases = 132
    unknown_instances = 0

两个显式 requested cases 为：

| $$d$$ | $$g$$ | $$n$$ | pre-gaps | transition moves | distinct pairs | cycle lower | max $$q$$ |
| ---: | ---: | ---: | --- | ---: | ---: | ---: | ---: |
| 2 | 3 | 24 | (8,6) | 26 | 48 | 18 | 1 |
| 5 | 2 | 30 | (5) | 102 | 180 | 60 | 1 |

这些 regressions 验证实现与 exact complement identity；一般 theorem 不依赖有限参数
上限。

## 13. 与第 70 篇的关系

第 70 篇要求最终 gap `1` 以前的 gcd 仍大于 `1`。本篇允许 pre-final gcd 已经是
`1`，但证明首次变成 `1` 的 gap 不能位于 $$o(n/\log n)$$ 的深尺度。

取 $$g=1$$ 时，定理 71.2 给出一个 quadratic final-pass adversary，与第 70 篇
同阶。第 70 篇 balanced formula 对 `d|n` 给出更精确的 final-pass move count；本篇
的价值是统一处理任意 first-coprime `g` 和任意 `n`。

## 14. Prior-art 与声明边界

Residue classes、cyclic visitation、gapped insertion chain inversions、opposite orders、
Cauchy--Schwarz 和 layered permutations 都是经典初等工具。本篇没有声称这些对象本身
是新的，也尚未完成 first-coprime theorem 的专门广泛 prior-art 检索。

项目内新增组合是：

- 把第 70 篇 actual-orbit residue adversary定位到首次 cumulative-gcd-one pass；
- 证明每个 residue block order 都由一个合法初始 permutation 经零移动 prepasses
  精确到达，而不是抽象中间状态；
- 用 opposite residue orders 的 exact complement identity 避免 alignment 假设；
- 得到任意 $$n$$ 的 $$n^2/(8g)-n/4$$ move lower bound；
- 将 worst-case $$O(n\log n)$$ 直接转化为 first-coprime top-band 必要条件；
- 同时证明过深 first-coprime pass 会产生超线性的 low-crossing count。

本篇不能推出：

- top band 已 gcd-one 的 sparse schedules 也失败；
- Hibbard、Knuth、Tokuda、Ciura 或 geometric schedules 有超线性 low-crossing count；
- earlier gcd values 在到达 `1` 前可能多次下降；本篇只使用它们的最终公共因子
  `d`，不声称得到这些中间 divisor states 的额外分类；
- 任意成熟 schedule 的 full-orbit packing 已解决；
- Shellsort 已经或不可能达到 worst-case $$O(n\log n)$$。

## 15. 复现

语法检查：

    python -m py_compile tools\shell_sort_crossing_bonus_adversary.py

first-coprime theorem regressions 与 requested cases：

    python -B tools\shell_sort_crossing_bonus_adversary.py --sizes 8 --families shell --exact-n 0 --hill-steps 0 --hill-starts 0 --emit-swaps 0 --late-gcd-regression-max 4 --first-coprime-regression-max 256 --first-coprime-case 2,3,4,8,6 --first-coprime-case 5,2,3

输出必须包含：

    first_coprime_transition_regression.status = first_coprime_transition_verified
    first_coprime_transition_regression.cases = 198
    first_coprime_transition_regression.aligned_cases = 66
    first_coprime_transition_regression.unaligned_cases = 132
    requested_first_coprime_cases.length = 2
    unknown_instances = 0

第 70 篇原有 late-gcd、exact `n=8` 与 structured diagnostics 也必须继续通过。

## 16. Residue-obstruction stop point

本篇完成后，不继续追第二次 gcd change、residue trees、divisor lattices 或
gcd-transition parameter boxes。任何仍可能达到目标的 family 已被压缩到：

$$\boxed{ \begin{aligned} &p_n=O(\log n),\\ &\text{累计 gcd 在 }h=\Omega(n/\log n)\text{ 的 top band 已变成 }1,\\ &\text{没有持续到深尺度的 position-residue isolation.} \end{aligned} }$$

下一步必须选择一个明确 surviving family，联合研究其不同 passes 对同一个动态
permutation plot 的约束，并尝试 schedule-specific low-crossing rectangle packing。
若只能得到新的 gcd 分类或有限 histograms，就不再成篇。

## 17. 结论

第 70 篇说明“直到 gap `1` 才打破 gcd”会产生 quadratic zero-crossing orbit。本篇
证明更一般的事实：

$$\boxed{ \text{首次打破 gcd 太晚，单是该 pass 就必然昂贵。} }$$

定量地，first-coprime gap $$g$$ 总有一个真实轨道 adversary 满足

$$\kappa_g \ge \frac{n^2}{8g}-\frac n4.$$

所以 worst-case $$O(n\log n)$$ 的必要条件是

$$\boxed{ g=\Omega(n/\log n). }$$

这正式封口 residue obstruction 主线。后续若继续 crossing-bonus 路线，研究对象必须
是从 top band 起已经 gcd-one 的明确 sparse schedule，而不是更多 gcd adversaries。

## 18. 第 72 篇后续状态：Tokuda family 已解析淘汰

第 72 篇兑现本篇止损承诺，没有继续 gcd obstruction，而是固定 ceiling-Tokuda
family。Zang 2026 的外部 Theorem 3 给出该 rational-geometric family 的实际 swaps
lower bound `Omega(n^beta)`，其中 `beta=1.269577...`。与第 70 篇 threshold theorem
合并后，同一参数化输入满足

$$N_{<\,n/(K\log n)} = \Omega(n^\beta).$$

所以 Tokuda 的逐 pass `O(n)` low-crossing packing 和 bounded-use edge tokens 均
不可能成立。该结论不来自本篇 residue mechanism，也不推广到其他 top-band
gcd-one schedules。
