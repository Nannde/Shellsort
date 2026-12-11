# Root continuation through §525

2026-10-16。本goal turn PROGRESS：525已登记全参数互素pair
解析三次势/精确内在能量price及一般额外orders的共同occupation。
主goal ACTIVE。Root独立，不用子代理，不读具体Lean源码/高中导读。
用户硬规则：实质正向结果才允许结束研究回合，反例/否定/勘误
或复核本身不够；partial positive不等于最终goal完成。

## 权威注册/冻结

通过525，总账376；主文、README、roadmap、ledger已同步。
安全aggregate174–525：1591paired unique tags、1252matching
hashes，0 controls/mismatches，审计scratch-root-sections-174-525-audit.json。
最后verifier/register/aggregate均exit0，当前没有研究后台进程。
所有525及之前registered notes/modules/verifiers/audits冻结；
不要重跑registration或standalone mutating verifier。safe imports与
python verify_registered_sections_root.py可。through524继承518–524。

新增冻结文件：
- scratch-root-coprime-pair-cubic-energy.md
- scratch_root_coprime_pair_cubic_energy.py
- verify_root_coprime_pair_cubic_energy.py
- scratch-root-coprime-pair-cubic-energy-audit.json

## 主目标和此前重要接口

ALL合法输入无关fixed words，任意order/repeats/passcount，
standard insertion Shellsort的worst moves/comparisons matching。
Poonen comparison lower与Pratt upper gap/move-only最优仍open。
次518–519项目内nonmonotone/repeated模型uniform ORIGINAL INPUT
mean TOTAL Theta(NlogN)证明保持，未外部独立审阅/未Lean/无priority。

524已消掉actual W/Q cycle upper endpoint常数：任意wholeword
W<=rho_W*N，Q<=2rho_E*N，ALL N/growing参数有效。真实q副本
rank-separated拼接形成closedrankwalk，W/Q相加，comparison不相加。
rho_W=sup_ALLfinite W/n，K(S)=2rho_E=sup_ALLfinite Q/n，intrinsic
price不依held q表示；有限目标N lower仍需真实长度/bridges。
K_t非增、R=N K-Q>=0，actual Abel保全部退款。prefix/scans仍付。

## §525全参数精确公式（从数值oracle走到解析势）

2<=q<r、gcd(q,r)=1，全部finite N/全部Fix(q,r)ordinary inputs：
K(<q,r>)=(q²-1)(r-1)²/12，rho_E=K/2，Q<=NK。
q/r可同时增长。q1为sorted K0。这个price O(1)整数/有理数算术，
不枚举指数图；不把它误称完整Shellsort复杂度matching。

normalized q-prefix state a，physical b_s=s+qa_s，按r-step索引
b_j=b_(jr modq)，queue z_j=(r+b_(j-1)-b_j)/q>=0整数，sumz=r。
合法next rank在queuej iff z_j>=1；move1从j到j+1。
反向由b0=0、b_j=jr-q sum_(k1..j)z_k恢复counts再normalize。
全部rankstates与q-compositions of r精确双射，非样本/抽象重排。

centered c=b-meanb，M=sumc²/(2q)-(q²-1)/24，next rank displacement
d=b_v-suma，Mnext=M+d。显式势
H(a)=M/2+sum c³/[6q(r-2)]。
Delta(sumc³)/(6q)=d(d-1)/2-M，故
Mnext-DeltaH=F=[(r-1)(M+d/2)-d²/2]/(r-2)。

active queue重标0，u=z-e0>=0,sumu=r-1。F在此simplex convex：
Hessian quadratic ((r-1)/q)||h||²-h_v²>=((r-q)/q)||h||²。
所有vertex e0+(r-1)ej同价rho。准确defect：
delta=rho+DeltaH-Mnext
=sum_(h<k)u_hu_k*s_hk*((r-1)q-r*s_hk)/[2(r-2)]>=0，
t0=-(q-1)/2，tj=(q+1)/2-j，s_hk=|th-tk| in[1,q-1]。
每系数严格正。三次H O(q)，显式edge products O(q²)，
全部height统一；同LOW行平移不变。

true tightcycle：r-1单位固定在hub0，仅一个traveller绕qqueues
一圈，delta全0。q个actual rankcolors各一次，循环归同normalized
state。524给ALL N upper+sup lower，证明精确K而非有限外推。

ordinary sharp source：C=(r-1)(q-1)/2，raw y_i=i-(r-1)*
((i*r^{-1})modq)+C，rank正规化。真q/r-order；B=q+C，
bulk i in[2B,N-2B) rank(y_i)=y_i，各qperiod displacement²和qK。
(N-4B-2q)+ K<=Q<=NK，故maxQ=NK+O(qrK)，qr=oN时leading sharp。
source排序只用于构造验证，不能当Shellsort隐藏子程序。

## 多生成元共同占用与不重复收费的显式credit

任意真实held S⊇<q,r>，同一fullrank图上每edge仍有上述delta。
令eta_S=min_real_S_cycles mean(delta)，则
K(S)=pairK-2eta_S EXACT，非独立generator价相加。
程序把负delta乘2(r-2)变成整数maxcycle，dual+tightcycle证
minimum；必须提供完整entry图，sample图不能作ALLentry。

delta0 iff全部u质量在单queue。零edge图恰q个互不交的qcycles，
每个经过cluster z=r eh。cluster是maximal pair-core（所有正孔洞）
的q种LOW-prefix相位。若额外held g是pair孔洞，canonical core
含g不含0，所有cluster都不持g，故全部被排除。
真实S子图零edge路径最多q-2；每cycle至少1/(q-1)edges positive。
positive delta>= (q-1)(r-q)/[2(r-2)]，于是
eta_S>= (r-q)/[2(r-2)]，
K(S)<=pairK-(r-q)/(r-2)。
这个credit一次共同支付，绝不能对多个g独立累加；它们在删除
同一零价cycle族。更强改善须真正界eta_S的jointoccupation。
判g孔洞只需g<r*((g*r^{-1})modq)。g-order取得费仍实付。

## 核验与接续

16complete pairgraphs/17321independent compositions/70039exactedges，
68tightcycle edges。185extra-hole zero-path bounds，69723positive
floorchecks。500huge100bitqueues、500commonLOWtranslations、
500convexchecks，18373ordinary entries、593physical coarea，
45paidprefix/suffix、110364额外heldorder upper、132affinesources/
68827bulk displacements。scalar测试q到2^10000无statealloc。
6多生成元min-defect独立energyprice一致：<4,5,7>20-2*6=8，
<4,6,9>用pair4,9有80-2*30=20等。4UNKNOWN、4非法模型拒绝。
最初小graph预算6000不够q6r13的8568states，后明确提到12000
完成；未把UNKNOWN当值。最终verifierexit0。旧冻结driver未动。
新增未Lean/未外部审阅，不声明新颖性；初步web检索不能证明优先权。

下一步主方向：利用525非负二次queue occupation、524 intrinsic
budget、503–505 shared rankspan/lag clocks，证明真实prefix新取得
orders如何在同一history上积累足够共同eta，避免独立pair/不同
阶段max。pair价格现已解析，别再扩小q数表来代替全参数证明。
尚无最终schedule族的matching跨scale预算，不把本节缩成新goal。
