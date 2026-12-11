# Root continuation through §530

2026-10-16。本 goal turn PROGRESS：CRT 完整 retained class 的最大
rank-state variance 精确张量化；actual moves 匹配阶、energy 首项匹配，
同源真 cycle/任意有限N来源、逐级真实prefix divisor类与取得费已登记。
主完整 ALL 合法 input-independent schedules worst moves/comparisons
matching 仍 ACTIVE。独立，不用子代理，不读 Lean 源码/高中导读。
用户要求只有实质正向结果可阶段结束，反例/复核/勘误不够；本轮是
新的 positive theorem，不是完整 goal 完成。

## 权威状态

通过530，总账381，主文/README/roadmap/ledger同步。
safe aggregate174–530：1637paired unique formula tags、1267matching
file hashes，0controls/mismatches。新最终verifier terminalexit0（13.3秒），
registration530 terminalexit0，aggregate terminalexit0。最后verifier
session27823已terminalexit0；无live研究process，无531草稿。

新 frozen：
- scratch-root-crt-tensor-rank-budget.md
- scratch_root_crt_tensor_rank_budget.py
- verify_root_crt_tensor_rank_budget.py
- scratch-root-crt-tensor-rank-budget-audit.json

scratch-root-register-530.py已成功，永不重跑。所有 registered notes、
modules、verifiers、audits冻结。旧standalone verifiers往往覆盖audit，
勿例行重跑。Safe pure imports与python verify_registered_sections_root.py可。
through529 checkpoint详述529，through528/527详述528与518–527。

## 新530的真实 retained class

两两互素radices m_i>=2（允许composite），q=prod m_i，u_i=q/m_i，
h_i=q+u_i，S=<q,h_1,...,h_k>。
CRT digits0<=c_i(s)<m_i由s=sum c_i u_i modq唯一确定。
精确Apéry w_s=sum c_i(s)h_i（模m_i强制coefficient>=c_i）。
A=maxw=sum(m_i-1)h_i，genus=(A-q+1)/2，conductor=A-q+1。
V*=sum h_i²(m_i²-1)/12，R=(q²-1)/12。
这些scalar O(k)exact arithmetic，不建q数组。

### 最大pointwise方差精确张量化

任意S-held rankcounts a_s给beta=s+q a_s。视为CRT product grid上同一个
确定函数，uniformresidue的c_i独立（不是随机INPUT/WORD）。
h_i-order使每条coordinate cycle y_(j+1)-y_j<=h_i。
长度m循环的最大variance=h²(m²-1)/12：slacks z_j=h-Delta y_j>=0、
sumz=mh；variance凸二次最大在simplex vertex，vertex为0,h,...,(m-1)h。
Efron–Stein/ANOVA：Varbeta<=sum_i EVar_i<=V*。
beta=w是同一个additiveprofile，所有坐标同时取等；a_s=(w_s-s)/q
是合法S-ideal，maxa=T=floor(A/q)，不是独立各输入的max相加。
最大rankmoment M=(V*-R)/2精确；ALLfiniteQ<=N(V*-R)。
不可把intrinsic cycle energy price误当pointwise variance替代V*。

### 新通用variance-to-moves cubic（不限CRT）

若q-held class全rankstate方差<=V*，任意H>0选同528/529
Psi=(1/2-(q-2)/(2H))*M+sumcenteredbeta³/(6qH)。
active c、当前V时，Jensen Eabs<=sqrt(c²+V)，
H/8-[sqrtz/2-z/(2H)]=(2sqrtz-H)²/(8H)>=0。
真实edge f<=UV(H)+DeltaPsi，
UV(H)=H/8+[V*+(q-1)(q-2)/12]/H+3(q-1)/4。
初末Psi精确0，ALLN W1<=N UV。
最优实数价 sqrt([V*+(q-1)(q-2)/12]/2)+3(q-1)/4。
纯模块用H=ceil sqrt(8[V*+...])，rationalUV超最优<=1/8。
可取old304halfgenus=(A-q+1)/4的min，但逐edge cubic只能用UV，
不能把halfgenus的较小价塞进同一cubicdual。

## 同源真实q-cycle、两种费用与有限普通输入

初始a=(w_s-s)/q，按w_s严格递增order每residue加1次。
任意tight generator constraint beta_t=beta_s+g有g>0，所以source
先于target。非tightslack是q正倍数，一次增q不会破坏；全部qedges
真合法，最终a+1回同一normalizedstate。不是只看初始cut。

排序beta=b0<...<bq-1，P=sum_i<j(bj-bi)。
DI=[sum_i<j ceil((bj-bi)/q)-q(q-1)/2]/q，
Kcycle=V*+R-P/q。
P/q²-(q-1)/2<=DI<=P/q²。
模块用Fenwick O(qlogq)算真fees，moments用真DeltaM递推，不用大图。

同一w分布B=sum h_i C_i，Z=B-B'独立uniformcoordinates。
各uniformfourth<=3variance²，故EZ4<=3(EZ2)²，EZ2=2V*。
Hölder/Cauchy：sqrt(2V*/3)<=EabsZ=2P/q²<=sqrt(2V*)。
于是intrinsic final1price I>=DI>=max0[sqrt(V*/6)-(q-1)/2]；
Kcycle>=V*+R-q sqrt(V*/2)，K(S)<=V*-R。
scalar lower的sqrt向保守方向取整，负则0，不伪报正lower。

沿q增长的任意两两互素radixfamily：V*=Theta(q²sum m_i²)，
q/sqrtV*->0，所以
**I(S)=Theta(q sqrt(sum m_i²))**（moves匹配阶，非匹配首项），
**K(S)=V*+O(qsqrtV*+q²)~V***（energy首项匹配）。
两者都限定已持S的入口，不是所有schedule的最优复杂度。

finiteN：初始ideal按physical递增填秩，ell=max0(floorN/q-T)个真cycle，
其余位置递增填尾。N<qT用ascending（不需展开q，scalar可直接判定）。
T=floorA/q，bridge_with_tail=q(T+1)<=A+q。
(N-q(T+1))+ DI<=ell q DI<=W1(X_N)<=N U，
同源 (N-q(T+1))+ Kcycle<=ell q Kcycle<=Q(X_N)<=N(V*-R)。
q->infty且N/(A+q)->infty时，finiteX_N moves匹配阶、Q首项匹配。
同一输入/同一cycle，两种费用不换来源；桥O(qsum m_i)明付。

### finite criticalcycle校准

不能声称Apérycycle每finiteq精确optimal：radices(2,3) q6 S6,9,8，
DI10/3、Kcycle118/3；独立完整图真intrinsic I11/3、K125/3更大。
maxpointwisemoment/truecyclemean/packedsource是不同对象。

## 真正取得prefix的逐级atom类及完整计费

真实P=(q,h1,...,hk)，>=N空趟删。第j阶段qj=prod前jradices，dj=q/qj。
同一输出每条djchain真持quotient(qj,qj+qj/m1,...,qj+qj/mj)。
530预算只在该实际localrank class内使用；j<k全局gcd=dj并非cofinite。
下一个h会跨旧dj atoms混合，localInv/Q可能再生，不能逐行减预算
装成全局摊还。

完整合法sorter(P,1)，prefix每gapv N=vL+t，chain cap
t*binom(L+1,2)+(v-t)*binom(L,2)，求和Bacq。
scans整word sum(N-gap)全部实付：
W<=Bacq+NU，C<=Bacq+NU+Bscans，TOTAL<=2Bacq+2NU+2Bscans。
这是实付完整upper，但没有证明Bacq优于已有Pratt，也未解mainmatching。
X_N已经heldS，所以prefix0moves、C=scans照付，可同源接lower。
N1空word，实际gaps均<N。任意未来word用529globalInv一次预算，
其scans和prefix取得费继续加，不使跨atom交通免费。

## 新核验terminalpassed（冻结后不重跑）

1allparameterJensen平方；200uniformfourth、765circlevariance；
6完整actualmodels(2composite)、1515全rankstates/5126全edges；
17真Apérycycles/866literallegaledges/866独立coinApéryvalues，
17sumfourthchecks、2exactcycle-notoptimal校准。
88finiteordinarysources(87nonmultiple/30nonemptycycles)，88真rankspan/
coarea与paidfixedpointprefix。46233原始permutations，138699完全
付费completewords；48真实原始prefixhistories、956实际localatomstates。
6scalar无q数组，大q730bits；1hugeparameter smallN ascending分支，
4UNKNOWN无partialwitness，5非法拒绝。

## 后续研究，不缩小主目标

本轮首次把此CRT类的pointwise rank×residue variance最大值精确
张量化并接回同源actualorbit，取得双费用正向匹配（各自正确范围）。
下一步围绕530.9混合旧atoms的实际h-pass，研究local预算再生如何由
已付transport/504excess/505共享clock承担，或用本张量结构构造更便宜
的固定跨scale prefix。不能又把该prefix当免费/只报conditional能量。
Poonen/Pratt主比较窗口与move-only最终optimum仍未闭。
518–519项目内uniform原始INPUT平均TOTALTheta(NlogN)状态不变，
未Lean/外部审阅；本节CRTuniformresidue求和不是随机INPUT结论。
