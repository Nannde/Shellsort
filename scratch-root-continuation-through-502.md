# Root continuation through §502

2026-10-16。本goal turn PROGRESS：登记500正rankpair核、501最优
assignment势，进一步完成502闭式对角optimizer、O(nlogn)求值、
absolute-rank Green式及exact原始INPUT势均值。主ALL-schedule
worst matching、次uniform-original TOTAL NlogN均未解，goalACTIVE。
无blockers，无agents，无运行进程。新增未Lean，不读具体Lean源码/
高中生导读。用户硬规则：反向/反例/模型修正不能结束对话（即使
全部schedules），只有实质正向结果才可结束本回合；partial positive
不等于最终goal完成。规则在goal addendum/README/roadmap。

## 权威登记和安全续接

- Main through502，ledger353，README/roadmap同步502。
- scratch-root-sections-174-502-audit.json：1360paired unique tags，
  1182matching hashes，zero controls/mismatches。
- 所有registration through502成功，永不重跑。
- notes/modules/verifiers/audits登记源冻结；standalone常重写audit，
  不例行重跑。安全aggregate python verify_registered_sections_root.py。
- 502登记包括closed-form及rank-edgecover两套module/verifier/audit
  共6个hashfiles；edgecover不再是unregistered候选。
- unregistered scratch_root_rank_cone_probe_after499.py是最初诊断，
  不作为权威allsize证据。没有503草稿。
- through501 checkpoint详细继承500/501，through499继承497–499，
  through496继承493–496；本文件重点覆盖对501解释的实质推进。

## 原目标/已知复杂度，不准缩小

ALL input-independent合法fixed gap words，任意order/repeats/passcount。
Poonen worst C lower Omega(N(logN/loglogN)^2)，Pratt upperNlog²N，
matching仍开；187 allword moves lowerNlogN。不能减无界scans得
moves新lower。主目标非局部band或固定family。

496已登记allN固定word、原始uniform INPUT mean TOTAL
O(Nlog^(3/2)N)，W/C/scans全付。word离线exact选择可能极慢，未
证明含合成的高效uniformalgorithm。WORD与INPUT随机性分开。
次NlogN仍开。497低period smalltail gate仍缺真实prefix取得。

## 500/501关键接口（仍有效）

500 basis v_i^tau=M1_(x_i>=tau)-i，tau1..M必须含boundaryM；v(x)
是这些basis的平均。sameinput monotone rank coarsening与完整
gap-sort交换。mixed Monge给各rankpair projectiontail交叉项耗散。
扣sorted baseline，K_d^tauσ>=0且逐completepass entrywise不增，
平均K精确恢复V_d。K1=M(M_tau+M_sigma)，KM0，
DeltaK1=Mg(I_tau+I_sigma)，I_tau是真实binarycrossings。
d|g时basis residuecharges individually held，DeltaKd=DeltaK1。
正kernel P_alpha=K1+sum_(d>=2)(dalpha-(d/2)alpha)Kd；
DeltaPkernel>=MgD(g)^alpha(I_tau+I_sigma)。
entrywisepositive不是PSD，rankpair单atom差可负，边界不可删除。

501定义 Phi=(1/M)min_rho sum_tau Pkernel_tau,rho(tau)，每种bijection
同marginals，oldminplan通过actualpass后newmin更低，所以
  DeltaPhi>=2gDalpha sum_tau I_tau>=2gDalpha W_g。
sameinput完整word可望远镜，oldP>=Phi>=0，sortedPhi0。
固定其他rankmarginals的transport版本也成立，changingmarginals
持仓不能免费。exactHungarian primal/dual仍是正确实现。

## §502：optimizer闭式，无需继续动态assignment解释

Note scratch-root-rank-assignment-closed-form.md。
Module/verifier/audit stem rank_assignment_closed_form。
同时冻结rank_edgecover_potential的module/verifier/audit。

W_alpha=sum_(d<M)dalpha(Pi2d-Pid)，E_alpha(f)=<f,Wf>。
固定indicator ones数t，Abel：
 E=cmax||h||²-c1||Pi1h||²-sum_(d>=2)(cd-cprev)||Pidh||²。
连续t个physicalsites同时使所有mod-d counts balanced，最小化每个
projection平方和，故E(任意t-subset)<=E(连续t-subset)。
对rankinterval [tau,sigma)，binarybasis差M倍indicator，得到
  2Pkernel_tauσ-Pkernel_tauτ-Pkernel_σσ
     =M²[E(indicator sorted rankinterval)-E(indicator actual ranksites)]>=0。
因此所有rankassignments的价>=diagonal sum，对角identity总最优：
  Phi_alpha(x)=(1/M)sum_tau Pkernel_tauτ。
精确差 oldP-Phi=sum_(tau<sigma) sameinput rankinterval imbalance
deficits>=0。每个interval仍用同一个input，不独立max。

**501的解释收紧**：minimum定义、Bellman不等式、228严格oldP改善
实例全部仍正确，但无需state-dependent求optimizer，identity可
永远选。旧Hungarian在ties中选别的最优rho，未来可失优，解释36
个reoptimization节省；不能说identity不再最优。不要继续把必须
动态配对当作该势的本质。

本轮尝试放宽成rank edgecover（realcuts两份各至少cover1，boundary
M无demand），最初verifier期待strict改善却没有。继续解析证明
diagonal dual labels P_tauτ/2非负且由上式可行，故coverminimum
也恰是同一trace。已修正strict-improvement期望，最终edgecover
audit全通过、strict_assignment_improvements=0、没有进一步改进
宣称。它是闭式正向解，不靠有限样本断言相等。

### O(nlogn)求值与Green表达

T_d=sum_tau Kd_tauτ。
 T_d=M Q-(d/M)sum_tau,a[z_tau,a(actual)²-z_tau,a(sorted)²]，
 Phi=(1/M)sum_(d<M)dalpha(Td-T2d)。
每个d，tau从0增加时只删去rank tau-1的一项HIGH，positions[rank]
所在residue charge减M，sumz²单步更新M²-2M*z_old。每d O(M+d)
integerops，全部dyadicd O(MlogM)=O(nlogn)，内存O(M)。固定alpha
positiveinteger实现exact整数/Fraction，不需Hungarian。只是势
计算，不是sorting runtime claim。

W_alpha是positive-edge residue Laplacian：
 w_ij=(1/M)[1+sum_(dyadicd>=2,d|j-i) d(dalpha-(d/2)alpha)]，
 alpha1时 w_ij=(2D(j-i)²+1)/(3M)。
Phi(x)=sum_(i<j) w_ij {M[|xj-xi|-(j-i)]
                         -2(j-i)[(xj-xi)-(j-i)]}。
任意n用paddedy；每edge项可负，不可删负项。总和非负由positive
rankkernel trace证明。501 complete actual-word drift完整保留。

### 精确原始INPUT均值（不是padding uniform reset）

原始X~uniform S_M，Mpower2，S1=sum_d d^(alpha+1)，S2=sumd d^(alpha+2)：
 E Phi =M(M+1)S1/6，
 E oldP=M(M+1)S1/12+M S2/4。
来自uniform t-subset centered covariance与balancedcontiguous
indicator总能量。sum_t E(sortedindicator)=S2/2，trW=S1。
alpha1：E Phi~M4/18，E oldP~4M4/63，leading ratio7/8。
这是势预算首项12.5%降低，**不是排序时间降低12.5%或新渐近阶**。
两者粗initial势仍quartic，须schedule/occupation几何控制才能
得最终matching。

502 audit446subsetbalance、242fast/assignment/cover三重等价+
独立Green式、6062rankintervaldeficits/duals、1210fastactualdrift；
枚举全部S2/S4/S8（含40320个S8）alpha1/2共6exactmean；6个更大
任意n直至1024fastcharge。另edgecover30任意cost与all-edge-subset
穷举、1452actual Bellman全过。没有runningprocess。

## 下一实际定量研究方向

主：Phi已从优化定义解出明确rank-residue absolute-rank Green
functional，但initial worst/reverse粗值仍大。需对具体fixedgap
schedule可达states、actualrankspan和work占据，建立跨尺度费用。
不能拿O(nlogn)势evaluation或7/8势mean冒充sorting界。

可考虑的尚未登记推广（不能当作已证503）：500的Kd逐d正储备适用
任意d|M，不限dyadic。非负weights a_d的rankGreencone=sum a_d Kd，
其trace势可按同一balance证明对角最优；d|g时exactcharge保留，
因此drift至少2g(sum_(d|g)a_d)rankspan。它可能让非dyadicdivisors与
时变paid repricing共同参与occupation。需先独立证明/实现，不把
新的timeweights当免费，也不要无限增M隐藏padding成本。

次：497小tail取得仍需sameINPUTprefix证明，已有nonincrease不足。
全周期wordmean小budget通过494/496的真实全rank/同word n,n-1/
prefix scans付款才可变成averageNlogN。主次均继续ACTIVE。
