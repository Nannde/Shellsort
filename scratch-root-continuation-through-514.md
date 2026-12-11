# Root continuation through §514

2026-10-16。当前goal turn PROGRESS：514任意oldinteractiongraph的
future-stableprogress、maximalbadpair反链、actualevent共享mincut
二倍certificate已登记，并有明确infiniteguardfamily常数修复证书。
上一513亦PROGRESS。主ALL-scheduleworst matching、次原始uniform
INPUT TOTALNlogN仍OPEN，goal ACTIVE，不以checkpointcomplete/
paused/blocked。root独立，无agents，不读具体Lean源码/高中生导读。
新增未Lean。无blocker/liveprocess，最终exec均exit0。
用户硬规则：negative/反例/模型修正不能单独结束对话；只有实质
positive可结束当前回合，partialpositive不能完成最终goal。

## 权威登记/冻结

- Main through514，ledger365，README/roadmap同步514。
- scratch-root-sections-174-514-audit.json：1484pairedunique tags，
  1218matching hashes，zero controls/mismatches。
- registration through514全部成功，永不重跑。
- registerednotes/modules/verifiers/audits冻结，standaloneverifier
  会重写audit，不常规重跑；safeaggregate python verify_registered_sections_root.py。
- 514文件stem stable_progress_event_cut；note/audit为hyphens。
- through513继承independentchainprogress、forest/singleoldgapexactDP；
  through512继承511/512prefix/binaryrepair与mincut；through510
  继承509canonical/fullchaingrammar，503–505共享clocks等。
- 旧未登记optimal_rank_cap_budget实验仍未注册，与新506–514分开。
- 原目标完整，不缩为当前stableclass/repairselector或求值算法。

## complexity边界保持

Poonen worstC lower Omega(N(logN/loglogN)^2)，Pratt upperNlog²N，
matching仍open；187 unrestrictedmoveslowerNlogN。
496 allN固定words原始uniformINPUT TOTAL O(Nlog^(3/2)N)，W/C/scans/
children/prefix都已付；离线exact synthesis可极慢，非高效uniform
合成定理。514未改全排序mean阶。WORD随机/reference随机与原始
INPUTlaw严格分开。

## 513进度库及514稳定定义

sourcex普通rankpermutation，targetz持全部oldS和g；canonical
v=L_g(x,z)，每个gchain沿source真实insertionprefix记录k0..W_r。
partialreferenceY^kappa用每chain当前numericlabels，actualF_gY=z。
progresscost c_r(k)=2lambdaE_r(k)+(lambda-alpha-beta)k+beta rho_r(k)，
lambda>=alpha+beta，E是真rank-excess耗散、rho是真rootrecorddrop。
Y持S时candidateactualprice−baseline<=Omega(kappa)=sum c_r(k)。
513库包含511globalprefix与512binarywholechain choices；forest/
singleoldgap求值polynomial，一般multipleoldgraph原来仅bounded枚举。

**514新定义**：kappa futurestable iff对所有kappa<=ell<=W的独立
后续progressvector，Y^ell都持全部S。fullvector总可行。
stableclass⊆ordinaryfeasible，Omega_st*可能严格大于513Omega*。
新二倍保证只针对stableweightoptimum，不针对513普通progress、
510exactfiberDelta或actualsortingcost。该范围不可模糊。

## 精确frontier与event模型

同链unarydomainD_r的stablethreshold tau_r=1+maxinvalidlevel，
无invalid则0。跨chainpair的B_rt是513全部真实oldedges联合表。
Bad_rt取其coordinatewise-MAXIMALpoints P_rt，反链size
<=min(W_r+1,W_t+1)。stable iff全部kappa>=tau，且对每(a,b)∈P_rt
满足(kappa_r>=a+1) OR(kappa_t>=b+1)。
proof：任何futurebadpair都被某maximalbadpair支配；反之badfrontier
自己就是futurecounterexample。不要假ordinarycompat矩阵行是interval：
oldS3/6,g2，x(0,5,1,3,6,2,4),z(0,2,1,3,4,5,6)，row0为T,F,T,T。
按a降序、每行查largestbadb，仅保strictnewmaximum即可exactfrontier，
不需globalprogressproduct。单row查询没有用未证monotonicitysearch。

每actualsuccessfulsourceevent(r,k)建一个binary e_rk=1 ifflevel>=k，
prefiximplication e_(k+1)=>e_k；costincrement
b_rk=2lambda(A−B−1)+(lambda-alpha-beta)+beta1_root>=0。
sum b*e=sumc_r(level)，每actualevent只建一次softcapacity，多个
oldconstraints引用同一event共享付款，不重复买库存。
unarythreshold强制eventtau；badfrontier给cover e_(a+1) OR e_(b+1)。
超过chainfulllength的literal恒FALSE，变成force另一literal；
full/full不能bad因为targetz合法。eventmodel与stablelevels是bijection。

## 任意oldgraph的polynomialcut与实际费用边界

复用512双份mincut，把vertices从chains换为actualevents。每event
softweight b，prefiximplication、badcover、force都hardarcs；
hardcap2sum b+1，all-events-on合法cost2sum b，minimum不割hard。
ORround左右copyselection保prefix/cover/force，恢复真levels。
mincutD给 D/2<=Omega_st*<=Omega(cutlevels)<=D<=2Omega_st*。
copyagreement时cost=D/2=Omega_st*exact，否则只标twoapprox。
lowerD/2只对stableWEIGHT，非actualDelta lower。
cut生成Y真持S、F_gY=z，保actualW/C/distancecandidateupper；
stable还保证其reference随后任意chainprogress始终持oldS。
这不保证sourcepartialX也持S、不保证其他gapoperation保此特殊轨道，
后续price增加仍需从同一stock付款，不免费repricing。

事件数T=sumW_r<=n(n−1)/2，F=sum|P_rt|。frontierwork
O(sum m_r+sum_pair m_r*m_t*(1+b_rt))，m_r=W_r+1；
cutvertices2T+2，arcsO(T+F+q)，EdmondsKarpO(VE²)。
fulltrace最粗O(n³)，intcapacitybitcost另计；任意interactionwidth
都polynomial，无低treewidth假设，不宣称实际百万N可用。
trace/compileworkbudgetUNKNOWN；exact_stable只在显式Cartesian
limit内作验证oracle，polynomialcut不依赖它；不返回sample伪最优。

## 正向infiniteguardfamily与scope校准

q>=2,n4q，old3q/new2q。residue0四sites放base(0,3,2,1)，
target(1,0,2,3)。其余r1..q−1，first/thirdquartergchain使用low
rankinterval[4,2q+2)，second/fourth用high[2q+2,4q)，source两chain
均inverse，target升序。所有payloadoldedgeleft始终low、righthigh，
故在所有independentfuturestates都ordered。base只有一个实际
oldconflict，选其3>1event即可修复，movesweight2。
每payloadeventspanq−1/excessq−2，共2(q−1)个，所以
 Omega_st*=Omega(cut)=2，D4；coarse2H=2+4(q−1)(q−2)。
actualcandidatecorrection也2，reference普通可重放。N512/q128：
coarsestock64010，stableeventcertificate2。背景actualsorting费仍
支付，修复证书常数不等于全sortingcheap。

明确stable增价fixture：oldS2/4,g3，x=(4,0,5,1,6,2,7,3)，
z=(1,0,2,4,3,5,7,6)。513普通progressopt0，514stableopt12。
不能说514对所有source/targets支配513/511/512；它多给continuation
稳定性和allgraphpolyalgorithm。可分别求可行witness后取actual
candidateprice最小，但不能混各witness的不同terms。

## Audit、登记与下一步

5304allfutureorthant↔frontierequivalences；2256exactstableminima/
cut2approx，12316eventmaskbijections、2108independentALLcopy
minima、2076copyagreementexact。2256ordinaryfeasible重放与510
exactfiberinterval；35largermultipleoldgraphcases、1050random
independentcontinuations保持oldorders，30sameactualold-growth
history账。69strictstablepricegaps、8guardfamily参数n8..512，
compile/exactoracleUNKNOWN真触发。finalverifier/register/aggregate
全部exit0。旧冻结源/旧verifiers未改/未重跑。allsize由note514.1–9
证明，非sampleextrapolation。新增未Lean。

当前正向接口：任意oldconstraintgraph的共同event付款与可继续
referencecheckpoint已有polynomialcertificate；下一核心仍是
选中events/optimalstableweight跨sameactualword的累计occupation。
需要连接503–505sharedexactlagclocks、actualrefunds与Abel–Carleson
结构，或证明某个真实prefix下stabletargetprice小。不能用polynomial
求值冒充数值smallbound，不能把同passeventsharing冒充跨time免费
重用initialstock。targetmultimin必须同一baseline-min目标，或另付
targetprice；prefixW/C/scans、全部arbitraryN与schedule量词保留。
主次goalACTIVE，无agents。
