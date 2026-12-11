# §539 原始 retained rank 图上的任意 frame 联合能量、实际费用与同源退款

2026-10-16。实质正向扩展：§538 的 signed whole-history 接口由 binary 扩至任意
cofinite retained image；**能量 frames 无须整除 retained modulus，也无须扩大到 frame
LCM**。共同有符号目标在原图上精确重赋权，可给 finite exact maximum、一个普通
attainer，以及无 endpoint 振幅的 all-N intrinsic joint support。原图拓扑、moves-only
cycle solver、comparison cap 与实际 block-copy 技术分别复用§430/524，新增的是
任意 checkpoint **local-rank energy 与实际费用在同一 rank path 上的精确联合**。
不是全 schedule 最优渐近界；不把 finite solver 或新增组合接口当作最终解决。
主 goal ACTIVE，新推导未 Lean 验证，独立程序验证不等于外部数学审阅。

### 539.1 对象与实际命名 rank 轨道

S 为有限正生成元生成的正加法半群，gcd(S)=1。入口 x 同时保持全部 S-orders；
q 是任意真正属于 S 的正 modulus。保留§430/524 的有限 normalized ideal 图 G_S,q：
数值 rank 从小到大插入，a_r 是 LOW 集合在 q-chain r 的元素数减去共同最小值，
min a=0；合法 edge r 表示加入位置 z=r+q a_r 的当前 numeric rank，且新 LOW
仍为 S-ideal。减共同最小值后到达新 normalized state。所有 finite ordinary
入口与从0出发、以 N mod q 的真实 terminal 结束的 N 步路径一一对应。

固定实际 word w=(g_1,...,g_T)，允许任意顺序与重复。对每个 numeric rank，
保留所有较小 keys 的位置 B 及该 rank 的 marker z。一个完整 g-pass 后，B 在
每条 g-chain 成为同样基数的 LOW 前缀，marker 取这些 LOW 之后的第一个位置。
命名 key 作为较小端点的成功比较与全部比较费用为

\[
 B'_s=\{s+gj:0\le j<\#(B\cap(s+g\mathbb Z))\},\quad
 z'=z\bmod g+g\#(B\cap(z+g\mathbb Z)),\qquad
 w_g=\lfloor z/g\rfloor-\#\{b\in B:b<z, b\equiv z\pmod g\},\quad
 c_g=w_g+\mathbf1_{\{\exists b\in B:b<z, b\equiv z\pmod g\}}.
 \tag{539.1}
\]

这些是实际 insertion kernel 的费用：较大的前驱给成功 shifts；若存在较小前驱，
最终有一次失败比较。向右移动的大 key 不重复承担小端点费用。数值 rank 的
marker 输出位置由完整排序后的同链较小 keys 数决定，不能用初始位置代替。

在任意实际 checkpoint t、任意正 frame d，local-rank displacement 与单 key 能量为

\[
 u_d(z,B)=\lfloor z/d\rfloor-\#\{b\in B:b\equiv z\pmod d\},\qquad
 E_d(x)=\frac d2\sum_{v=0}^{N-1}u_d(v;x)^2.
 \tag{539.2}
\]

这里统计同 frame-chain 的全部较小 keys，包括在 marker 右边的较小 keys。
这是实际 local rank，不是 global rank 或 LOW mask 二次矩。

### 539.2 任意 frame 的共同 LOW-prefix gauge 不变性

在原始 q-state 上增加 c 个共同 LOW rows，即把原 B,z 改为
[0,cq)∪(cq+B)、cq+z。对任意 d，新增前缀中与 cq+z 同 d-residue 的位置数
恰等于 floor((z+cq)/d)−floor(z/d)。原 B 的同 residue 关系随共同平移保留，故

\[
 u_d(cq+z,[0,cq)\cup(cq+B))=u_d(z,B),\qquad
 w_g(cq+z,[0,cq)\cup(cq+B))=w_g(z,B).
 \tag{539.3}
\]

完整 g-sort 与这个前缀加平移操作交换：前缀在每条 g-chain 都由最小 keys
占据，其后的 LOW 数及 marker 相对位置与原过程相同。逐 pass 归纳，任意整个
word 的每一个 checkpoint displacement 和命名 key 的每阶段 moves 都不变。
证明没有使用 d|q、q|d 或任何 gcd 条件。因此所有 energy frames 可以留在
**同一个原始 q 图**，不需要更大 LCM-state 图。这不是一般平移猜想；前缀必须
是真正的完整 LOW 前缀，并且与 marker 同时平移。

### 539.3 有符号目标的精确原图赋权

给定精确有理数 alpha,beta 和任意有限 signed terms (t,d,lambda)。定义
J(x)=alpha W_w(x)+beta C_w(x)+Σ lambda E_d(x_t)。先取 beta=0。
每条原图 edge 从 normalized LOW state 出发，按539.1逐 pass、539.2逐 checkpoint
计算一个命名 rank 的全部费用，定义 edge weight f。539.3保证该 weight 与被
消去的共同最小值无关。对每个 finite ordinary 入口，其真正 rank path 满足

\[
 J(x)=\sum_{e\in P_x}f(e),\qquad
 \max_{x\in\operatorname{Fix}_N(S)}J(x)
 =\max_{P:0\longrightarrow\operatorname{term}(N),\ |P|=N}\sum_{e\in P}f(e).
 \tag{539.4}
\]

所有正负 checkpoint、整个 word 的 moves 共用同一条路径；没有逐项换输入。
exact rational weights 同乘一个正整数后可用有限 DP 或 tropical powers。
回溯 edge residues r_t，把 numeric rank t 放在 r_t+q·此前该 residue 的计数，
得到一个普通、长度恰 N、真正保持 S 的 attainer。拒绝以放松 terminal 的
arbitrary path 值代替 finite maximum。

beta≠0 时，比较边界不具539.3的不变性。沿原图额外保留共同最小值 c，
只需 cap 到 K=ceil(max g/q)。c<K 时真实 LOW padding 直接求费用；c≥K 时，
完整 LOW 前缀长 cq≥max g，命名 key 在每个实际 pass 都有较小前驱，故 c_g=w_g+1。
edge 加入 rank 后 c 以 min(K,c+min(a+e_r)) 更新。有限 terminal 同时要求
normalized remainder 与 c=min(K,floor(N/q))；539.4在这个 cap 图上仍精确。
任意 signed beta 都可用。**后面的 homogeneous cycle 结论不把这个比较根边界
当作无条件 block additive。**

### 539.4 共同 dual 的无 endpoint all-N 界与 sharp intrinsic support

beta=0。若原图上逐 edge 有 f(u,v)≤rho+h(v)−h(u)，rho≥0，则实际全部入口均有

\[
 \forall N\ge1\ \forall x\in\operatorname{Fix}_N(S),\quad J(x)\le N\rho;
 \qquad
 \sup_{N,x}\frac{J(x)}N=\max_{\gamma\text{ directed cycle}}
                 \frac{\sum_{e\in\gamma}f(e)}{|\gamma|}.
 \tag{539.5}
\]

上界不直接删去 h(terminal)−h(0)。使用 q 个真实 rank-separated copies：各 block
的值区间完全有序，任意 gap-pass 都没有跨 block inversion；每个 block 的实际
word 独立运行。任意 frame-chain 经过早前 blocks 的位置数恰等于 row-offset，
故 local-rank displacement 抵消，全部 E_d 都严格相加，即使 block 长不整除
d 或 q。q copies 的 normalized rank path 真正闭合，长度 qN、目标 qJ，沿 dual
求和才得 J≤N rho。signed 系数不影响这些等式。

反向 tightness：所有 normalized ideal states 可由0到达，也能逐个填满有限
包含矩形回到0。取一个 critical cycle，支付固定的进入桥和退出桥，重复 k 次。
闭合 cycle 的各 residue 增量相同，所以 cycle 长为 q 的倍数；桥与重复 cycle 合成
0→0 的 rank path，重建一个普通入口。其实际目标为

\[
 N_k=\ell_{\rm in}+k\ell_\gamma+\ell_{\rm out},\qquad
 J(x_k)=N_k\rho-\Delta,\quad
 \Delta=\rho(\ell_{\rm in}+\ell_{\rm out})-f(P_{\rm in})-f(P_{\rm out})\ge0.
 \tag{539.6}
\]

桥完全付费，Delta 与 k 无关；不声称有限 N 的 exact maximum 总等于 N rho。
sorted input 的 J=0，保证最优 rho≥0。新模块同时返回 all-edge exact dual、
真实 critical cycle 及上述普通来源；alternate 真正 held modulus 给相同 intrinsic
价格，属于对同一实际类的不同表示。

### 539.5 非二元实际退款校准与 divisor lift

固定入口 Fix(3,5)、word(4,2,1)，分别以 proof frames(2,1,1) 定义各 pass
账单 B_t=(E_d(x_t)−E_d(x_{t+1}))/g。因为 d|g，实际 pass 在 frame-chain 内进行，
每次成功交换的能量下降为 g 乘至少1的 local-rank 差，所以 X=ΣB_t−W≥0。
同一图赋权可精确计算 B、X 与 B−X；q=3 的首个 frame2 **不整除 q**。
N20 的普通来源及 exact joint DP 给出

\[
 \sum_t\max B_t=12+12+10=34,\quad
 \max B=19,\quad\max X=6,\quad\max(B-X)=\max W=19;
 \qquad (\rho_W,\rho_B,\rho_X)=(1,1,1/3).
 \tag{539.7}
\]

因此新的 whole-history 账单把合法但松的34压到19；19−6=13则不是 W 上界。
本例的 moves-only oracle 技术复用430/524；新增能量/退款联合表示才支持同源
比较这些账单。没有把这个局部 linear price 外推为廉价取得 Fix(3,5) 的全算法。

任意物理 divisor H，入口保持 H·S，全部实际 gaps 与 frames 分别为 H g、H d。
N=HL+t，0≤t<H。各 H-chain 独立，moves/comparisons相加，物理 E_Hd 恰为 H
乘 normalized chain E_d。因此把539.4的 lambda 全乘 H，记其 finite maximum
为 M_L(H lambda)，便有全部不等长 chains 的精确共同最大

\[
 \max J_{\rm physical}
 =t M_{L+1}(H\lambda)+(H-t)M_L(H\lambda),\qquad M_0=0.
 \tag{539.8}
\]

给各 chain 的 attainer 分配不相交 numeric-rank 区间后 interleave，得到 ONE
ordinary global attainer；并非把不可相容的 positional maxima 相加。若额外
规定跨 H-chain 的 held orders，此式只是放宽入口后的上界，不能继续声称可达。
若后续 gap 不为 H 倍数或 frame 不为 H 倍数，需显式恢复跨链交通，本式不覆盖。

对实际 moves 上界 M_W 与合法 word，比较转移仍须付款：

\[
 C_w(x)\le W_w(x)+\sum_j(N-g_j)_+,\qquad
 W_w(x)+C_w(x)+\operatorname{scans}_w
 \le2M_W+2\sum_j(N-g_j)_+.
 \tag{539.9}
\]

若用 signed J 的上界，须先代回它的全部能量项，不能直接把 N rho 当 moves。
取得 retained S 的真实 prefix 费用继续单独支付；539.8没有免费取得 H·S。
gap≥N 可在有限 kernel 中当 no-op；用于用户所定义合法 schedules 时，删除它们
并同步重映射 checkpoint。任意 signed objective 本身也不保证排序完成。

### 539.6 可复现实现、验证与仍需解决的主 gate

- `scratch_root_general_joint_rank_energy.py`：纯函数、无文件写；预算不足 UNKNOWN，
  不输出部分图的伪上界。finite maximum、powered maximum、joint dual、付费 cycle
  source、任意 H 的 unequal lift 均有单独接口。
- `verify_root_general_joint_rank_energy.py`：literal array insertion 跟踪每个 numeric
  key 的真实位置、费用与所有 local-frame ranks；不通过被测 marker oracle 计算期待值。
- 3439 ordinary retained inputs，25365实际命名 key histories，760950 local-energy
  checks；4005任意 frame 的前缀 gauge 检查。
- 40 个穷举 ALL-input signed finite maxima 与40普通 attainers，32独立 max-plus
  powers，9付费 critical-cycle sources，23 alternate-held-modulus checks。
- 165项与独立 binary paired-profile 交叉核验，20不等长 physical ordinary attainers、
  3个穷举 physical joint maxima；3错误 dual拒绝、8资源 UNKNOWN。

此节推进共同 rank×residue 历史的**精确有符号计费能力**。图规模仍可能随 growing
entry constraints 爆炸；没有证明统一廉价全-N fixed word 的 joint price/scans。
后续正向任务是把这些共同 dual 与解析的跨尺度 occupation 库存接起来，付清 retained
constraints 的获取并提取一个共同、与输入无关的 word。不能把每个实际输入各自的
最佳 word 当作用户要求的 schedule，也不能用有限 oracle 的存在取代渐近证明。

| 文件 | SHA-256 |
|---|---|
| scratch_root_general_joint_rank_energy.py | 5687e8f812636b46d27da251283609174a576dbe2d8395c5597c7692d488b8ad |
| verify_root_general_joint_rank_energy.py | 07a08d366d39f83ac9a73d596b0ea2df6919019aeb14f1e6dd7f628f5208e5c6 |
| scratch-root-general-joint-rank-energy-audit.json | 7a6999cc329f413e0f0684de1067ad815395ab96757c4fb7c3f7b8815aa1e728 |
