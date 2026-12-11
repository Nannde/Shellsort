# Root continuation through §504

2026-10-16。本goal turn PROGRESS：登记503去周期全gap binary库存/
exact divisor conservation/time repricing，及504 exactlag rank-excess
hinge clocks、actualmoves退款、未加权/调和费用再生的nondivisor
实付。主ALL-schedule worst matching、次原始uniform INPUT expected
TOTAL NlogN均未解，goal ACTIVE。不markcomplete/paused/blocked。
Root单独，无agents，无运行进程，无blocker。新增未Lean，不读
具体Lean源码/高中生导读。

用户硬规则：反向/反例/模型修正/候选排除不能结束对话，即使
覆盖全部schedules；只有实质正向结果可结束当前回合，partial
positive不等于最终goal完成。持久约束在goal addendum/indexes。

## 权威登记与安全操作

- Main through504，ledger355，README/roadmap同步504。
- scratch-root-sections-174-504-audit.json：1380paired unique tags，
  1188matching hashes，zero controls/mismatches。
- ALL registration through504成功，永不重跑。
- 已登记notes/modules/verifiers/audits冻结；standalone常重写audit，
  不例行重跑；safeaggregate python verify_registered_sections_root.py。
- 503/504 final verifier、registrations、aggregate终态exit0。
- No505 draft。through502继承500–502，through499继承497–499，
  through496继承493–496。goal最近read ACTIVE且原objective未缩小。

## 原目标/complexity boundaries

ALL input-independent合法fixed gap words，任意order/repeats/passcount。
Poonen worst comparison lower Omega(N(logN/loglogN)^2)，Pratt upper
Nlog²N，matching仍开。187allword moves lowerNlogN，不能减无界
scans推moves更强lower。

496已登记allN固定word，真实原始uniformINPUT mean TOTAL
O(Nlog^(3/2)N)，W/C/scans与childrenprefix全付；离线exact合成
可能极慢，不声称含合成时间的高效uniformalgorithm。WORD与INPUT
随机性分开。次NlogN仍open，497smalltail acquisition仍未完成。

## 500–502接口与必要解释推进

500 rankbasis v_tau=M1_(x_i>=tau)-i，tau1..M含boundaryM；mixedMonge
给每rankpairtail Gamma耗散，扣sortedbaseline后Kd entrywise>=0
且任意completepass下降。K1=M(M_tau+M_sigma)，KM0；d|g时
DeltaKd=DeltaK1=Mg(I_tau+I_sigma)。positive不是PSD，rankatom差可负。

501最优assignment/同marginaltransport势Phi支付wholeword
sum2gD(g)^alpha rankspan，并包括actualmoves。502已解optimizer：
continuous rankinterval使所有residuecounts balanced，故
2P_tauσ>=P_tauτ+P_σσ，对角identity总最优。uniformassignment与
rankcover均等于trace(P)/M；不要继续把动态配对器当必须的结构。
旧minimum定义/Bellman/strict oldP改善仍有效。502有fastcharge
O(nlogn)求值和absolute-rank Green式；这是势evaluation非排序阶。
alpha1原始uniform势mean首项是oldP的7/8，非时间改善12.5%。

## §503：全gap去周期库存、Greentrace精确实际解码

Note scratch-root-all-gap-disorder-cone.md；对应module/verifier/audit
stem all_gap_disorder_cone。
ordinaryrankpermutation x长度n，任意正gap d与cut tau：
 J_d,tau=#same dchain invertedpairs ranks跨tau，
 S_d=sumtau J_d,tau=sum_(dchaininv)(A-B)，E_d=2d S_d。
exact E_d=Q(x)-Q(F_dx)，Q=sum_i(x_i-i)²。

选临时M=dceil(n/d)使dchain等长，再用500核：d-sorted rankbasis
的perchain variance d²ell(ell²-1)/12不依HIGH后缀数，所以Kd_tauτ
在d-sort后为0，得到
 Kd_tauτ=2Md J_d,tau，traceKd/M=E_d。
最终E/J不依M；各d可单独选M，结论同时作用同一个ordinaryarray，
不需全gap共同lcm、不改实际input长度。

所有n,d,g,tau：J_d,tau(F_gx)<=J_d,tau(x)，E_d同样非增。
d|g时 exact d DeltaJ_d,tau =g J_g,tau，
 E_d(x)-E_d(F_gx)=2g S_g=DeltaQ。
nonnegativeallgap a_d，P_a=sum a_dE_d，A(g)=sum_(d|g)a_d：
 DeltaP>=2g A(g)S_g>=2g A(g)W_g。

timeprices a_t,d 的samehistory费用
 sumt2g_t A_t(g_t)S_g(xt)
 <=P0(x0)-PT(xT)+sum_t,d(a_(t+1,d)-a_(t,d))E_d(x_(t+1))，
可再以价格增量正部upper。repricing必须在pass后真实库存付，
不能free reset/给不同ranks另选max。

**502势现在完全解码**：
 Phi_alpha=E1+sum_(dyadic2<=d<n)(dalpha-(d/2)alpha) E_d，
 Phi1=(2/3)sum_(ordinaryinv i<j)(x_i-x_j)(2D(j-i)²+1)。
它不依最初dyadicpaddingM。不要继续将它当不能表达的assignment
黑箱：它是rankspan加权inversion库存，跨度overpayment仍需研究。

原始uniform S_n：P_d(n)=sumr binom(ellr,2)=d q(q-1)/2+r q,
n=qd+r；E E_d=d(n+1)P_d(n)/3，覆盖所有n及不齐chains。只用于
initialoriginal law，后继输出不许resetuniform。

503 audit6870energy、9980divisorbinaryconservation、34254cutmono、
992oldPhi身份、25exactmeans、52212exhaustivebinary、192核diag、
120paidrepricinghistories全部过。
raw W_d库存并非monotone：x=(1,3,2,4,5,0),g3,d2，count2->3，
rankspan7->4。该边界引出504真正的raw regeneration付款。

## §504：exactlag rankexcesshinge clocks、raw退款和foreign生产账

Note scratch-root-rank-excess-hinge-ledger.md；对应module/verifier/
audit stem rank_excess_hinge_ledger。

定义 exactpositionlag L_(ell,r)=sum_(i+ell<n)(x_i-x_i+ell-r)+，
H_(d,r)=sum_(a>=1)L_(ad,r)，整数r>=0。H_d0=S_d。
shiftedhinge cost c(a,b)=(a-b-r)+有Monge defect等于
length([a,b]∩[c+r,d+r])。对X_i与X_(i+ell)的samegchain分别完整
排序，finiteperiodboundary除以copies消失，得到
 L_ell,r(F_gx)<=L_ell,r(x)，所有ell/r/g/n；H也逐项非增。
固定exactlag比只看dchain更细。任何normalized increasingconvex
spanfee都是非负hingemixture，故其inventory也monotone。

rankspan-tail count N_d,r=#dchaininversions delta>=r+1：
 N_d,r=H_d,r-H_d,r+1；raw W_d=N_d0。
 sameactualhistory sum_t(DeltaN_d,r)+
   <=H_d,r+1(x0)-H_d,r+1(xT)。
这支付所有再生，不假设rawcount单调。

每actualcompletegpass的精确退款：
 W_g=H_g0-H_g1=DeltaQ/(2g)-H_g1。
完整word带任意非负乘数b_t，sum bW=sum bDeltaQ/(2g)-sum bH_g1。
不要丢掉refund再把gross当actualmoves。finiteC/root/scans另按
503/499实付C<=W+B，TOTAL<=2W+2B。

### Concave/harmonic fees的有偿生产，不是单调断言

phi0=0、nondecreasingconcave，G_d,phi=sum_inv phi(rankspan)。
kappa_r=2phi(r)-phi(r-1)-phi(r+1)>=0，
 G=phi1 H_d0 -sum_r kappa_r H_dr。
故单passpositive增长<=sum kappa_r actualhingeloss。
rawphi(delta)=1 onlykappa1=1，harmonicphi=H_delta has
kappa_r=1/[r(r+1)]。调和inventory并非monotone：
x=(2,0,3,4,5,1),g3,d2，11/6->2；已exact支付其1/6真实再生。
不能将这个counter当终局负结论；504给完整正向paidregeneration。

d|g时每个g交换在同一dchain内，任意increasingphi的inventory
不增加（端点inversion消失，中间key相关span都变小）。所以
所有positive Gd生产只来自**d不整除g**的foreignpasses：
 B_d,phi<=R_d,phi=sum_(t:d∤g)sum_r kappa_r[H_dr(xt)-H_dr(x_(t+1))]
             <=sum_r kappa_r[H_dr(x0)-H_dr(xT)]。
ranktailcount的生产同样只需foreign higherhinge损耗支付。

固定c_d>=0，Pphi=sum c_dGd，actualgpass清空Gg，自身费用exact
paid，其它d|g只会下降，因此sameword
 sum_t c_g G_g(xt)<=Pphi(x0)-Pphi(xT)+sum_d c_d R_d,phi(T)。
phi>=1时左侧payactualmoves（raw/harmonic适用）。如果另改c_d，
增加持仓仍按503真实postpass库存付repricing，不免费。

原始uniform S_n meanhinge（整数r>=0，m=n-r-1>0）：
 E H_dr=P_d(n)*m(m+1)(m+2)/(6n(n-1))；r>=n-1为0。
 E W_d=P_d/2；E H_d1=P_d(n)(n-2)/6。n1均0。
不能每pass后resetuniform。只表示initial gross/refund均值。

504 audit156340exactlaghinge、70alloriginalmeans、8096fullhistory
ranktailforeignclocks、176raw/harmonic histories、1760exactrebates、
5000independentMonge、1harmonic真实生产付款全过。新代码曾有一个
字典初始化循环key拼写错误，已修正最终exit0并登记；旧冻结源未改。

## 下一实质研究方向与义务

主：504把rankspan过度收费精确扣回rawmoves，且有所有raw/harmonic
再生的foreignhinge账。需要具体fixedschedule的跨gap共享界：
 initial Pphi + sum_d c_d Rforeign + paid repricing +scans 达匹配阶。
不能因为每个hinge只下降就将它复制给所有d免费付款，foreign
预算跨gap复用仍可能大。每个quantity都要sameinitial/samehistory。

可探索对foreignpass/d的hinge亏损构造真正Carleson/endpoint
transport归属；相近rank或spanbin的production需共享总库存。
避免再猜raw/harmonicinventory无条件monotone，反例已冻结。可
使用signedhingedecomposition但所有负coeff/生产必须实际付。

次：497小tail取得/494全ranktransfer/496sameword n,n-1/cap律
依旧是平均NlogN路径。503/504 initialuniformmeans不能替代真实
prefix输出law。主次fullobjective保持，最终matching未解决。
No505 draft，noagents，norunningjobs，continueACTIVE。
