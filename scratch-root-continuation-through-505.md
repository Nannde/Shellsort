# Root continuation through §505

2026-10-16。本goal turn PROGRESS：登记505 shared exactlag clocks、
first-live entry与suffix release、lcm intersection退款。完整普通
input轨道，排除共倍数lag收费，非冗余实际word有严格预算改善。
主ALL-schedule worst matching、次原始uniform INPUT expected
TOTAL NlogN均未解，goal ACTIVE；不complete/paused/blocked。
Root独立、无agents、不读Lean源码/高中生导读，新推导未Lean。
无blocker、无运行process，所有已用exec终态exit0。

用户硬规则：反向结果/反例/模型修正/候选排除不能结束对话（即使
覆盖全部schedules）；只有实质正向结果可结束当前研究回合，
partial positive不等于最终goal完成。规则在goal addendum/indexes。

## 权威登记/冻结

- Main through505，ledger356，README/roadmap同步505。
- scratch-root-sections-174-505-audit.json：1389paired unique tags，
  1191matching file hashes，zero controls/mismatches。
- registration through505已成功，永不重跑。
- 登记notes/modules/verifiers/audits冻结，standalone常重写audit，
  不常规重跑；safeaggregate python verify_registered_sections_root.py。
- 505最终verifier/register/aggregate终态exit0。
- 506有未登记模块/实验（下述），没有proof note或registration。
- through504继承503–504；through502继承500–502；更早由其checkpoint
  继承。原scope保持，不缩为clock/单family命题。

## 原目标和已知complexity boundaries

ALL input-independent合法fixed gap words，任意order/repeats/passcount。
Poonen worst C lower Omega(N(logN/loglogN)^2)，Pratt upperNlog²N，
matching仍open。187 allword moves lowerNlogN，不能减无界scans
得到moves更强lower。

496已登记allN固定word，原始uniformINPUT TOTAL mean
O(Nlog^(3/2)N)，实际W/C/scans/prefix全付。离线exact合成可极慢，
未声称含合成的高效uniformalgorithm。WORD和INPUT随机性分开。
次NlogN仍open；497 smalltail真实prefix acquisition仍未解决。

## 503–504必要接口

ordinary x，J_d,tau是same dchain invertedpairs跨thresholdtau；
S_d=sumtau J_d,tau=sum_inv rankspan；E_d=2d S_d=Q-Q(F_dx)。
503所有d/g/tau的J/E沿任意completepass不增，d|g时
d DeltaJ_d=g J_g exact。502Phi直接是E的dyadic正组合，独立padding。
它是实际weighted inversion inventory，不是神秘assignment黑箱。

504 exactlag L_ell,r=sum_(i+ell<n)(x_i-x_(i+ell)-r)+，r>=0integer，
所有L在任意g-sort不增（shiftedhingeMonge+periodblockboundary）。
H_dr=sum_a L_ad,r。rawinventoryW_d=H_d0-H_d1，ranktailcount同理，
全部positivebirths由higherhinge耗散一次付。exactactual W_g=
DeltaQ/(2g)-H_g1，必须保留excess refund，比较scans另付。

phi normalized increasingconcave，G_dphi=sum_inv phi(rankspan)，
kappa_r=2phi(r)-phi(r-1)-phi(r+1)>=0，
G=phi1 H_d0-sum kappa H_dr。d|g时任意increasingphi的G不增；
foreign(d∤g)可能生产，positive增长<=sum kappa actualH损失。
harmonicphi不是monotone，反例和有偿生产已在504。
固定c>=0的fullword fees<=Pphi0-PphiT+foreignbudget，phi>=1时
payactualW，TOTAL<=2W+2B，B=sum(n-g)+。

## §505本轮registered positive theorem

Note scratch-root-live-gap-clock-cover.md。
Module/verifier/audit stem live_gap_clock_cover。

Defectclock D_ell^phi=phi1 L_ell0-G_exactlagphi=sum kappa L_ellr>=0，
沿任意completepass单调。raw时L_ell1，harmonic为全rankhinge正混合。

### lcm absorption排除共同lag并扣额外交集储备

m=lcm(d,g)，k=m/d；F_g F_m=F_g。先作m-sort只是分析factorization，
不添加实际pass。503 conservation+后续H_d0单调给
  H_d0(x)-H_d0(F_gx)>=k H_m0(x)。
所有ell同时为d/g倍数的Dclock在gpass后为0，故signed增长上界
  G_dphi(F_gx)-G_dphi(x)
    <=sum_(d|ell,g∤ell) DeltaD_ell - C_d,g，
  C_d,g=G_mphi+phi1(k-1)H_m0>=0。
**共g倍数lag不参与foreign收费**；intersection credit还额外扣回，
不可丢掉后说同样尖锐。m>=n时库存0。

### retained closure与live obligations

S_t=真实前tpasses保留的positive additive closure截断[1,n)。
prefix取得费用已经在actualword中实付，没有free sortedinput。
U_t={d:c_d>0,d未在S_(t+1),d∤g_t}；取得后Gd=0，整除相关Gd不增。
确定性load（只依word/n/c）：
 a_t(ell)=1_(ell未在S_t,g_t∤ell) sum_(d∈U_t,d|ell)c_d。
已heldell的clock0，删除其未来空load；当前g倍数lag由lcm排除。

 R=sum_t,ell a_t(ell)[D_ell(x_t)-D_ell(x_(t+1))]，
 C=sum_t sum_(d∈U_t)c_d C_d,g(xt)。
同input任意word有
  sum_t c_g G_gphi(xt)<=Pphi0-PphiT+R-C。
phi>=1、c_g>=1则pay全部actualW，C_key/scans另付。
所有d的来源先归并到同一个ellclock，不能分别给它们独立max。

### first-live entry一次购买、suffix-load下降退款

tau_ell=firstt witha_t(ell)>0，lambda_t(ell)=max_(u>=t)a_u(ell)。
tau后lambda只下降，所有Dclockloss>=0，因此
 R<=U=sumell[
   lambda_tau D_ell(x_tau)-lambda_(T-1)D_ell(x_T)
   -sum_(t>tau)(lambda_(t-1)-lambda_t)D_ell(x_t)]。
真正首次需要时买实际剩余库存，terminal和负载降价时退未用库存。
同clock不在每pass重买。若U0从initialt0就提早购买，则
 U=U0-sumell lambda_tau[D_ell(x0)-D_ell(x_tau)]。
R<=U<=sumlambda_tau(D_tau-D_T)<=sumlambda0(D0-DT)。
所有entrytime/lambda只依预定word；Dentry是同input真实prefix量，
不能重新假定uniform。

全word bound W<=Pphi0-PphiT+U-C，TOTAL<=2W+2B。
最终matching需要同一个fixedword对所有x定量界上述completebudget。
本节未声明initial/divisorload/entry quantities已有matching阶。

原始uniformS_n initialclock exactmean：
 E D_ell=(n-ell)/(n(n-1))*sum_delta(n-delta)[phi1 delta-phi(delta)]。
只适用initiallaw，实际entrymean仍需prefix推送证明。

### 强核验与非冗余正向例

505 audit1720同inputhistories、10788actualheldpasses、360distinct
legalfullwords+360保留未来义务的incompleteprefixes，190无通用
空趟fullwords，20160独立lcmabsorption/spanlower/refund，4480
independentcoinclosures；15alloriginalclockmeans全部通过。
350terminalpotential和75terminalclockrefund非0，测试并未只用
sortedterminal来掩盖边界。reverse8/word(4,3,2,1)无通用noops且
有严格preentrycredit。61positiveintersectioncredits，361positive
preentrycases；4no-op-freewords有严格新退款。

明确fixture n8 x=(7,0,2,4,1,3,6,5)，word(3,2,1)，harmonicphi，
c=1：oldliveR103/30，newsharedR103/30，lcmcredit3，净13/30。
这不是靠先gap1排序/删除语义redundantpass产生的改善；也不代表
asymptoticorder改变。

## 506 unregistered concave-cap optimization experiment（不要误报突破）

文件：scratch_root_optimal_rank_cap_budget.py、
verify_root_optimal_rank_cap_budget.py、
scratch-root-optimal-rank-cap-budget-audit.json。没有proof note/register。
当前verifierterminalexit0，未冻结，可继续修改。

推导：归一化increasingconcave phi0=0,phi1=1，slopes s_k递减，
mu_k=s_k-s_(k+1)>=0（末s_n0）形成probability，
phi(delta)=sum_(k1..n-1)mu_k min(delta,k)。
固定x/word/c，505所有entryloads/lambda与phi无关，P/U/C都线性
phi，因此完整B_phi=P0-PT+U-C是capbudgets的convexaverage。
最优concavefee可在onecap min(delta,k)达到；其defectclock恰为
single L_ell,k。harmonic权重mu_k=1/[k(k+1)]、末1/(n-1)。
这是清楚的finite extreme reduction，但**尚未找到优于raw端点的
实际budget**：540decompositions、1644singlehinge、270fullhistories，
257strictlybetterthanharmonic都通过，但0strictlybetterthanraw、
0interioroptima；当前allbestk1。不能把samples0当raw永远最优的
证明，也不要把只好过harmonic（旧505本来就允许raw）说成新上界。
一个潜在witness记录取错旧list项的分支已改为记录当前input；
需使用新verifier输出时重跑未登记506（不是登记冻结脚本）。

可选下一步：证明/否定Bcap随k单调；或先评估505对具体schedule
家族真实entryclock与跨尺度sharedload的量级，不在形式优化里
消耗研究回合。保留有用极点推导但不要急于登记弱的“优化框架”。

## 下一主次实质方向

主：505给跨gap共享和lcm退款，但还缺schedule家族的matching
load/entry/credits定量。firstentry可接heldsemigroup/出生带约束；
同clock的lambda允许divisorcongestion但不能无证压到常数。
不许分别取每个ell/rank的最有利input后sum，也不许free重新购买。
要维持actualbinary、全部divisoratoms、rank×residue、blockstitching
和actualcomparisons/scans的完整义务。

次：497smalltail acquisition尚未得到；494/496的allrank transfer/
同wordn,n-1/cap law与prefix/scans仍有效。initialuniformmeans
不能替代真实prefixlaw。全部最终目标继续ACTIVE，无blocker。
