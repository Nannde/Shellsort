# §496 固定 all-N schedules 的真实 INPUT 平均 TOTAL 上界 O(N log^(3/2) N)

2026-10-16。Root 独立续 §§493–495。将周期退火接回整棵真实排序树，
得到标准 complete insertion Shellsort 的输入无关固定 gap word 家族。
对每个 N，word 在 INPUT 前已确定；平均取原始 N! 个排列的均匀分布。
本节证明平均 W、actual key C、deterministic scans 的共同上界，而非
worst-case matching。未 Lean，不声称文献首创或全局最优。

### 1. 定理及固定 word 的确切含义

存在可计算的有限 word 家族 Q_N，全部 gaps 位于 [1,N)，Q_1 为空，
对任意互异 keys 的输入排序，并满足

\[
 \boxed{\quad
 \mathbb E_{X\sim\operatorname{Unif}(S_N)}
       [W(Q_N,X)+C(Q_N,X)+B(Q_N)]
      =O\bigl(N(\log(N+1))^{3/2}\bigr),\qquad
 |Q_N|=O\bigl((\log(N+1))^{3/2}\bigr).
 \quad}
 \tag{496.1}
\]

B=sum_(g in word)(N-g) 是普通 for-i-from-g 的完整 insertion pass
扫描数。C 是实际 key comparisons，0<=C-W<=B；所有成功移动、失败
比较和每个 scan 均付款。标准实现的循环/写回/setup 开销由 O(W+B)
控制，因每个合法 pass 的 B>=1。word 可重复、非单调，符合本项目
ALL legal schedules 的定义。

可计算的含义是下面有限 exact minimization 可终止；**没有**多项式
时间 schedule synthesis 定理。496.1 的排序成本在 fixed word 模型
中计算，不包括一次性的、可能极慢的离线 word 合成。若要求把合成
也计入 uniform algorithm 的运行时间，不能引用本节作为该更强结论。

### 2. 统一参数与有限 basecase，不藏 growing-k 误差

固定 n_0=2^256。对 n>n_0，定义

\[
 b=\lfloor\log_2(n-1)\rfloor,\quad s=\lfloor\sqrt b\rfloor,
 \quad k=2^s,\quad c=\left\lceil\frac n k\right\rceil.
 \tag{496.2}
\]

取 §495 的完整有限 word 支持集 Omega_(n,k)：每个确定温度的 odd
gap 独立均匀选择，接全部 2^a3^j<256k²、<n 的降序 cleanup。所有
word 长度相同 p=L+P，L 为高温 pass 数、P 为 cleanup pass 数。
记 A=k(16L+P/2)。§495 对每个 zero-charge k-period state，initial
max displacement<=2n，严格给 E_WORD K<=A。所有 word 对所有
finite Fix(k) 入口均排序，故选 word 不会引入 correctness 风险。

对 m=n,n-1，b>=256、k<=m^(1/8)。设 B_m=bit_length(m)<=b+2，
M_m=73728k³B_m、H_m=M_m+k。以下条件统一成立：

\[
 m\ge8H_m,\qquad
 T_{H_m}+R_m\le(k-1)H_m^2+
        \frac{k m^2(m-1)}{(m+1)^{12}}\le m.
 \tag{496.3}
\]

可不依渐近符号直接验证。b>=256 时 sqrt(b)<=b/16，
log_2(b+2)<=b/16（在 256 成立，之后右导数更大）。H_m<2^17 k³B_m，
所以 8H_m<2^(20+b/4)<=2^b<=m；tail upper 小于
2^(34+7sqrt(b)+2log_2(b+2))<=2^(34+9b/16)<=m/2。
R_m<=m^-8<=m/2。k^8<=2^(8sqrt(b))<=2^b。n=n_0+1 的边界也包含。
这里只采用粗阈值以明确所有常数统一，不声称实用 crossover 小。

### 3. 从 WORD-mean 到同一两个 sizes 的真实 INPUT mean

对固定 word w，令 G_m(w) 为 uniform Fix(k,m) 的真实整段 mean moves。
§494 的 auxiliary cycle ensemble S_m(w) 使用该 m 自己的 capacities、
M_m 和 good states。每个周期 profile 都有 displacement<=2m<=2n；
§495 与有限 Fubini 因而给

\[
 \mathbb E_{w\sim\Omega_{n,k}} S_m(w)\le mA,
 \qquad
 \mathbb E_w G_m(w)\le\frac8k mA+T_{H_m}+R_m
       \le mD,\quad D:=128L+4P+1.
 \tag{496.4}
\]

第一式：每个 starting tau 的 sum_a P_tau(a)good<=1、sigma 平均
归一化；starting tau 数<=m。不是将每 pass 的不同 worst inputs
相加。第二式对同一固定 w 先用 §494 的全rank upper，再平均 w；
bad states、rank tails 与所有 background updates 已由 §494 支付。
INPUT randomness 与 WORD randomness 在这一行分别标明，没有替换。

现在在完整有限支持 Omega_(n,k) 上选 lexicographically first minimizer

\[
 w_n:=\operatorname{lexfirstargmin}_{w\in\Omega_{n,k}}
       \left[\frac{G_n(w)}n+\frac{G_{n-1}(w)}{n-1}\right].
 \tag{496.5}
\]

每个 G 是有限集合 Fix(k,m) 上的均匀平均，为可 exact 计算的有理数。
支持非空且有限，所以此定义给唯一的、只依 n 的 word。由 496.4，
joint objective 的 WORD 平均<=2D，其 minimum 也<=2D。两个加项
非负，所以 **同一** w_n 对 m=n,n-1 同时满足 G_m(w_n)<=2mD。
此后 word 已固定，结论中的期望只来自 INPUT。不按已出现的输入选
word；也不把两个 sizes 各自的好 word 无证视为同一条。

对选定 word 的 scans<=mp，actual C<=W+mp，得一次 merger 的全部
平均成本

\[
 \mathbb E_{U_{k,m}}(W+C+B)
      \le4mD+2mp=m(514L+18P+4)
      \le66400m(b+1),\qquad p\le133(b+1).
 \tag{496.6}
\]

最后两个界是统一的整数预算。§495 中 hnext<=127h/128，且
(127/128)^128<1/2，因此 L<=129(b+1)。cleanup gap 2^a3^j<2^(8+2s)
蕴含 a+j<8+2s，所以 P<=(8+2s)(9+2s)/2<=4b（s>=16）。代入
得 514*129(b+1)+72b+4<=66400(b+1)。所有 failed comparisons 都在
scans 中，不使用错误等式 C=W+B。

### 4. 任意 N 的真实 cap / cap-1 递归与 uniform law

定义 Q_n：n<=n_0 时取 gap1（n=1 取空）；否则按 496.2，先执行
scaled child word k Q_c，再执行刚选定的 w_n：

\[
 Q_n=kQ_c\ \Vert\ w_n,\qquad
 c-1=\left\lfloor\frac{n-1}{k}\right\rfloor.
 \tag{496.7}
\]

同一 Q_n 对 actual lengths n,n-1 均排序。各 physical k-child 的
实际 length 是 c 或 c-1；归纳所有 children 已完成，然后 w_n 排序
全部 Fix(k) 入口。vacuous local gaps 只跳过，不补 dummy keys。
对顶层 cap n，任何 child gap g<c 有 kg<=k(c-1)<n，suffix gaps<n，
所以最终 Q_N 的每个 gap 都合法。内部 actual n-1 可有 vacuous gap，
它对应顶层合法 word 的真实零迭代。

对原始 uniform S_N，每个固定 arithmetic node 条件其 key set 后，
内部相对排列均匀。children 各自完整排序后，每个 k-sorted rank
allocation 的原像数恰为 product_r ell_r!，不依 allocation。因此在
该节点执行 w_n 时，实际入口就是 uniform Fix(k,m)，不需要图像
均匀重置假设。conditional key labels 不影响 comparison-based fees。
node 费用可以相关；只用线性期望。

scaled complete pass 正好在 physical children 中分别运行同一个
local pass；它们的 W、C、scan 数相加等于该 global pass 的费用。
因此递归真实支付所有 children 取得前缀与 parent merger，每 depth
actual node sizes 总和为 N，不把 prefix 当免费 sorted input。

### 5. 对数 cap 的精确阶梯与全树费用

令 b_j=floor(log_2(n_j-1))，n_(j+1)=ceil(n_j/2^floor(sqrt(b_j)))。
由 496.7，完全整数地有

\[
 b_{j+1}=b_j-\lfloor\sqrt{b_j}\rfloor.
 \tag{496.8}
\]

在同一个 s=floor(sqrt b) 的区间 [s²,(s+1)²-1]，每步减 s，故最多
停留 3 次，然后永不回到该 s。令 S=floor(sqrt(b_0))，于是

\[
 \sum_{j:n_j>n_0}(b_j+1)
       \le3\sum_{s=1}^{S}(s+1)^2\le(S+2)^3.
 \tag{496.9}
\]

每个 large depth 用 496.6，base depth 全部 gap1 的 TOTAL<=
(n_0+1)*sum sizes=(n_0+1)N。n>n_0 时由 496.9 得明确全树上界；
小 N 也由 basecase 直接满足。定义 b_0=max(0,floor(log_2(N-1)))
（N=1 单独置 b_0=0），有

\[
 \boxed{\quad
 \mathbb E(W+C+B)\le N\left[n_0+1+66400(S+2)^3\right],
 \qquad |Q_N|\le1+133(S+2)^3,
 \quad S=\lfloor\sqrt{b_0}\rfloor.
 \quad}
 \tag{496.10}
\]

这证明 496.1，对任意 N，无整除或 subsequence 限制。巨大有限
basecase 常数不提供实用运行时间保证，但不改变一致渐近阶。

### 6. 可复现核验、构造代价与仍开放的目标

module 给 exact integer certificate，不枚举 huge period residues。
verifier 对 10 个 2^256 至 2^1024 附近的参数核实 §494 实付条件、
两个 sizes 的 tail/rare bound、实际温度和 cleanup pass 数；10000 个
整数 b 的 exact staircase/telescoping、120 条真实任意 N huge cap
paths。另枚举全部 original permutations 核 15 个 completed-child
uniform pushforwards；14 个 finite calibration supports 的 joint
selector 与第二套 original-input 枚举 mean 完全一致。1960 条 full
ordinary cap/cap-1 histories 核 sorting/stitching，2000 个 TOTAL
系数恒等式通过。

small finite selector 的候选集明确标注 provided support，不能冒充
完整 huge annealing support。canonical_merger_bounded 在需要超预算
的 exact 合成时返回 UNKNOWN、word=None，未返回一个 sampled seed
谎称它已通过 uniform mean 证书。定理的 canonical word 是 496.5 的
完整有限 exact 选择。有限 verifier 不承担全 size 渐近证明，证明
由 §§493–495 加本节 496.2–10 的全量付款完成。

这是本项目从 O(Nlog²N) 家族推进到 **真实原始 INPUT、固定完整 word、
all N、TOTAL O(Nlog^(3/2)N)** 的正向阶上界。不是次方向目标 NlogN，
不是 ALL-input worst upper，也不声称将确定性 worst lower 的输入
改为均匀平均。离线合成代价是明确保留的模型边界。主 ALL-schedule
worst matching 与次 uniform-original TOTAL NlogN 都继续 ACTIVE，未 Lean。

下一正向瓶颈是 uniform growing-arity merger 的 cleanup：当前高温
O(log n) 加上 O(log²k) cleanup，选择 logk~sqrt(logn) 后累计 exponent
3/2。若要用 k=n^epsilon 接近全树 NlogN，需将真实 same-history cleanup
预算降到 O(log n)，并同时保留 moves/扫描付款；不能直接去掉该项。
对主方向仍需 ALL-input occupation/risk，与本节 INPUT-mean 选择分开。

| verifier/source | SHA-256 |
|---|---|
| scratch_root_fixed_annealed_input_schedule.py | 63a88b1bfb2689cc09acf79292d8fdc86c73b76332addec03333ed2d33118381 |
| verify_root_fixed_annealed_input_schedule.py | 54f3bb0fb2d89c0de94703dedb5f61849a84ccc1768c691c37036814f81dfcdb |
| scratch-root-fixed-annealed-input-schedule-audit.json | 2edc12c48b21e4b27c1073ae6a08ae06cc43943211b24d6fb77a0e1d04ceb14b |
