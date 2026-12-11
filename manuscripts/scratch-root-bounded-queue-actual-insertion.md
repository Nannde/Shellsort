# §528 有界队列的实际插入费：三次势、同源首项匹配与全部 divisor 缩放

2026-10-16，root 独立推导。新结论直接控制 successful shifts，
不把 §527 的 squared displacement 能量当作 moves。新增未 Lean、
未外部独立审阅，不主张文献优先权。完整 ALL-schedule 最优复杂度
仍未完成；本节把已付或待付 prefix 的真实出口类接到实际 suffix。

### 1. 结论及明确的有限参数界

设整数 q>=2、a>=2、b>=1，r=aq-1、g=bq+1、C=a+b，
S=<q,r,g>。记 I(S)=sup_{N,x in Fix(S)} W_1(x)/N，
其中 x 为 N 个不同秩的普通排列，W 为标准 insertion pass 的成功移动。
定义

\[
 H=\frac{qrg}{r+g}=\frac{rg}{C},\qquad
 U_I=\frac H6+\frac{H}{4q}+\frac C{12}
       +\frac{3(q-1)}4+\frac{(q-1)(q-2)}{12H},\qquad
 L_I=\max\{0,\frac H6-\frac Hq-\frac C8-(q-1)\}.
 \tag{528.1}
\]

对全部有限参数、全部 N，有 W_1(x)<=N U_I，且 §527 的真实
packed rank q-cycle 的实际 1-pass fee 均价 D_I 满足
L_I<=D_I<=I(S)<=U_I。因此 fixed a,b 下 q 增长时

\[
 I(\langle q,aq-1,bq+1\rangle)
   =\frac{ab}{6(a+b)}q^2+O_{a,b}(q).
 \tag{528.2}
\]

finite q 不声称 packed q-cycle 是 exact critical cycle；§527 的
长 critical cycles 边界继续保留。a/b 也增长时只使用 528.1 的
逐点有限界，不把 O_(a,b) 当作 uniform 常数。

### 2. 真实 rank edge 与新的三次势

按全局秩从小到大读真实 x，a_s 是已读 LOW keys 在物理 residue s
的个数。写 beta_s=s+q a_s、m=(sum beta_s)/q、c_s=beta_s-m、
V=(sum c_s^2)/q、M=V/2-(q^2-1)/24。counts 不必先归一化。

由 §527 的完整入口约束，沿物理 residue 的闭合 polygon
beta_0,...,beta_(q-1),beta_0 的每条增量 Delta 满足
-r<=Delta<=g；反过来这些边界恰对应保留 q,r,g 的全部 ideals。
新秩加入 residue j 时 beta_j 增 q。该秩作为原始逆序较小端点的
真实 fee 为

\[
 f_j=\sum_{s\ne j}\left\lceil\frac{\beta_j-\beta_s}{q}\right\rceil_+
     =\frac{c_j+q^{-1}\sum_s|\beta_j-\beta_s|}{2}+\epsilon_j,
 \quad 0\le\epsilon_j\le q-1,\qquad
 \Psi=\left(\frac12-\frac{q-2}{2H}\right)M
       +\frac{\sum_s c_s^3}{6qH}.
 \tag{528.3}
\]

ceil_+ 表示 max(ceil,0)。每个 inversions 恰以较小秩被读到时计一次，
故 sum f_j 是真实 W_1，没有 rank-span 权重。

直接展开 beta_j 增 q 给 Delta M=c_j+(q-1)/2，
Delta sum c_s^3=3q(c_j^2-V)+3q(q-2)c_j+q(q-1)(q-2)。
Psi 中二次项的系数专门消去 cubic difference 的多余线性项，于是

\[
 \Delta\Psi=\frac{c_j}{2}+\frac{c_j^2-V}{2H}
        +\frac{q-1}{4}-\frac{(q-1)(q-2)}{12H}.
 \tag{528.4}
\]

以下 continuum lemma 将控制 f_j-Delta Psi，而非单独最大化 active
residue 的位移。所有边界、所有其它 residue 保留。

### 3. 填满每个高度的连续分布不等式

设随机变量 Y 的支撑 hull=[l,u]，H>0，并且概率测度在 hull 内
至少含 d y/H。对任意 v in [l,u] 有

\[
 \frac12\mathbb E|v-Y|
  +\frac{\operatorname{Var}(Y)-(v-\mathbb EY)^2}{2H}
  \le\frac H6.
 \tag{528.5}
\]

证明：平移并按 H 缩放到 hull=[0,h]，0<h<=1。测度为
1_[0,h] dy+nu，nu 总质量 1-h。保持 nu 的一阶矩，把它搬到端点
0,h，会增加凸函数 |v-y|+y^2 的积分；左边的其余项只依赖原有均值，
所以这次搬运只会增加左边。写端点 h 的质量为 B，端点 0 为 1-h-B。
在这个更大的端点模型中，左边记 F。直接二次配方得到

\[
 \frac16-F=h^2(B-B_*)^2
   +\frac{(1-h)^2\{4h^3+5h^2+12v(h-v)\}}{48h^2},\qquad
 B_* =\frac{h^2(1-2h)+h(2v+1)-2v}{4h^2}.
 \tag{528.6}
\]

0<=v<=h 使两项非负；甚至不需要 B_* 落在允许区间。
h=0 时左边为 0，另行处理。恢复尺度即证。这里不是把不同
输入/不同 rank 的最大值相加，而是同一分布的一个点态不等式。

### 4. 从真实离散边界到连续 polygon，误差全部显式

令 X 在 q 个 beta_s 上均匀，Y 为闭合 piecewise-linear polygon
在均匀时间 s in [0,q] 的高度。每个非临界高度至少被一次上行和
一次下行穿过，上/下速度不超过 g/r，故 Y 的密度至少
(1/q)(1/g+1/r)=1/H，满足 528.5。polygon 的非平凡高度范围<=H。

循环梯形积分给 E X=E Y、Var X-Var Y=(sum Delta_s^2)/(6q)。
对绝对值函数，单段梯形与真实段积分的差在 [0,|Delta_s|/4]。
又 sum Delta_s=0 且 -r<=Delta_s<=g，故平均 Delta_s^2<=rg，
平均 |Delta_s|<=2rg/(r+g)=2H/q。因此在同一个 v=beta_j 处

\[
 \frac12\mathbb E|v-X|
  +\frac{\operatorname{Var}(X)-(v-\mathbb EX)^2}{2H}
  \le\frac H6+\frac{H}{4q}+\frac{C}{12},\qquad
 f_j\le U_I+\Delta\Psi.
 \tag{528.7}
\]

最后一步合并 528.3/528.4，并用 epsilon_j<=q-1；没有对当前状态
与新状态重新独立定价。q,r,g 固定后的整个真实 rank path 共用 Psi。

在初始 cut，beta_s=s；N=qL+t 的最终 cut，beta 的 multiset 为
qL+t,...,qL+t+q-1。两端 M=0、sum c^3=0，所以 Psi=0 **精确成立**。
相加真实 rank edges 即得全部 N 的 W_1<=N U_I；没有 endpoint
oscillation 常数，也不用假定 N 是 q 的倍数。

### 5. 真实 packed cycle 给同一首项的 moves 下界

用 §527 的 packed queues z：f 个满 C，一个可能的 partial t，
其余 0，其中 r=fC+t。保持同一真实动作顺序
(f-1,...,0,f,...,q-1)。每个 residue 恰被增加一次，全部边保留 S。
以 beta 的 r-order 循环顺序读 polygon，其斜率依次是 -g、至多一条
partial chord、r。在 partial interval 内把 chord 换成先 -g 后 r 的
尖谷，得到精确高度跨度 H 的两斜率 triangle。均匀时间下，这个
triangle 的高度恰是 hull 上均匀分布，其 independent two-copy
平均绝对差为 H/3。

真实 chord 与 triangle 只差一个长度 1 的时间区间，Wasserstein-1
差至多 (r+g)/(8q)=C/8。顶点经验分布与 polygon 的耦合差至多
平均 |Delta|/2<=H/q。因此初始 beta 的 independent pair 半平均
绝对差至少 H/6-H/q-C/8。

实际 q-cycle 中 residue j 尚未被读到时，它的 beta_j 仍等于初始值，
别的 beta_s 或保持不变或增加 q，故 f_j 相比初始 f_j 最多减少 q-1。
初始全部 j 的平均 c_j 为 0，ceil refund 非负。由此真实 D_I>=L_I。
这个证明复用全部合法 q-cycle，而非仅一幅静态 profile。

### 6. 有限 N、同源能量/移动与真实 rank-span refund

沿 §527 的同一个普通来源 X_N：初始 height T=max a_s<=Cq，先填入
初始 ideal，重复 ell=max(0,floor(N/q)-T) 个 packed cycles，再按位置
填真实有限尾部；N<qT 时用递增来源。每个 prefix 是 S-ideal，
同一 N 内包含全部有效 rank edges，nonmultiple N 的尾部照付。
非负的入口/尾部 moves 给

\[
 (N-q(T+1))_+ L_I\le \ell q D_I\le W_1(X_N)
     \le\max_{x\in\mathrm{Fix}(S)\cap\mathfrak S_N}W_1(x)\le N U_I,
 \quad
 \max W_1=\frac{ab}{6C}Nq^2+O_{a,b}(Nq+q^4).
 \tag{528.8}
\]

q->infty、q^2=o(N) 时，有限极值与显式 X_N 具有同一首项。
同一个 X_N 同时实现 §527 的 Q 首项，而不是另挑一套能量来源。
因此 Q(X_N)~N H^2/12、W_1(X_N)~N H/6，实际 final1 的
平均交换 rank span=Q/(2W_1)~H/4。§504 的精确退款在此同源为
X_(1,1)=Q/2-W_1；粗用 Q/2 计 moves 会多出 Θ(q^2) 因子。
这将实际付费退款与此前 energy 极值连接起来。

### 7. 全部 divisor 的缩放、comparisons 与 paid prefix

对任何正整数 d，若原始普通输入持有 dq,dr,dg，则每条实际 d-chain
按其局部秩读入，独立满足上述三个 quotient orders。各链长度无需
相同。加总全部真实链长度恰为 N，故

\[
 W_d\le N U_I,\qquad C_d\le N U_I+(N-d)_+,\qquad
 \mathrm{TOTAL}_d\le2N U_I+2(N-d)_+.
 \tag{528.9}
\]

这是一个 divisor pass 的全输入界，不把不同 d 上独立来源拼为
同输入 global 下界。若需单个 d 的真实来源，在各链用 528.8 的
局部来源、分配互不交叠的连续数值秩块即可，有限 lower 为
(N-dq(T+1))_+ L_I。

任意固定真实前缀 P 若取得这些 orders，其全部实际费用保留：
TOTAL_(P,d)(x)<=TOTAL_P(x)+2N U_I+2(N-d)_+。
对于 d=1，C_1-W_1 在 [0,N-1]，scans=N-1，所以条件入口类的
suffix TOTAL 首项是 ab*N*q^2/(3C)。取合法前缀
P_N=(q,r,g) 删除 >=N 的项，显式 X_N 已持全部这些 orders，因而
P_N 真 W=0、C=scans=sum_(h in P_N)(N-h)，完整 word (P_N,1)
在此来源上的 TOTAL 仍有上述首项，前缀比较/扫描全部付清。
在其它输入上取得 S 的 W/C 绝不免费，也未从这条局部证明推出
完整 word 的 matching worst-case 上界。
N=1 时采用空 word；d>=N 时删去相应空趟。真正执行的 gaps 始终
在 1,...,N-1，不利用越界 pass 规避合法 schedule 要求。

本节正向成果是可缩放的 **actual moves** 三次势与同源 leading
matching；尚需把多个已付前缀、不同 divisor 与跨 scale occupation
接到一条输入无关 schedule。完整主 goal 继续 ACTIVE。

## 可复现文件与独立核验

pure module: scratch_root_bounded_queue_actual_insertion.py。
新 verifier 使用独立普通 insertion、独立 inversions、独立 rank
LOW-set fee，精确核验 continuum 的 symbolic square identity、三次势
difference、完整小模型的全部边、有限来源、nonmultiple N、scaled
divisor 的真实历程与已付 acquisition。有限测试仅验证实现；
528.3--528.8 的全参数证明来自上述代数和 polygon 不等式。

新 verifier terminal exit0：2 个全参数 symbolic identities，17 个完整
actual models、9483 条全部边/独立 LOW fees/polygon inequalities，
17 个 exact global move prices 被上下夹住；176 个 packed move cycles、
3 个巨大 100-bit height compact cycles；46233 个小排列中 3250 个
held inputs、1739 个 nonmultiple N；223 个有限普通来源（220 个
nonmultiple、66 个非空 cycle sources），同源逐次真实交换的 rank-span
和全部 paid fixed-point prefix histories；12 个 divisor-scaled sources、
36 个随机原始输入的实际付费取得/后续历程；1305 个 exact continuum
endpoint cases、3 个到 q=2^10000 的无图 scalar cases、2 个 UNKNOWN
无 partial claim、4 个非法参数拒绝。所有检查均为 exact arithmetic。

| frozen file | sha256 |
|---|---|
| scratch_root_bounded_queue_actual_insertion.py | 33be2de6b2c83ed0a4d2ba2ca3aee55b6f7753bb914955ecd204d6610e342e7c |
| verify_root_bounded_queue_actual_insertion.py | 68fc4c74991c669c88bd82d4c5ee24f99d02640a14d3dce61ac669b895972865 |
| scratch-root-bounded-queue-actual-insertion-audit.json | f71fef124c2883b686c3fffa29784871d51a19827f784216a5f1914b051e030a |
