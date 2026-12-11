# §521 同时冷却全部rank–residue状态：确定性ALL-entry后缀与已付入口接口

2026-10-16。Root独立续520、430–433。本节把518的pointwise WORD
drift用于一个确定的贪心构造，联合覆盖整个cofinite retained image，
无需逐个ordinary输入或枚举所有cycles。得到真正的同一固定后缀、
全部finite N的worst TOTAL上界，价格由实际阶段state entropy给出。
取得入口的prefix费用完整保留；尚未证明该entropy预算达到最终
matching阶。主goal ACTIVE，新增未Lean，不作moment方法首创声明。

### 1. 固定旧modulus，状态是全部共同rankcuts

S=<A>为cofinite retained semigroup，旧q=minA，使用430的有限
normalized ideal graph V_S(q)。加入更小gap后仍保持同一个旧q。
状态a的LOW sites B(a)={r+qj:0<=j<a_r}，min a0。记tau=sum a_r，
其binary moment为

\[
 M(a)=\sum_{r<q}\left[ra_r+\frac q2a_r(a_r-1)\right]
                  -\frac{\tau(\tau-1)}2\ge0.
 \tag{521.1}
\]

加入相同c行LOW prefix、再平移原tail，moment保持不变。因此
任意ordinary S-sorted input的每个实际rankcut moment，恰为其
normalized状态的M(a)，不依absolute-prefix offset和finite N。
trailing HIGH同样不影响LOW moment和完整binary pass。

完整g-pass在状态上为433的真实retraction phi_g，且

\[
 M(\phi_g(a))\le M(a),\qquad
 \phi_g(V_S(q))=V_{\langle S,g\rangle}(q)\subset V_S(q).
 \tag{521.2}
\]

image等于induced stronger state set：输出满足新增order，且
每个已满足该order的状态被固定。不是仅有subset后免费补全。
518的binary drift作用于这些finite LOW sets：可在右侧加足够多
HIGH使所有candidate g合法，LOW output和moment均不变。这里只
做精确binary表示，不将padding当random INPUT或新增实际费用。

### 2. 一个温度阶段的共同moment势

当前全state set有m个状态，h>=3，所有entry states的M<=4Ah²，
其中A=2^64。取p=ceil(log2(2m))，给每个阶段入口state权重1。
在阶段内追踪每个state经相同完整prefix后的真实image；合流的
states保留multiplicity。令P=sum M(currentimage)^p。
对每一步，从full odd band G_h中取使下一P最小的第一个gap。
这依整个入口类，不看将来actual numeric input。

518及Mnext<=M给moment bound；令delta1/1024、B0=2^50、
T0=2B0/delta=2^61，按M是否超过T0h²拆开，得到

\[
 P_{k+1}\le(1-\delta/2)P_k+mB_0T_0^{p-1}h^{2p},
 \qquad
 P_R\le(1-\delta/2)^R P_0+mT_0^ph^{2p}.
 \tag{521.3}
\]

贪心min不大于候选uniform平均，所以这是真确定性不等式。
取R=8192p。因m<=2^(p-1)、P0<=m(4A)^ph^(2p)，且
(1-1/2048)^2048<1/2、T0/A=1/8，严格有

\[
 \frac{P_R}{A^ph^{2p}}
       \le2^{-p-1}+2^{-2p-1}\le3/8<1,
 \qquad \max_a M(\phi_{w_h}(a))\le Ah^2.
 \tag{521.4}
\]

提前达到max M<=Ah²便可停止。每个state的M在整个阶段不增加，
所以期间所有实际moments一直<=4Ah²。不是取每个threshold独立
最优gap；整个state family必须使用同一个argmin和同一个prefix。

### 3. 降温阶段之间去重，而不重置钱或放大最大值

c为S的conductor，c<=1时entry已sorted，取空后缀。否则初始
h0=max(3,ceil(c/2))。S-sorted binary inversion span<c，混合区
长<=c，故所有state moment<=floor(c²/4)<=h0²。
每阶段完成后，把实际image去重，它恰为新retained class的全部
state set；下一温度hnext=max(3,ceil(h/2))，直到h3阶段结束。
前一阶段的max<=Ah²保证新阶段entry max<=4A*hnext²。新的
p只依当前确定state count，可每阶段重新计算；这不将常数A
逐阶段倍增，也不把相同initial库存重新购买。

记阶段入口states数v_j、p_j=ceil log2(2v_j)，实际用pass的阶段
集合J_act，定义

\[
 \mathcal E(S):=\sum_{j\in J_{\rm act}}p_j,\qquad
 L\le8192\mathcal E(S),\qquad
 \mathcal E(S)\le\sum_j\lceil\log_2(2v_j)\rceil.
 \tag{521.5}
\]

完整word为各贪心阶段实际gaps按原顺序串接，最后接gap1。
所有选择只依原S和预定tie规则，是同一确定有限word U_S。
若某gap>=实际N，该pass无迭代；删除它使最终word合法而完全
不改变其他passes的输出和费用。对任意N均使用这个同源剪枝。

### 4. 从全rank共同势到ALL-input actual moves/comparisons/scans

任意ordinary S-sorted input，在温度h阶段所有实际threshold
moments<=4Ah²，因此同一input Q=2sum M_tau<=8ANh²。
full g-pass g>=h给W<=2sqrt(NQ)/g；不要求各ranks独立。
actual TOTAL<=2W+2B，B=(N-g)+，所以

\[
 T_{\rm each\ stagepass}(x)\le2^{37}N.
 \tag{521.6}
\]

最后h3阶段后每moment<=9A，Q<=18AN。真实gap1的TOTAL
<=4sqrt(18A)N+2N<2^37N。由521.5得整个确定后缀的统一界

\[
 \boxed{\quad
 \sup_{x\in\operatorname{Fix}(S)\cap S_N}
   [W+C+B]_{U_S}(x)
      \le2^{50}N[1+\mathcal E(S)]\qquad\text{全部 }N.
 \quad}
 \tag{521.7}
\]

这是deterministic ALL-entry worst upper，不是WORD平均。
cofinite条件只用于有限state表示，actual gap1完成全部sorting。
后缀所执行的每一pass，其全部failed key comparisons与scans均
计入；在给定S之前取得旧生成元orders的prefix成本另行实付。

### 5. 真实已付prefix和主matching充分义务

任意预先固定prefix P取得S，即每个actual output F_Px持S。
复用同一U_S，对每个原始ordinary input有

\[
 T_{P U_S}(x)
    \le T_P(x)+2^{50}N[1+\mathcal E(S)].
 \tag{521.8}
\]

不需要prefix与suffix两个worst inputs相容来声称equality；这里
是同一实际轨道的有效upper，prefix本身仍需真实界。
例如若能构造一个全N prefix族，使其ALL-input TOTAL及
N[1+E(S_N)]共同达到N(logN/loglogN)²阶，就得到主comparison
matching上界。本节尚未给这个growing-S预算，不以有限求值代替。

对固定S，430cycle dual还可独立核验所得U_S的实际rho及有限
comparison边界。521.7同时控制全部rank paths，故原图上每个
cycle的mean也满足对应上界；不必先枚举cycle族再付520的log族数。
这只是新共同构造接口，不声称rho被近似最优化。

### 6. 精确算术实现和校准界

每state的q-prefix转g-prefix counts、再转q-counts，可以按每个
AP residue cycle累计，工作O(qg/gcd(q,g))，不枚举a_r的高度。
normalize后保持moment。全候选gap、全stage入口state都被完整
计算；工作耗尽UNKNOWN，无partial word或猜argmin。
离线构造可极慢，不计入固定schedule的sorting执行费。

实现默认A2^64，对应521.3–7已证统一round上界。为了有限例子
确实运行贪心，还允许显式calibration A；此时输出标CALIBRATION，
只认可逐阶段实际检查到的max/round数和独立graph certificate，
不能引用production的大常数收敛定理。给一般A且阶段确实结束，
由真实记录仍有精确的有限参数ALL-entry费用界

\[
 T_{U_S}(x)\le N\{(4\lceil\sqrt{8A}\rceil+2)L
                         +4\lceil\sqrt{18A}\rceil+2\}.
 \tag{521.9}
\]

word保持原顺序，old modulus不随新min-gap变化，全部background
states保留。不同stages可因真retraction去重，不能删除尚可达state。

### 7. 完整证明边界

本节正向结果为有限state共同贪心如何生成一条真正ALL-entry
确定后缀，并给每阶段entropy与paid prefix的完整worst付款。
未获主最终matching，Pratt conditional ceiling和432增长q难度
仍保持。次519项目内证明保持；主goal ACTIVE，新增未Lean。

### 8. 新独立验证，有限检查不代替全尺寸证明

5760个独立set-map与算术retraction逐项一致，5760个完整LOW
prefix平移检查，240个100-bit高度以独立CRT计数核对，不展开
高度。1002个stage参数、96个moment阈值分解均用exact整数/有理数。
24个完整retained class构造，独立重算25个候选共同势、11个严格
下降的actual greedy passes，7个构造有真实state数减少。

18个完整word的独立cycle dual、198个含actual comparisons和scan
费用的finite ALL-entry graph maxima，60516个ordinary retained
输入穷举，90个真实已付prefix组合，4个资源耗尽UNKNOWN分支。
校准S=<4,5>的56状态在A1时选择同一word(3,1)，先由56状态
缩至16，max M由15降至2；独立whole-word cycle价rho=3/2，
comparison leading rho+2=7/2。此处小A仅为显式校准，不引用
production A2^64的统一收敛常数，不从有限表推出growing-S预算。

全尺寸正向定理来自521.1–9；这些数值检查只核验实现与接口。
新增verifier完成exit0。原已冻结verifiers/audits未重跑或改写。

| verifier/source | SHA-256 |
|---|---|
| scratch_root_deterministic_rank_state_cooling.py | 973b6cf246a31757960c876c095248f16ce9d1cfe353a5635f789afbb8724408 |
| verify_root_deterministic_rank_state_cooling.py | 845aa56979c5db40eba5ff8e9b0f828990c31ed2b9be644ad0dd9755f3a99139 |
| scratch-root-deterministic-rank-state-cooling-audit.json | c10e3de25f801b3e51b57e1bf6c9342b61b0c07698af0ca533d8410944e9b0e8 |
