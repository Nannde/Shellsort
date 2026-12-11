# Root continuation through §526

2026-10-16。上一goal turn PROGRESS：526共同差分闭包、精确
cap松弛minimum及增长三生成元leading能量upper改善已登记。
主完整ALL合法fixed words worst moves/comparisons matching仍
ACTIVE，未完成/暂停/阻塞。Root独立，无agents，不读具体Lean
源码或高中导读。用户规则：正向实质结果才可结束当前回合，
反例/否定/勘误或复核本身不能；partial positive不等于goal完成。

## 注册/冻结

主文通过526，总账377，README/roadmap/ledger同步。
安全aggregate174–526：1601paired unique tags、1255matching
hashes，0controls/mismatches。verifier/register/aggregate均
exit0，当前无研究后台进程。q10000 cap探针session64102与
最终526 verifier session12208均已terminalexit0，不重启。

526及之前registered notes/modules/verifiers/audits冻结。
勿重跑registration或旧mutating standalone verifier；safe算法
imports与python verify_registered_sections_root.py可。

新增冻结文件：scratch-root-joint-queue-interval-envelope.md，
scratch_root_joint_queue_interval_envelope.py，
verify_root_joint_queue_interval_envelope.py，
scratch-root-joint-queue-interval-envelope-audit.json。
through525 checkpoint保留518–525，不重做旧tests。

## 525仍是主解析接口

互素2<=q<r，真实pair入口K=(q²-1)(r-1)²/12。q/r可增长。
全部rankstates转queue z>=0,sumz=r，合法edge z→z-e_j+e_(j+1)。
u=z-e_active,sumu=r-1。H=M/2+sum(centered b)³/[6q(r-2)]。
edge defect delta=rho+DeltaH-Mnext
=sum_(h<k)u_hu_k*s*((r-1)q-r*s)/[2(r-2)]>=0，
t0=-(q-1)/2，tj=(q+1)/2-j，s=|th-tk|。
general真实S⊇pair有K(S)=pairK-2mincyclemean(delta)。
额外held hole打断所有零defect cycles有一次共享credit，不能逐gap叠加。
524实际q副本closedwalk给所有有限N W<=rho_W N、Q<=K N，
无upper端点常数，price intrinsic/modulus-independent。

## 526共同constraints的polynomial表示

S=<q,r,extras>，Apéry w，active physical residue先重标0。
before/after a,a+e0共同held等价整数difference bounds
D0[s,t]=floor((w[(t-s)modq]+s-t)/q)-1_(t0,s非0)。
Floyd shortest closure D，O(q³)。系统可行，无negativecycle。
固定root取a_s=D[root,s]再减min，是实际legaledge；每个单独
dist bound可达，不能将多个max视作同时可达。

queue indexj，prev=(j-1)r modq，cur=jr modq，
offset=(r+prev-cur)/q-1_(j0)，
L_j=offset-D[prev,cur]，U_j=offset+D[cur,prev]。
这些是完整joint入口各u_j的exact单独min/max，已对全部active
residue复核。额外gap g的cyclicwindow约束d=g/r modq，
m=(rd-g)/q，before窗口z>=m，edge背景u窗口>=m-1_(同时含active0/1)。

## 精确uniform-cap松弛minimum，非exact真实S price

C=min(r-1,maxU)，全部真u落在0<=u<=C,sumu=R=r-1。
delta在sumu固定simplex上concave。boxsimplexvertex有f=floor(R/C)
个质量C和一个partial d=R modC（非零时），p=f+1_(d>0)。
按t递增排序sites0..q-1，kernel c(s)=s*(A-rs)，A=q(r-1)。
固定mass顺序时cost对support gaps slack也concave，故support
可以只查两个端点blocks X_k=[0,k) union[q-p+k,q)。partial
slot选择kernel rowsum最大者，不能漏partial质量。

对X_k，S1=sumx,S2=sumx²，D1=sum(2j-p+1)x_j，D2=pS2-S1²，
T=A D1-rD2，row_i=A[(2i-p)x_i+S1-2prefixsum]-r[p x_i²-2x_iS1+S2]。
minimum numerator=min_k[C²T-1_(d>0)C(C-d)maxrow]，
d_C=numerator/[2(r-2)]，O(q²)算术，无指数support枚举。
真实K(S)<=pairK-2d_C，由逐edge cubicdual和524得到ALL N。
cap relaxation可比旧Green差，因此实现同时取min(新界、旧2G-genus、
pair与525已有共享credit)。不能把capminimum叫真实class精确price。

## 真正增长family上的leading改进

4|q，q>=4，r=2q-1，S_q=<q,2q-1,2q+1>。
r-order与反向extraorder给全部z_j<=4，故u_j<=4，C4不需Floyd。
R2q-2、p=q/2、partial d2。Apéry
w_h=min(h(2q+1),(q-h)(2q-1))，w0=0，
旧E=q(4q³-19q+18)/24=q⁴/6+O(q²)。

端点fullmass T_k=T0-q(q-p)k(p-k)，
T0=p(p²-1)(2A-rp)/12。q为4倍数时p偶，minT=T0-q(q-p)p²/4。
rowmax<=(p-1)A²/(4r)，给O(1)算术upper
U(q)=(4q⁶+16q⁵-81q⁴+168q³-148q²+56q-12)/[12(2q-3)(2q-1)]
=q⁴/12+O(q³)。q>=8 U<旧E，ratio→1/2，严格性由degree6
多项式正性全尺寸证明，不是finite fit。q4粗U可能差，取旧界min。
更精确d_C通常更小。此为同一多生成元入口的能量upper改善，
没有K(S_q)matching lower、未宣称完整sorting运行阶改变。

## 核验

90capmin由78756独立integer mass profiles穷举，46partialcases。
15140truejointedges，92exact interval endpoints/92独立distance
extremizers，10exactcycle价格不超过新upper。41705ordinary inputs，
32paidprefix/suffix。20familyclosure/Apéry、1000exact polynomial
改善，4scalar到q2^10000无stategraph，4UNKNOWN、2不可行cap拒绝。
最后verifierterminalexit0，注册526exit0。新未Lean/外部独立审阅。

## 下一步，保持主目标

main Poonen/Pratt gap与move-only最终matching未闭。次518–519
项目内uniform ORIGINAL INPUT TOTAL Theta(NlogN)证明保持，未Lean/
外部审阅、无priorityclaim。不可把WORD均值当固定词worst。

当前uniform cap丢掉许多joint窗口信息；可保留更多结构以迫使
delta occupation更大，或将difference-closure造成的真实限制
接到actual sorting-time shared clocks/Abel剩余预算。不得以局部
energy constant改善当全schedule最优解，不免除prefix取得和
comparisons/scans，不能把独立阶段最坏输入拼作同一lower。
