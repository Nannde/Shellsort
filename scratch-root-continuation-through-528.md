# Root continuation through §528

2026-10-16，本 goal turn PROGRESS：新增 actual-moves cubic dual、
bounded-queue 全参数 finite sandwich、同源 leading matching 与全部
divisor 缩放。主完整 ALL 合法 fixed schedules worst moves/comparisons
matching 仍 ACTIVE。独立工作，不用子代理，不读 Lean 源码/高中导读。
用户终止规则已在 goal addendum/README/roadmap：只有实质正向结果才
可阶段结束，反例/否定/勘误/复核不够；本轮新增证明满足正向进展，
不是完整 goal 完成。

## 权威登记

通过528，总账379，主文/README/roadmap/ledger已同步。
safe aggregate174–528：1619 paired unique tags、1261 matching hashes，
0 controls/mismatches。新 verifier terminalexit0（9.9秒），registration
terminalexit0，最终 aggregate terminalexit0。无研究 live processes。
注册时新 note 的内部 `## 1.` 等标题触发 aggregate 把其误认全局节号；
仅将新528内部七个标题改为 `###`、同步新528主文副本，随后 aggregate
全过。不重跑 registration。through527 内容/所有旧 frozen 文件未改。

新 frozen 文件：
- scratch-root-bounded-queue-actual-insertion.md
- scratch_root_bounded_queue_actual_insertion.py
- verify_root_bounded_queue_actual_insertion.py
- scratch-root-bounded-queue-actual-insertion-audit.json

scratch-root-register-528.py 已执行成功，永不重跑。所有 registered
notes/modules/verifiers/audits 均冻结；standalone verifier 会覆盖 audit，
不要例行重跑。安全 pure imports 和 python verify_registered_sections_root.py
可用。没有529草稿。

## 新528精确结论

q>=2，整数a>=2,b>=1；r=aq-1,g=bq+1,C=a+b，S=<q,r,g>。
H=rg/C=qrg/(r+g)。设 I(S)=sup_allfinite W1/N。

UI=H/6+H/(4q)+C/12+3(q-1)/4+(q-1)(q-2)/(12H)。
LI=max(0,H/6-H/q-C/8-(q-1))。
ALL N/ALL ordinary S-held inputs：W1<=N UI。
527同一packed合法q-cycle真实smaller-endpoint 1-pass fee均价DI：
LI<=DI<=I(S)<=UI。
fixeda/b下 I(S)=ab q²/[6(a+b)]+O_ab(q)。
finiteq不声称packedcycle exact optimum；旧长criticalcycles边界保留。

### cubic actual-moves dual，全参数证明

真实rankcounts a_s，beta_s=s+q a_s，m=meanbeta,c=beta-m，
V=meanc²，M=V/2-(q²-1)/24。
真实较小端点fee f_j=sum_s ceil((beta_j-beta_s)/q)_+
=(c_j+mean|beta_j-beta_s|)/2+epsilon，0<=epsilon<=q-1。

Psi=(1/2-(q-2)/(2H))*M+sumc³/(6qH)。
DeltaPsi=c_j/2+(c_j²-V)/(2H)+(q-1)/4-(q-1)(q-2)/(12H)。

完整S约束使物理residue闭合polygon每条Delta在[-r,g]。
连续uniformtime高度Y在hull内density>=1/H；关键全分布不等式：
E|v-Y|/2+[VarY-(v-EY)²]/(2H)<=H/6。
证明将额外测度保持mean搬到hull端点，归一hull[0,h],0<h<=1，
端点h质量B，平方恒等式：
1/6-F=h²(B-B*)²+(1-h)²[4h³+5h²+12v(h-v)]/(48h²)>=0，
B*=[h²(1-2h)+h(2v+1)-2v]/(4h²)。
不是独立rank maxima。

顶点经验X与polygonY有同mean；VarX-VarY=meanDelta²/6；
abs梯形差<=mean|Delta|/4；meanDelta²<=rg，mean|Delta|<=2H/q。
由此离散functional<=H/6+H/(4q)+C/12，给每真edge f<=UI+DeltaPsi。
任意N=qL+t的初末beta multiset均为q个连续整数的平移；M=sumc³=0，
Psi两端精确0，ALLN upper无endpoint常数，无Ndivisibility假设。

### 同源lower/finite bridge与rankspan refund

527 packed z在r-order的边界polygon斜率-full -g /partial /zero +r。
partialchord换为先-g后+r的单尖谷，理想triangle高度H，其时间分布
恰uniformheight。chord/triangle W1距离<=C/8，顶点/polygon<=H/q。
故初始pairwise abs半平均>=H/6-H/q-C/8。
真q-cycle每residue仅增一次，active尚未加，别的counts已加0/1，
f比初始最多降q-1，得DI>=LI。没有只检查初始cut替代全cycle。

复用527同一ordinary X_N，T=max initialcounts<=Cq，
ell=max(0,floorN/q-T)，bridge qT=O_ab(q²)。
(N-q(T+1))+LI<=ell q DI<=W1(X_N)<=max_ALLheld W1<=N UI。
所以maxW1=ab*Nq²/[6C]+O_ab(Nq+q⁴)，
q->infty,q²=oN时sameactualsource leading匹配。
同一X_N也实现527Qleading：Q~N H²/12，W1~N H/6，
真实平均交换rankspan Q/(2W1)~H/4。
精确504excess X_(1,1)=Q/2-W1，能量粗计moves会多Theta(q²)因子。
不是另选一套Q/另一套W来源。

### 全部d缩放与paid prefix

held dq,dr,dg时每真实d-chain局部秩满足S；链长可不同，sum=N。
Wd<=N UI，Cd<=N UI+(N-d)+，TOTALd<=2N UI+2(N-d)+。
单个d下的普通来源按各链赋互不相交秩块，lower(N-dq(T+1))+LI。
不能加总不同d各自来源当commoninput下界。

真实P取得orders时 TOTAL_(P,d)(x)<=TOTAL_P(x)+2N UI+2(N-d)+。
取得prefix绝不免费。特殊来源X_N已heldS，P_N=(q,r,g)删除>=N项
真0moves，但C=scans=sum(N-gap)全部付；word(P_N,1)在该来源
TOTALleading ab*Nq²/[3C]，不是完整word_ALLinputupper。
N1空word，d>=N删空趟，不借越界pass破坏合法word。

## 新验证（已完成不重跑）

2 allparameter symbolic identities；17完整模型/9483全部边、独立LOW
fee、exactpolygon；17 exact global move prices上下夹住。
176actualpackedmovecycles，3 huge100bitheightcompactcycles。
46233小permutations，3250heldinputs/1739nonmultipleN。
223 finiteordinarysources/220nonmultiple/66nonemptycycles，
223 literal真实交换rankspan与paidfixedpointprefix histories。
12divisorscaled sources，36随机原始输入付费acquisition+suffix。
1305exactcontinuum endpoint cases，3 scalarq到2^10000无图，
2UNKNOWN无partialclaims，4invalidparams拒绝。

## 下一步与未完成边界

through527 checkpoint保留518–527上下文。518–519内部uniform原始INPUT
平均TOTALTheta(NlogN)状态不变，未Lean/外部独立审阅，不混WORD随机。
main worst Poonen/Pratt comparison gap和任意word move-onlymatching仍open。

528已将527geometry接到actualmoves，而非又一纯energy局部定理。
下一步应处理这些moves cubic dual在真实已付prefix层级间的再生/转移，
以及如何在一条固定schedule上共享多divisor、多scale付款；不能把
independent perstage maxima或各自来源加成allinput/commoninput结论。
不恢复q步cycle普遍exact、免费order acquisition或随机WORD=>固定
ALLinput upper的旧错误。允许非传统schedule形式，完整goal保持ACTIVE。
