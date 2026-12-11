# Root continuation through §499

2026-10-16。本 goal turn 为 PROGRESS：新增并登记 §§497–499，完成
完整排序的所有 divisor tail 非扩张、整段 atom 再生付款，并精确
接到任意 N 的 ordinary 原始输入、rank×residue 共同电荷及比较边界。
主 ALL-schedule worst matching、次均匀原始 INPUT expected TOTAL
NlogN 均未解，goal ACTIVE，不标完成/暂停/blocked。无 blockers。

Root 单独，无 agents；不读具体 Lean 源码/高中生导读。新增未 Lean。
用户要求反向/反例/模型勘误/候选排除不能结束对话（即使覆盖全部
schedules），只有实质正向结果才可结束当前回合。partial positive
不是最终 goal 完成。持久约束在 goal addendum/README/roadmap。

## 权威状态与冻结

- Main through499，ledger350，README/roadmap 同步499。
- scratch-root-sections-174-499-audit.json：1338 paired unique tags、
  1170 matching hashes、zero controls/mismatches。
- 注册脚本 through499 全成功，永不重跑。
- 登记 notes/modules/verifiers/audits 冻结，不例行重跑会重写audit的
  standalone verifiers；安全 aggregate python verify_registered_sections_root.py。
- 全部本轮verifiers/registrations/aggregate终态exit0，无运行进程。
- 没有500草稿。through496 checkpoint 对493–496有完整继承细节。

## 既有结果与目标边界

Poonen ALL-schedule worst C lower Omega(N(logN/loglogN)^2)，Pratt
upper O(Nlog²N)，matching仍开；187 arbitrary-word moves lowerNlogN。
不能从比较减无界scans得到moves新lower。主目标不缩小为局部band。

§496 已登记：固定输入无关完整 all-N word 家族，真实原始uniform
INPUT mean W+C+scans O(Nlog^(3/2)N)。周期奇gap退火495经全rank
transport494、两size joint finite exact word choice、coherent-cap
真实factorial pushforward与所有prefix付款证明。固定word离线
合成可极慢，未证明含合成时间的高效uniform算法。未声称文献首创。
次 NlogN 仍开，WORD vs INPUT 随机性必须分开。细节见through496。

## §497：完整pass L2非扩张与低period tail不再生

Note scratch-root-multiperiod-energy-transport.md，module/verifier/
audit stem multiperiod_energy_transport。

允许实值periodic comparison states（含ties），canonical complete
gap-sort S_g 的L2非扩张：||S_gv-S_gw||²<=||v-w||²。finite ordinary
rearrangement inequality+增长窗口有界边界密度证明。真实输入仍为
integer affine bijection；comparison实值不改变实际算法。

Pi_d 是平均每个mod-d class的正交period投影，U_d=||Pi_dv||²，
V_d=Q-U_d。S_g保留d-period子空间且与translation交换，因此对任意
period k、任意d|k、任意g：
  V_d(S_gv)<=V_d(v)，
  ||S_gv-T_aS_gv||²<=||v-T_av||²。
不只power2/zerocharge；逐atom/逐Fourier coefficient不宣称单调。

dyadic atoms A_d=U_2d-U_d>=0，V_d=sum_(e>=d)A_e。实际微观g-swap
value delta>0从left residue r到right s：若r!=s mod d，
  DeltaU_d=(d/k)[2delta(z_s-z_r)+2delta²]，
  Qdrop=2gdelta，DeltaA_d=DeltaU_2d-DeltaU_d。
signed production保留，完整passes才有所有tail单调。
g=dq，qodd uniform[h,2h)，h>=2k/d时
  E Qnext<=Q-(V_d+A_d)/16+k(dh)²/4。
此physicaltemperature仍>=2k，不误称低温。

robust低温：kpower2、zerocharge、d|k,d>=2，h>=2d，qodduniform：
  E Qnext<=495U_d/512+33V_d+33kh²/128
         <=31Q/32+33V_d+kh²/3。
由compare w=Pi_dv的period d drift+L2非扩张。h可<2k。
tail V_d非增长让已证terminal tail在全部未来suffix保留。

若真实ensemble有已证EQ0<=64kh0²，EV_d<=v*，取事先固定
H>=max(256,2d)，99v*<=kH²；温度hnext=ceil127h/128，h>=H
选oddgap[h,2h)，最后gap1。全实际K wordmean<=16kL+17kH，
L=O(1+log(h0/H)_+)；全部finite inputs确定排序。conditional API
要求tailmoment证明，不认samples为证书。
因此若能真实prefix Ologn passes/O(klogn) K建立d=Ologn、
EV_d=O(klog²n)，可取H=Ologn，接494+496得到growtharity的NlogN
充分接口。**smalltail前提尚未证明**，495的Q=O(k³)不够。

497 audit448realnonexpansion、1568tail、2912lag、160divisordrift、
160robust、992comparison、19983signedflux、144finite rational桥、
2432arbitraryperiod/nonzerocharge、612actual lowtemp histories、3full
suffixes通过。一个h<2k实例严格contraction。不是样本外推证明。

## §498：整段atom生产与weighted moves账

Note scratch-root-divisor-atom-history-budget.md；对应module/verifier/
audit stem divisor_atom_history_budget。
一般固定nested divisor chain d0=1|...|dm=k，Aj=U_(j+1)-U_j。
tail dominance给每个完整pass的单调energy transport source f只到
destination e<=f或死亡。不是keys逐个微观只向低层routing的假设。

同一实际整段word任意order/repeats/passcount，
  Bj=sum_t(DeltaAj)_+<=V_(j+1)(0)-V_(j+1)(T)，
  sum_t|DeltaAj|<=Aj0+2V_(j+1)(0)。
dyadic alpha>0，Palpha=sumd d^alpha Ad：
  sumd d^alpha Bd<=Palpha0/(2^alpha-1)。
alpha0不能套常数，无权总生产可能有logk系数。

任意nonnegative increasing atomweights c，其P=sumcA单调（Abel
成非负tail和）。d_r|g时lower atoms精确保留，故
  DeltaP>=c_r DeltaQ>=2g c_r K_g。
dyadic D(g)=min(k,2^v2g)，D=k时zero moves，其余整word
  sumt2g_t D(g_t)^alpha K_t<=Palpha0-PalphaT。
这已包括全部actual shifts，但不自动付comparison/scans。

498 audit1696抽象transport、25065actualpasses、765同history，
66条真实有atom增长。无atomwise单调假设。登记源已冻结。

## §499：任意N ordinary输入的exact bridge与比较边界

Note scratch-root-ordinary-divisor-energy-bridge.md，module/verifier/
audit stem ordinary_divisor_energy_bridge。

给任意rank permutation x长度n，ordered sentinel pad到最小dyadic
M>=max(2,n)，y=x||n,...,M-1。周期延拓X(tM+i)=tM+y_i。
所有不同blocks秩完全分离；任何gapchain排序无跨块successful
exchange，任意prefix仍保持blocks。nondivisor g亦成立。
于是每periodK等于finite W_y等于真实W_x，actualoutputs同prefix
精确对应。sentinels每prefix仍identity，位移0。此前已有ordered
padding引理复用，不当作新发现；新增联合全部atoms/period接口。

因此497的所有V_d非增长与498所有regeneration/weightedmoves直接
覆盖全部ordinary输入、任意N/word，无平均law假设。这是全输入
接口，尚未给新的全局渐近matching界。

allrank Green：Q(v)=sum_(i<n)(x_i-i)²=2sum_(tau1..n-1)M_tau。
physical divisor charges z_a^d=sum_(i mod d=a)(y_i-i)：
 b_(tau,a)^d=#actual LOWtau inclass-#sorted LOWtau inclass，
 z_a^d=-sum_tau b_(tau,a)^d，U_d=(d/M)sum_a z_a²，
 A_d=(d/M)sum_(a<d)[sum_tau(b_(tau,a)^(2d)-b_(tau,a+d)^(2d))]²。
tau>=n所有b为0。保留同一个input全部rank共同项，不能独立max/
先平方逐rank再sum冒充原式。

finite C要实付roots：ordered sentinel exact C_y-C_x=B(M)-B(n)，
B(n)=sum(n-g)+。C_x<=W_x+B(n)，TOTAL<=2W_x+2B(n)。

**本轮未登记草稿抓到且修正的错误**：一般未排序directsum后块y
的comparisoncorrection并非仅scanboundary。实际每个y-chain
prefix MIN record若其localroot在前块有前驱（n+(j mod g)>=g），
都多一次failedcomparison。记R_g为这些records数，
  C_g(x⊕y)=C_gx+C_gy+R_g；
  W_g(x⊕y)=W_gx+W_gy，outputdirectsum；
  B(n+m)-B(n)-B(m)<=R_g<=m。
有序sentinel仅roots为records，退化旧padding公式。修正已写入499
且重新核验，旧497/498无误、冻结未改。

499 audit993原始Green、3936joint rankresidue、1986同源全word、
13902actual/padded/periodicpass、8937 literal多块pass、120大n
alpha2、6534MINrecord block边界，全过。全部最终源登记hash一致。
确定性padding不要冒充uniform S_M：平均方向仍用496真实cap law。

## 下一研究任务：从已付款的全input ledger到真正复杂度阶

主：499给全输入actual orbit bridge，498给atom反复生产有限预算。
需选具体fixedword，使sum实际occupation能由这些rank-residue
weighted tail/Green势以匹配阶支付，并计B。初始Palpha粗bound很大，
不能宣称498/499直接提供优于Pratt的worst阶。可研究time-dependent
weights但repricing必须实付，不能重发initial库存；atomtransport只
在完整passes间单调，不可套到每次micro swap。

次：497更具体的smalltail acquisition仍是关键。实际prefix输出
EV_d要O(klog²n)，d=Ologn且prefix costs/passes O(klogn)/Ologn，
才能用低温suffix+末gap1与494实现平均NlogN。V_d不增不是充分小。
所有newperiodmode/rank kernels须保留真实同history cross terms。

不可复活旧fixedPhi/forest模型或graph-universal线性平均412已否。
继续保留main所有合法schedules范围，允许非传统答案形式；不把
局部positive接口当终局。Goal ACTIVE，无agents，无运行jobs。
