# Root continuation through §533

2026-10-16。本 goal turn PROGRESS：任意有限m-sorted输入的精确maxQ、
centroid block来源、heldanchor的sharp局部能量cap，以及runninggcd1后
仍使用retainedclosure的lcm framepath upper已登记。不是只给负结果。
主完整 ALL合法 input-independent gap schedules 的最优matching仍ACTIVE。
Root独立，不用子代理，不读具体Lean/高中导读。用户要求只有实质
正向成果可阶段结束；局部positive不代表整个goal完成。

## 权威状态与冻结

通过533，总账384。主文/README/roadmap/ledger同步。
safe aggregate174–533：1664paired unique formula tags、1276matching
file hashes，0controls/mismatches。最终新verifier terminalexit0（7.1秒），
registration533 terminalexit0，aggregate terminalexit0。
本轮探针session85291早已terminalexit0（N到8穷举完），无liveprocess。
无534草稿或registration。

新 frozen：
- scratch-root-held-anchor-energy-switch.md
- scratch_root_held_anchor_energy_switch.py
- verify_root_held_anchor_energy_switch.py
- scratch-root-held-anchor-energy-switch-audit.json

scratch-root-register-533.py已成功，永不重跑。所有registered notes/modules/
verifiers/audits冻结，standaloneverifiers往往覆盖audit，勿例行重跑。
Safe pure imports、python verify_registered_sections_root.py可。
through532/531/530/529 checkpoints保持前文详细接口。

## 新533：全部m-sorted普通输入的精确finiteQ

Q=sum(i-x_i)²；maxQ等价于min sum i*x_i。按numericrank读物理
positions是m个increasing chains的unitjobs，weight=i。
选平均weight最高的整chainA提到front：跨过B的pairregion中，Aweights
配对次数随chainindex不减，Bweights次数不增，Chebyshev使交换cost
<=pairs*(meanB-meanA)<=0。归纳得到一个wholechainblock optimum，
blocks按物理centroid mu_r=r+m(n_r-1)/2降序赋低numericranks。
这是所有linear extensions的max，不只是block优化。

N=m a+b，0<=b<m。较早bchains长a+1，其余长a。
scores差共同常数后是r+(m/2)1_(r<b)。
baseline residue-descendingblock输入Q_rb可由两段Faulhaber二次和O(1)算。
long r<b与short s>=b若delta=s-r<m/2，交换block优先级增加
a(a+1)(m-2delta)。这种crossboundary距离数min(delta,b,m-b)；
故maxQ=Q_rb+a(a+1)*sum_delta1..floor((m-1)/2)(m-2delta)min(delta,b,m-b)。
修正和在u=min(b,m-b),v=min(u,h)处分段，闭式
m S1(v)-2S2(v)+u[m(h-v)-2(S1(h)-S1(v))]。
新modulemaximum_sorted_Q全程O(1)exact arithmetic，无m数组。
m1给0、m>=N给N(N²-1)/3、N0给0，非multiple边界精确。
centroid_block_witness只展开min(m,N)个有位置chains，预算不足UNKNOWN。

## 任意heldanchor的sharp localrankcap

沿532 E_e=e/2 sumQ_local。heldq、e|q时m=q/e，实际e链真m-sorted。
N=eL+t：Phi(N,q,e)=e/2[t Q_m*(L+1)+(e-t)Q_m*(L)]。
这是exact conditionalmax：各echain用对应centroidsource，分配不同
连续globalrankblocks，全部q-order同时持有。取得q费用不能免费。

S_t是实际prefix positive additiveclosure [1,N)，原始所有passes保序。
barE_e(t)=min(C_e, min_(q inS_t,e|q)Phi)。C_e为532universalcap。
>=N vacuous orders由C_e baseline覆盖，未执行非法pass。
runninggcd即使早变1，旧q仍在S_t；因此barE不随其坍缩丢约束。
多heldanchors取min是safeupper，不声称jointclass exactoptimum。

## 任意proofframe切换，真实word不变

每passg_t选择分析e_t|g_t，choice只依N/word，不改gap或观察input。
localexcessX_t>=0，真实等式：
W=E_e1(x0)/g1-E_eT(xT)/gT
  +sum_(t<T)[E_eNext(x_t)/gNext-E_eCurrent(x_t)/gCurrent]-sumX_t。
所有switch同一checkpoint，negative/terminal都是真refund不能重复。

oldframee/newf，alpha1/gold,beta1/gnew，l=lcm(e,f)：
betaEf-alphaEe=(beta-alpha)El+beta R_(f,l)-alpha R_(e,l)。
共享lcm fineintersection只reprice一次，R非负by532。
safe deterministic switchupper
T_t(e,f)=min(beta*barEf,
              positive(beta-alpha)*barEl+beta*min(C_f-C_l,barEf))。
l>=N时El=C_l0，所有finite不齐chains仍精确。

所有divisors e|g_t做有限DP，startC_e/g1，trans上式，min终价得
rawframeupper。它只优化已证certificate relaxations，不是exactworst
runtime optimizer，也不是freefuturecostoracle。
另一upper是531 m-sortedchaincap：每个heldq使gchain m=q/gcd(q,g)
sorted，单pass取allheldq upper之min。最终取rawframe、passupper和、
globalInv cap的min；C<=W+scan，TOTAL<=2W+2scan，扫描与取得全付。
DP有N/pass/workbudget，UNKNOWN无partialbound，scalarQ无输入数组。

## 正向有限证书校准

N12 word(5,8,4,6,9,1)，默认gcd从N开始首gap5已1。
新path(5,8,4,6,1,1)，rawframeupper168，组合heldpass bounds后
Wupper56；532通用证书66，strict56<66。
这是valid allinputupper的数值改进，不是actualmax=56，更非渐近阶改善。
该path在gcd1后仍用已付held8之类的orders，证实接口不再卡在gcd链。

## 拒绝的未注册hypothesis（不要复活，不影响504正确结果）

曾检验local L_d=sumQ_local/2的positivebirth<=H_(d,1)globalexcessclockloss。
N<=8穷举未反例，N9..40随机也未反例；定向search找到N24：
x=(18,0,13,2,6,8,1,9,3,16,4,14,7,21,12,11,23,22,17,5,20,10,19,15)，
d4,g11完整pass localLbirth3，clockloss2。candidate FALSE，从未注册。
此处只拒绝localQ版本，**504未加权I_d birth由H_d1loss付款仍成立**。
同理foreigndefectH_d0-L_d不普遍monotone（N5 oldprobe有birth）。
533最终positive proof不依赖这些hypotheses，使用独立的centroid极值与
带实付switch。所有小值表只能验实现，不能外推一般clockmonotonicity。

## 新核验最终terminalpassed，冻结后不重跑

46233原始permutations中136329heldentries/44exactmaxQtables；
4040centroidextremizers/36550独立blockorders；52209conditionallocal
energychecks/96simultaneousattainers；6984signedlcm switches；
330fixedwordcertificates/990独立standardinsertionhistories/2541实际
persistentanchor转换；strictfinite56<66；1rejectedclock校准；
3O(1)scalarN到2^10000、3UNKNOWN无partial、4非法拒绝。

## 下一工作，保留完整goal

533给持久旧orders与epoch/frame reprice的有限可算包络，没完成
allinput成长schedule的matching。下一步把530 jointCRT caps（当前
DP尚未集成）、532带符号refund/triangularoccupation加入正switch
松弛，研究能否用有解析模式的frames/epochs保持actual同源小预算。
不可把finiteDP输出当allN proof，也不可把每一步独立upper称attained。
主Poonen/Pratt窗口和move-only最终最优仍未闭；518–519项目内uniform
原始INPUT平均TOTALTheta(NlogN)状态不变，未Lean/外部审阅，不混WORD。
