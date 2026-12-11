# Root continuation through §501

2026-10-16。本 goal turn 是 PROGRESS：完成并登记 §500 正的逐
rank-pair×residue储备核、§501 最优 rank assignment/transport 势与
全 actual-word Bellman drift。主 ALL-schedule worst matching、次
uniform-original INPUT expected TOTAL NlogN 均未解，goal ACTIVE。
不标complete/paused/blocked。无blocker、无agents、无运行进程。

Root单独，不读具体Lean源码/高中生导读，新推导未Lean。用户硬
规则：反向结果/反例/模型勘误/候选排除均不能结束对话，即使覆盖
全部schedules；只有实质正向结果才可结束当前研究回合。partial
positive不等于最终goal完成。规则在goal addendum/README/roadmap。

## 权威状态

- Main through501，ledger352，README/roadmap同步501。
- aggregate scratch-root-sections-174-501-audit.json：1352 paired unique
  tags，1176 matching file hashes，zero controls/mismatches。
- 所有registration through501成功，永不重跑。
- 冻结registered notes/modules/verifiers/audits。Standalone往往重写
  audit，不常规重跑；安全 aggregate python verify_registered_sections_root.py。
- verifier500/501、注册500/501、aggregate终态exit0。
- 没有502草稿。unregistered scratch_root_rank_cone_probe_after499.py
  是最初诊断（11438smallcases无负entry，发现非PSD），不是权威证据。
- through499 checkpoint给497–499完整继承，through496给493–496。

## 不可缩小的主次目标与已知边界

ALL input-independent合法fixed gap words，任意order/repeats/passcount。
Poonen worst comparison lower Omega(N(logN/loglogN)^2)，Pratt upper
O(Nlog²N)，matching open。187 all-word moves lowerNlogN，不能
减不受控comparison/scans声称moves更强lower。

496已登记固定allN word的真实uniform-original INPUT expected
W+C+scans O(Nlog^(3/2)N)。word离线合成可极慢，未证明含合成时间
的高效uniform算法；WORD与INPUT随机性分开。次平均NlogN仍open。

497 complete periodic real sorting L2非扩张，所有d|k投影tailV_d
不再生；498 atom累计正生产由初始高层tail支付，weighteddivisor
moves；499用sentinels/rank-separated周期块将全部这些预算精确
接到任意ordinary原始input。499 allrank共同电荷先sum再square，
MINrecord比较边界已修正且实付。详见through499。

## §500 新正向定理：rank-pair×residue逐条目positive kernel

Note scratch-root-positive-rank-residue-kernel.md。
Module/verifier/audit stem positive_rank_residue_kernel。

长度M ordinary rank permutation x，basis tau=1,...,M（必须含tauM）：
  v_i^tau(x)=M 1_(x_i>=tau)-i，
  v_i=x_i-i=(1/M)sum_tau v_i^tau。
全Z staircase F_tau(tM+r)=tM+M1_(r>=tau)，单调且周期liftM。
completegap-sort与各F_tau以及所有convex monotone mixtures交换，
所以全部basis沿同一个ordinary actual轨道，未重选输入/background。

Mixed Monge proof：对两个单调F,H，c(a,b)=(F(a)-F(b))(H(a)-H(b))。
a<=b,c<=d时 crossed-sorted cost difference为
  (F(b)-F(a))(H(d)-H(c))+(H(b)-H(a))(F(d)-F(c))>=0。
应用每gchain到X_i与X_(i+a)，线性translation项在排序下不变；
有限窗口除以period数边界消失。得到每一对rankbasis的mixed
translationseminorm耗散；平均translations得到
  Gamma_d^(tau,sigma)=<R_d v^tau,R_d v^sigma>逐pass不增，R=I-Pi_d。

扣同一个sorted baseline：
  K_d^(tau,sigma)(x)=Gamma_d(x)-Gamma_d(id)>=0，
  K_d(F_gx)<=K_d(x) entrywise。
非负来自末gap1能排序，与所有tauσ同input。精确恢复
  V_d(v)=(1/M²)sum_tauσ K_d^(tau,sigma)。

设M_tau普通binarycutmoment，z_(tau,a)^d=sum_classa v_i^tau，
  K_d=M(M_tau+M_sigma) -(d/M)sum_a[z_tau(x)z_sigma(x)-z_tau(id)z_sigma(id)]。
K1=M(Mtau+Msigma)，KM=0。binarybasis tauM虽自身cutcrossings0，
但crossentries一般非零，不能删去；fullaverage后baseline才抵消。

actual binary I_tau(x,g)=samegchain invertedpairs跨tau的数，等于
从sameoriginal投影的binary completepass successfulexchanges。
  DeltaK1=Mg(I_tau+I_sigma)。
d|g时所有basis residuecharges individually preserved，DeltaKd=DeltaK1。

dyadicM alpha>0，positive rank-pair kernel
  P_alpha^tauσ=sum_(d<M) d^alpha(Kd-K2d)
              =K1+sum_(2<=d<M)(d^alpha-(d/2)^alpha) Kd >=0，
全部d为dyadic。每entry逐pass耗散。D(g)=min(M,2^v2g)，D<M时
  DeltaP_alpha^tauσ>=MgD^alpha(I_tau+I_sigma)。
整word sameinput逐条目occupation实付，平均恢复499weighted
rankspan账；rankspan>=W给moves。可用固定非负rankpairweights
加总，不能改变时间weights后免费重发initialkernel。

**边界很重要**：positive是entrywise，不是PSD。M2,x=(1,0),d1
K=[[4,2],[2,0]] determinant -4。单atomrankpair差也可负：M4,
x=(0,1,3,2)，tau1,sigma3的K1-K2=-4。不可套PSD/逐atompositive。

500 verifier728reserve/scalar recovery，7046binary actualorbit，
121364entrywise passdissipation，8480fullhistory occupationentries，
3000independentMonge，120monotone mixtures；2边界exact核验全过。
Allsize proof是Monge+真实保留，不由样本外推。

## §501 新正向势：rank assignment minimum，每pass再优化免费

Note scratch-root-rank-assignment-potential.md。
Module/verifier/audit stem rank_assignment_potential。
对任意ordinary x先固定pad至dyadicM，定义
  Phi_alpha(x)=(1/M) min_(rho∈S_M) sum_tau P_alpha^(tau,rho(tau))(x)。
rho是左右两份ranksets的bijection，可有任意cycles，不要求involution。
状态依赖的是分析势，gapword仍输入无关预先固定。
Phi>=0，sortedPhi0；全assignments平均等于旧P_alpha(v)，故
  Phi_alpha(x)<=P_alpha(v(x))逐state成立。

**Bellman/free reoptimization正确方向**：取oldstate最优rho_x，
newPhi<=oldrho在newstate的价，因此
  oldPhi-newPhi>=oldplan kernel drop
               >=gDalpha sum_tau(I_tau+I_rho(tau))
               =2gDalpha sum_tau I_tau >=2gDalpha W_g。
所有assignments的左右marginals相同，所以再优化不会损失支付
系数。sameinput任意fullword：
  sum_t2gDalpha rankspan_t<=Phi0-PhiT，包含全部actualmoves。
ordinaryC/scans仍按499实付，不由零moves drift支付无用scans。

更一般固定概率marginal a的非负couplingOmega，row/col都a，
  Phi_(alpha,a)=min_Omega sumOmega Pkernel，
  DeltaPhi>=2MgDalpha sum_tau a_tau I_tau。
固定a允许freecouplingreoptimization；改变a时新增持仓另付。
uniforma恢复assignmentpotential（finite doublystochastic decomposition）。

alpha正整数时Cmatrix=M*Pkernel为integers。exactHungarian给primal
permutation及dual labels，检全部u_i+v_j<=Cij、选中等号、primaldual
相等。Phi=opt_integer_cost/M²。势证书计算不需要作为Shellsort
运行primitive执行。kernelgiven后O(M³)integerops；max_periodwork
cap外UNKNOWN/value=None。不用sampledseed冒充最优。

501 tests：175integerassignment与allpermutation枚举交叉；1452
ordinarypassBellman、228inputs严格Phi<oldP、36passes严格reopt
节省、8reverse scales exact校准。例n3,x=(0,2,1),M4,alpha1:
Phi2<oldP3，单gap1moves1精确支付。反序校准Phi=oldP，不作
改善worstorder的推断。必须保留Phi>=2Inv(x)（单gap1证明），
所以不能凭minimum形式期待无条件过小initialbudget。

## 下一实际研究方向

已有500正kernel+501可再优化非固定系数势，符合用户对非常规势
形式的开放要求；但**matching asymptotic并未完成**。

主：分析具体fixedwords可达states的Phi/transportduals，或选择固定
rankmarginals分配occupation并对time-dependent repricing实付。
目前fees仍是rankspan；如何利用kernel/regeneration/geometry以
匹配尺度转换到successfulmoves/actualC是下一定量问题。初始粗
P可很大，reversePhi未降，不要宣称501直接改善worst上界阶。

次：497 lowperiodtail gate仍待真实prefix证明。若Ologn passes/
O(klogn)周期moves建立d=Ologn、EV_d=O(klog²n)，低温suffix+末1
可接494/496达到平均NlogN。V_d不增加不等于够小，不能free reset。

所有原始任务义务保持：全部divisoratoms、rank×residue共同拥塞、
actualbinaryorbit、任意N stitching、comparison scans；本轮关闭了
正rankpair耦合与reoptimization接口，未取代最终ALLschedule目标。
无502草稿，无agents，无待轮询进程。继续ACTIVE。
