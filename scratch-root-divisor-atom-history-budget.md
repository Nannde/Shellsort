# §498 同一实际 word 的 atom 单调运输、再生 Carleson 账与加权 moves 预算

2026-10-16。Root 独立续 §497。把所有 divisor 尾的共同单调性转成
整段历史上的 atom 生产预算；个别 atoms 仍可反复增长，但全部增长
由同一输入的初始更高层库存一次支付。同时给完整 actual moves 的
divisor 加权势不等式。适用 arbitrary order/repeats/pass count 的
周期完整 gap words；未把周期上界直接冒充 ordinary ALL-input 界。
未 Lean。

### 1. 一般嵌套 divisor chain 的实际 atom 运输

在任意 period k 上选一条固定 divisor chain
1=d_0|d_1|...|d_m=k。用 §497 的真实 forward displacement 定义
U_j=||Pi_(d_j)v||²、V_j=Q-U_j，A_j=U_(j+1)-U_j>=0，0<=j<m。
zero charge 下 sum A_j=Q；一般 charge 下 sum A_j=Q-U_0，而 U_0
在每个完整 pass 精确保留。任意完整 gap-sort 给

\[
 V_j(t+1)\le V_j(t),\qquad
 A_j(t)=V_j(t)-V_{j+1}(t),\qquad V_m=0.
 \tag{498.1}
\]

因此存在一个逐 pass 的非负 atom 能量运输 plan，source level f
只向 destination level e<=f 或死亡点 -1 输送。source marginal 是
before atoms，destination marginal（除死亡点）是 after atoms。
证明从最高 destination 向下贪心填充：其 level 及以上的 source
总量至少等于需求，恰由所有 tail dominance 保证。余下 source
送死亡点。每个 pass 的这些 plans 可以沿同一实际历史组合。

这是能量账目的 coupling，**不是**假定具体 keys 或 microscopic
swaps 只能向低层走。§497 的微观 signed flux 可有正、负；运输
结论在完整 passes 之间成立。它没有删掉个别 atom 的真实生产。

### 2. 全历史的正生产与总变差，一次付清

令 B_j(T)=sum_(t<T)(A_j(t+1)-A_j(t))_+。由 498.1，
Delta A_j=Delta V_j-Delta V_(j+1)<=-Delta V_(j+1)，右边非负。
所以任意长度、任意 gap 顺序与重复都满足

\[
 \boxed{\quad
 B_j(T)\le V_{j+1}(0)-V_{j+1}(T)\le V_{j+1}(0),\qquad
 \sum_{t<T}|\Delta A_j(t)|
       =2B_j(T)+A_j(0)-A_j(T)
       \le A_j(0)+2V_{j+1}(0).
 \quad}
 \tag{498.2}
\]

这控制所有重新生成，而非只限制单次增长；不向每个 stage 重新
发放一份相同初始预算。特别最高 atom 没有上层库存，必逐 pass
单调不增；其余 atoms 的累计正增长由更高层的真实耗散支付。

### 3. dyadic 全 atoms 的生产 Carleson 预算

取 k=2^s，按物理 divisor d=1,2,...,k/2 的 dyadic levels 写 A_d，
B_d。令 alpha>0，P_alpha(v)=sum_d d^alpha A_d(v)。交换有限和，
并用严格较低 levels 的几何和，得

\[
 \boxed{\quad
 \sum_d d^\alpha B_d(T)
    \le\sum_f A_f(0)\sum_{d<f}d^\alpha
    \le\frac{P_\alpha(v_0)}{2^\alpha-1}.
 \quad}
 \tag{498.3}
\]

alpha=1 时常数为1。所有 atom、所有 pass、同一输入都在同一个
右侧；没有分别取最大后相加。不加权时只得到
sum_d B_d<=sum_f(log_2 f)A_f(0)<=log_2(k)Q_0，不能在 alpha=0
处偷用有界的几何和常数。

更一般地，对任意 nonnegative nondecreasing weights c_j，Abel
变换给共同单调势：

\[
 \mathcal P_c(v)=\sum_{j=0}^{m-1}c_j A_j(v)
     =c_0V_0+\sum_{j=1}^{m-1}(c_j-c_{j-1})V_j,
 \qquad \mathcal P_c(v_{t+1})\le\mathcal P_c(v_t).
 \tag{498.4}
\]

这类二次势在真实 displacement 的全 divisor 分解上成立；不是
对固定 LOW-mask 或已经失效的单一局部 matching 势作重新声明。

### 4. 与 actual successful shifts 的完整 divisor 付款

对一个普通整数值、period k 的 affine bijection，完整 g-sort 的
rank-span 身份是 Delta Q=2g sum_(actual inverted pairs)(A-B)。
每对 A-B>=1，故 Delta Q>=2g K_g。若 divisor chain 中 d_r|g，
则所有 U_j、j<=r 精确保留，因此所有 atoms j<r 精确保留。
以 498.4 对剩余 tail 作 Abel 变换，有

\[
 \mathcal P_c(v)-\mathcal P_c(S_gv)
    \ge c_r[Q(v)-Q(S_gv)]\ge2g c_r K_g.
 \tag{498.5}
\]

dyadic k 时取 D(g)=min(k,2^(v_2(g)))。若 D=k，pass 真正零 moves，
因为初始所有 X(i+k)=X(i)+k 且 gap 为 k 的正倍数；否则选 r 的
physical divisor 为 D。用 c_d=d^alpha，整条任意实际 word 得

\[
 \boxed{\quad
 \sum_{t:D(g_t)<k}2g_tD(g_t)^\alpha K_{g_t}(v_t)
      \le P_\alpha(v_0)-P_\alpha(v_T)
      \le P_\alpha(v_0).
 \quad}
 \tag{498.6}
\]

这包括同一轨道上所有成功移动，而非一个固定 stage 的静态
eligible inversions。g 的数值和其 divisor 都参与费用权重；比较
与 scans 尚须独立支付，不能仅凭 498.6 宣称 TOTAL 上界。
对任意 random INPUT law 可整体取期望；word 仍可固定。但要选定
一个 word 同时给所有普通输入上界，需另有实际输入桥和初始势的
一致控制，不由周期身份自动产生。

### 5. 核验与研究边界

verifier 对三层抽象 atoms 的全部小整数 tails，构造并检查 1696
个 monotone transports 的 source/destination marginals、死亡与
splitting。对真实完整 affine words，25065 个 pass 检查对应 plan
和加权 actual moves；765 条同一输入历史检查全部 atoms 的累计
正生产、总变差及 alpha=1,2,3 加权 Carleson 账。gap 顺序含随机
interleavings、重复、不同 valuations 和完整退火 words，末 gap1
确实排序。66 条历史含真实 atom 正增长，未把 atomwise monotone
当作测试前提。解析证明给任意 word 长度，不从有限样本外推。

本节把 §497 的共同尾单调性推进到整段历史的实际再生付款，关闭
该周期 atom 模型中“每次再生能否重新领库存”的漏洞；新的生产
只能消耗初始更高层能量。仍需把这份费用与 rank×residue 多层
ordinary 轨道和 block stitching 的实际预算接合，不能把一个
periodic model 的全部 atoms 扩大为 ALL-input 主目标已经解决。

§496 平均 TOTAL O(Nlog^(3/2)N) 上界保持；§497 的低温 tail 条件
还需证明真实 prefix 将 V_d 降到所需量级。主 worst matching、次
uniform-original TOTAL NlogN 均继续 ACTIVE，新结果未 Lean。

| verifier/source | SHA-256 |
|---|---|
| scratch_root_divisor_atom_history_budget.py | c2a743025ce4e934babc302b5868f6d0c9a83c2f2ca9b6fe8661d2a3b3af9fcc |
| verify_root_divisor_atom_history_budget.py | c55460e9a6f9a7150659372ed066c951ce58186dfbf81ed479a79740fdc7b8fe |
| scratch-root-divisor-atom-history-budget-audit.json | c8b9478bd3d52e3574696f760cd5b1da03f506f6d810eeb43413a60f9d72277a |
