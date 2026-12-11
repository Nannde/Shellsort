# §506 无需预知共振 divisor 的固定 connector，与可精确计算的整轨道 min-plus 付款势

2026-10-16。Root 独立续 §505；复用 §418 中央 pass 与 §307 首次同链
合流，不重复声明这些旧引理。新增是一个参数无关的固定 word、异质
共振块的共同付款，以及对任意真实输入成立、逐趟付费的参考轨道
envelope。其初始值和全部 connector checkpoints 均可用多项式动态
规划精确计算。未 Lean，不作 min-plus/Lipschitz extension 首创声明。
主 ALL-schedule matching 与次原始 INPUT 平均 NlogN 仍 OPEN/ACTIVE。

### 1. 从旧首次合流得到带剩余距离退款的整词收缩

d(x,y) 是交换相邻 NUMERIC ranks 的 Cayley 距离，等于两个普通排列
对 physical pairs 的相对大小关系发生翻转的对数。任意固定完整 gap
word w，记 F_w 为真实输出、W_w/C_w 为实际费用。则同时有

\[
 \boxed{\quad
 |W_w(x)-W_w(y)|+d(F_wx,F_wy)\le d(x,y),\qquad
 |C_w(x)-C_w(y)|+d(F_wx,F_wy)\le d(x,y).
 \quad}
 \tag{506.1}
\]

证明先看 d(x,y)=1。§307：两相邻 ranks 未同链前所有费用相同、
输出仍只交换这两个标签；首次同链后两输出完全合流，整词 moves
差恰 ±1，comparisons 差为0或同向 ±1。未合流时输出距离1、费用
差0；已合流时输出距离0。故相邻边成立。对任意最短相邻标签路径
同时使用实数费用差与输出距离的三角不等式，得506.1。
特别剩余距离不能再计为已付费用；这比只写独立的1-Lipschitz和
输出非扩张保留了更多共同预算。任意顺序、重复、未完成 word 均含。

### 2. 异质参考输入，不给各块另选 schedule

固定 H>=1、N>=2H。将半宽 H 划为连续块，块 b 长 n_b=t_b q_b，
q_b 是2的幂，允许 q_b=1。两个 physical 半区使用相同块边界。
第 b 块的左右两侧共用 consecutive rank interval，且整个 rank
interval 按 b 递增。块内部初始 local array 为

\[
 y^{(q,t)}_{uq+r}=2t(q-1-r)+u,
 \quad 0\le r<q,\quad 0\le u<2t;
 \qquad
 y=(L_1\Vert\cdots\Vert L_b\mid R_1\Vert\cdots\Vert R_b)
       \Vert(2H,2H+1,\ldots,N-1).
 \tag{506.2}
\]

给各块加各自 rank-interval 起点。记全部这样的有限参考库为 Y_H。
q=1、t=H 的单块就是 identity，所以该库永不为空。真实输入 x
不要求属于该库、q-sorted 或具有有序 tail；这些仅限定参考 y。
附加高序 tail 是确定性参考构造，不是 random INPUT padding。

取 p=ceil(log_2 H)=(H-1).bit_length，H=1时p=0。预先固定

\[
 U_H=(H+2^{p-1},H+2^{p-2},\ldots,H+1),\qquad
 M(y)=\sum_{b:q_b\ge2}n_b,\qquad
 W_{U_H}(y)=M(y)/2,\qquad
 C_{U_H}(y)=B_{U_H}=p(N-H)-(2^p-1).
 \tag{506.3}
\]

该 word 只依 H，不依块数、边界、q_b、t_b 或实际输入。
证明：macro gate 是左 i 与右 j=i+a。跨块时只能 b<c，前块 ranks
全小于后块，故永远无交换；b>c 因 i<=j 根本没有 gate。块内 a
大于等于其 q 时，早于 q/2 的二次幂偏移都是 q 的倍数，由真实
q-order 保证无移动。恰在 a=q/2 时应用418，费用 t q/2=n/2，
此块全部后续可用 macro gates 已有序。q=1 块始终无移动。
跨块 rank interval 不改变，左只降/右只升，原已序 gates不生逆序。
高序 tail 始终原位；connector 在前2H中每条链最多两元素，每个
成功交换到真实 chain root 后停止。tail key 每次只作一次失败比较。
因此每个 connector pass 的 actual C 正好 N-g，不用 C=W+B 假等式。

所以 U_H 后全部 [H,2H) orders 真正持有。任意长度、任意顺序/
重复的固定 macro suffix Z 都满足

\[
 W_{U_HZ}(y)=M(y)/2\le H/2,\qquad
 C_{U_HZ}(y)=B_{U_HZ},\qquad F_ZF_{U_H}y=F_{U_H}y.
 \tag{506.4}
\]

这里不是各块独立最坏值相加：同一个普通 y 同时执行一条 U_HZ，
每个 full pass 的所有背景 gates 都保留。若 N>2H，则全部 older
g>=2H 也真实为 no-op；可实际执行并支付其 N-g scans。所有参考
还保持 H-order，因此可先实付一个 H-pass；它在参考上确为 no-op。

### 3. 单一参考轨道的不匹配只付一次

任意普通 x、同一固定 w=U_HZ，506.1 给

\[
 \begin{split}
 W_w(x)&\le M(y)/2+d(x,y)-d(F_wx,F_wy),\\
 C_w(x)&\le B_w+d(x,y)-d(F_wx,F_wy).
 \end{split}
 \tag{506.5}
\]

距离是整条 word 的预算，不为每个 pass 重买。若前接一个在该 y
上真正 no-op 的固定 prefix A，同一结论对整个 A U_H Z 成立，B
包括 A 的实际 scans；噪声输入在 A 上的真实 moves 没有被免除。
若 prefix 不固定 y，就必须按第6节实付，而不能使用这个简化。

### 4. 在真实 checkpoints 自由换参考，但不重置钱

令 y_j=F_(first j passes of U_H)y，j=0,...,p；R_j(y) 是该同一
参考轨道尚未发生的 connector moves：未到中央 pass 的 q>=2块
贡献 n_b/2，已到者与q=1贡献0。suffix Z 时保持 y_j=y_p、R_j=0。
定义三个同源 envelope（一般的 alpha,beta 用于DP）

\[
 \Phi_j^{\alpha,\beta}(x)
    :=\min_{y\in Y_H}\{\beta R_j(y)+\alpha d(x,y_j)\},
 \quad \Psi_j=\Phi_j^{1,1},\quad
 \eta_j=\Phi_j^{1,0},\quad T_j=\Phi_j^{2,1}.
 \tag{506.6}
\]

同一个 y 共同决定参考状态、所有 rank 关系与剩余费用。不同
components没有独立匹配输入。对当前实际 g-pass 的 w=W_g(x)、
c=C_g(x)、b=N-g，506.1 及参考 c_ref=b 给

\[
 \boxed{\quad
 w+\Psi_{j+1}(F_gx)\le\Psi_j(x),\qquad
 c+\eta_{j+1}(F_gx)\le b+\eta_j(x),\qquad
 w+c+b+T_{j+1}(F_gx)\le2b+T_j(x).
 \quad}
 \tag{506.7}
\]

证明先固定达到当前 minimum 的一个参考 y，再用其真实下一状态和
R_j=w_ref+R_(j+1)；下一步取 minimum 只会下降。因此允许在每个
checkpoint 重新选择参考，不引入免费 repricing。TOTAL式是两条
506.1 同时相加，因而支付 W、C与B，不把它们各取可达极值。
suffix时每个 g∈[H,2H) 都固定所有 y_p，故506.7逐趟继续成立。
reference-fixed前缀（例如H-pass、所有g>=2H）也可在stage0这样付费。

对全部 actual word 求和，保留终点未用距离，得

\[
 \boxed{\quad
 W_w(x)\le\Psi_0(x)-\eta_p(F_wx),\qquad
 C_w(x)\le B_w+\eta_0(x)-\eta_p(F_wx),\qquad
 W_w+C_w+B_w\le T_0(x)+2B_w-2\eta_p(F_wx).
 \quad}
 \tag{506.8}
\]

初始/终末 eta可能非零，不能先当输出全部 sorted。identity属于
每个参考 checkpoint，故非负 Psi_j(x)<=Inv(x) 对所有x成立。
这是逐趟付实际 moves 的动态势，不是只在初末比较的拟合式。

### 5. 所有划分和divisors的minimum可精确计算

此库组合数可指数大，但参考的连续 rank intervals 使距离可加。
每个 physical row-pair i 指 sites i,H+i。对候选块[s,t)，n=t-s，
q|n且q为2幂，生成其 stage j 的 local reference：原q-major block，
若其中央 offset 已完成则作一次中央匹配。块仍使用原 rank interval。
令 I_j(s,t,q) 为当前 x 按这个 reference 的递增 rank 顺序读出的
2n 个值的 inversion count。令
Cross(s,t)=#{x_a>x_b:a在row-pairs[0,s),b在[s,t)}。
它只依 s,t 与当前 x，不依前面怎样划块。尾项
E_tail=Inv(x)-Inv(x[0:2H])独立全部候选。DP为

\[
 \begin{split}
 D[0]&=0,\\
 D[t]&=\min_{0\le s<t}\min_{q=2^a\mid(t-s)}
  \{D[s]+\alpha[\mathrm{Cross}(s,t)+I_j(s,t,q)]
                  +\beta r_j(t-s,q)\},\\
 \Phi_j^{\alpha,\beta}(x)&=D[H]+\alpha E_{\rm tail}.
 \end{split}
 \tag{506.9}
\]

r_j是未完成中央pass时n/2，否则0。每次状态的参考 local order
可以独立精确生成；跨块键顺序只由块序决定。因此最优子结构是
等式，不是放松。保存backpointer可返回一个实际普通参考排列。
Cross可用row-pair二维前缀和 O(H²)预处理。候选总数至多
H*sum_(a>=0)floor(H/2^a)<=2H²，每候选只需 O(H log(N+1)) 的
生成/merge inversion count；整体普通算术复杂度和空间为

\[
 O(H^3\log(N+1)+N\log(N+1)),\qquad O(H^2+N).
 \tag{506.10}
\]

这是 proof potential 的计算费，不是 Shellsort sorting time。
没有把指数参考库的最小值留作无限维oracle，也没有宣称此DP实用。

### 6. 真正正向改善、prefix接口与边界

对每个参考 y，U_HZ真实 moves=M(y)/2，terminal reference distance0。
506.8 与选y自身两面夹逼，给 Psi_0(y)=M(y)/2，T_0(y)=M(y)/2。
例如单块 q=H=2^a,t=1，n=2H 的 E_H 家族满足

\[
 \Psi_0(E_H)=H/2,\qquad
 \operatorname{Inv}(E_H)=3H(H-1)/2.
 \tag{506.11}
\]

因此这是无限尺寸、精确线性的真实费用势；相对普通Inv上界的
改善因子3(H-1)无界。不是只在一个有限fixture上降低常数。
H43、块(8,3),(2,4),(1,3),(4,2)的同一U=(75,59,51,47,45,44)
实际moves依次0,0,0,12,4,4，总20；actual C=scans=195。
q未知、heterogeneous block boundaries未知仍使用同一个word。

对任意真实付费 prefix P，令z=F_Px。可使用
W_(P UZ)(x)<=W_P(x)+Psi_0(z)，C_(P UZ)<=C_P+B_UZ+eta_0(z)，
TOTAL<=TOTAL_P+T_0(z)+2B_UZ；同时可以保留506.8的终点退款。
所以目标接口是已付prefix后同一actual entry的 envelope 值，而非
免费假定reference或为不同尺度挑不同极值输入。

新增没有证明这个值对某个完整 fixed schedule 的任意输入/真实
uniform INPUT 达到matching阶；该reference库也不能被等同全部
q-sorted图像类。419/420的generic closure义务没有被推翻。
全部divisor与non-dyadic sources、跨scale entry总预算、实际小gap
suffix和扫描数仍待解决。496的平均TOTAL Nlog^(3/2)N保持，新节不
声称提高那个全排序复杂度阶。主目标不缩为这里的macro theorem。

### 7. 独立复现

新verifier核516个sources（384异质）、25014个全bandorders、2853个
第三套literal/chain-inversion crosschecks、9288个后续macro passes。
46326条噪声整word，46106个独立距离核、94252个带距离退款收缩、
220条任意实际付费prefix、155条非vacuous older passes。408个DP
值与完整参考库穷举minimum相等；924个实际Bellman steps，101次
最优参考改变，148个terminal退款非零；154个实付H-prefix的Bellman
步骤及154条完整终点退款账。六个2幂尺寸核sharp族。
拒绝未付款的reference-moving prefix。所有核验通过；无限量词由
506.1–11的合流、中央pass、共同轨道与DP证明，而非样本外推承担。

| verifier/source | SHA-256 |
|---|---|
| scratch_root_parameter_free_resonance_connector.py | 1eb7aecba7a6a2788ffaba401dcf02374c9e36670b96b48d78fd9e41a178627f |
| verify_root_parameter_free_resonance_connector.py | bab76f651d285919f712132ee6d9cd31bbefec18bd82090d7c1a5fbe70889c99 |
| scratch-root-parameter-free-resonance-connector-audit.json | 1b1173448556eb60131d3ecade5f96e36140ce2e9437c780bd55a019e967ecd8 |
