# Root continuation through §508

2026-10-16。本goal turn PROGRESS：新增整词一致语法势，跨尺度
只买一次rankdistance、actualpushforward闭合、贪心根exact mask
最小化；special全N完整word给O(NlogN)可算势与指数规模相容
referencefamily的实付TOTAL O(NlogN)。最终ALL-scheduleworst匹配
与原始uniformINPUT TOTAL NlogN仍OPEN，goal ACTIVE。
上一goal turn507也是PROGRESS。无blocker、无liveprocess，全部
最终exec终态exit0。root独立，无agents，不读Lean源码/高中生导读。
新增未Lean。用户硬规则保留：反向结果/反例/修正不能单独结束对话；
partialpositive不完成goal，本轮正向结果是508的全词势与构造。

## 权威状态/冻结

- Main through508，ledger359，README/roadmap同步508。
- scratch-root-sections-174-508-audit.json：1422paired unique tags，
  1200matching file hashes，zero controls/mismatches。
- registration through508全部成功，永不重跑。
- registered notes/modules/verifiers/audits冻结；standaloneverifier常
  重写audit，不常规重跑。safeaggregate python verify_registered_sections_root.py。
- 508文件stem coherent_word_grammar_potential；hyphen版note/audit。
- through507继承506/507详细referenceenvelopes，through505继承503–505
  monotonehinges/sharedclocks等；更早checkpoint继承496平均upper。
- 旧unregistered optimal_rank_cap_budget实验不登记、不把其“胜过
  harmonic”当突破；真正506/507/508是新的已注册参考结构证明。
- 原目标完整保留，不能缩为当前语法库/某个network/sourceclass。

## 复杂度边界不变

Poonen worst comparisons Omega(N(logN/loglogN)^2)，Pratt upperNlog²N，
matching未解；187 unrestricted moves lowerNlogN。
496 allN固定words原始uniform INPUT TOTAL O(Nlog^(3/2)N)，包括
W/C/scans/children/prefix，离线exactsynthesis可极慢，非高效合成定理。
508未改该全排序mean阶；referencecode随机不同于原始INPUT随机，
也不同于WORD随机。最终goal不complete/paused/blocked。

## §508核心：任意word的同词参考语法R(n,Q)

Q=(g,Q')可任意order/repeats/局部vacuouspasses。
- terminal(n1或Q空)只含identity，r0。
- g>=n：跳过同word当前pass。
- free split：任意cut h，R(h,Q)⊕R(n−h,Q)（physical和rankinterval
  同序分离）。当前pass仍要在两children真执行，fee按486可加。
- matchingroot：2g>=n,g<n，选n−g<=h<=g，先取
  z=a⊕b，a/b分别R(h,Q')/R(n−h,Q')。每个当前g-gate跨rankcut，
  z上全ordered；任意mask S反向交换端点生成y，actualg恰swap回z，
  fee=|S|+childfees。不是把longchain假matching；2g<n不能该规则。
Finite递归按n/remainingword下降。每个生成reference实际Q输出id、
r_Q=实际W_Q，重复生成费用一致。
**actualpushforward闭合**：F_gR(n,gQ')⊆R(n,Q')，
r_gQ'(y)=W_g(y)+r_Q'(F_gy)。free split用486归纳真轨道。

### Exact贪心masklemma（关键新正向）

z=a⊕b跨当前gate全ordered，x'=F_gx，actualmatchingmaskS_x。
  min_S[|S|+d(x,Sz)]=|S_x|+d(x',z)。
同时permute sites使d(x,Sz)=d(Sx,z)。按z-rank读出的x序列若
端点有序，swap使Inv增1+2k且maskfee增1，不优；若inverted，
swap使Inv降1+2k而fee仅增1，不更坏。其他disjointmasks不改当前
两端的x值；逐gategreedy因此globalmin。第三ranks未丢，k>=0。

### 全词付款势和exactgeneralDP

G_Q(x)=min_(y∈R(n,Q))[实际reference r_Q(y)+d_numeric_rank(x,y)]。
506带费用metric收缩 + outputclosure ⇒
  W_g(x)+G_Q'(F_gx)<=G_gQ'(x)，
  W_Q(x)+Inv(F_Qx)<=G_Q(x)<=Inv(x)。
terminal输出distance保留；所有scales共用一次initialdistance。
reopt nextref只下降；不是在每stage另选无关系source。
C<=W+B给TOTAL<=2[G_Q−Inv(output)]+2B，B=sum(n−g)+。
任意paidprefixP先付所有actualfees，再用G_Q(F_Px)，不重置law。

DP branches：identity Inv(x)；所有freecuts Cross_h(x)+G_Q(stdleft)+
G_Q(stdright)；若matching则所有h∈[n−g,g]的
W_g(x)+Cross_h(F_gx)+G_Q'(stdleftafter)+G_Q'(stdrightafter)。
Cross_h=sum_(i<h)x_i−binomh2。exact minimum，greedymask避免2^gate
枚举，返literalreferencewitness；未宣称一般polynomialstatecount。
statebudget或Pythonrecursion超限返回UNKNOWN,value/refNone，无伪值。

## 508special完整跨scaleclass/可算势

Dyadicn：n1空，n2rootgap1；n>=4 rootgap3n/4，然后两半children。
reference从a⊕b逆任意rootmask生成。完整Q_n=(3n/4,3n/8,..,3,1)
对所有referencesactual排序；reference后续rankseparation保证完整
smallerpasses恰执行children。同一个initialinput支持所有mask/levels。
bitsb1=0,b2=1,bn=2b_(n/2)+n/4=n(log2n+1)/4(n>=2)。
codeinjective（actualfirstoutput恢复children/rootmask），class size2^bn。
referenceactualW=codepopcount，最大bn且allbits1同源可达。
uniformcode measure W~Binom(bn,1/2)，不当作uniformoriginalINPUT。

求值analysisnetwork只作rootdisjointcomparisons然后递归两半。
它一般不排序actualx，也不等价actualShellsort。记其fee c(x)、
outputA(x)，greedylemma+crossdistance给
  Gamma_n(x)=min_reference[Wref+d(x,ref)]=c(x)+Inv(A(x))。
可O(nlogn)ordinaryarithmetic求值并返完整refwitness；reference的
actualwholeword W=c(x)，d(x,ref)=Inv(A(x))。不调用actualQfee定义势。
Inv(A)不能删除；剩余rankinterleaving都可能在这里。

全N用binaryexpansion降序dyadicphysicalblocks且rankinterval同序
拼forest。L=floorlog2N，globalQ_N=(3*2^(L−2),...,3,1)，N2的Q1，
N1空。每block先遇g>=size真vacuous，再root/children；末1对ALLx排序。
每stage剩余forest是同一个initialclass的actualpushforward，势
Gamma_j按当前components跑analysisnetwork再计拼接Inv。
  W_g(x)+Gamma_(j+1)(F_gx)<=Gamma_j(x)，
  Gamma_final=Inv(x)，W_QN<=Gamma0，TOTAL<=2Gamma0+2B。
allstage求值O(NlogN)，未证明数值Gamma=O(NlogN)对ALLx。
referenceforestbits bF=sum bn<=N(L+1)/4，actualscans
B=L N−3*2^(L−1)+2(N>=2)，N1B0。
referenceclass每y TOTAL<=2bF+2B=O(NlogN)，全N、所有prefixfees真付。

Infinitefullsortingfixture：N2幂≥4，identity逆第一层全N/4个gates，
childrenbits0。Inv=5N²/16，但actualwholeQ moves=Gamma=N/4，
C=B。N4096：Inv5242880，Gamma=W1024，C=B43010。
这是全sortingword和跨scaleclass的正向势，不只是macrobenchmark。

## Audit / implementation history

119smallgrammarwords、1560全部ref literalwholeword回放/closure、
1330allmask/allsplit exhaustive exact minima、1255actualgrammarBellman，
576全maskgreedyoptima；267code全部injective/exactbinomial。
348allstageforestminima对全reference库穷举；129任意Nforests、516整词
refund账/完整reference回放、2624actualforeststageBellman、128paidprefix，
672positive terminalrefund，11infinitefamily参数N4..4096，UNKNOWN实际触发。
新code初版leaf返回actualrank导致witness越界，已改normalized0并独立
重放。一次PowerShell误用bashheredoc已修；最终verifier/register/
aggregate全部exit0。frozen旧源未改，不常规重跑旧verifiers。

## 下一研究：保原目标，不把本节当最终matching

- allword语法库仍要求真rank-separatedchildren，可能漏关键
  rankinterleaving；G/Gamma可很大，不能把求值速度当数值上界。
- special Q_N只是正向fullword校准class，不声称它ALLinput最优。
  已知Poonen lower仍有效，别声称OlogNpasses的ALLinputTOTALNlogN。
- 下一接口是对更丰富Q证明G_Q actualentry与503–505的sharedclock/
  divisoratomoccupation关联，或允许带paidinterleaving的语法扩张。
  必须保持actualpushforward closure、referencefees与可复现exact
  资源边界；别把每node独立max当相容。
- generalgrammarDP可用于smallN搜具体固定word certificate，发现
  哪些freecuts/root结构有用，但samples不作asymptoticproof。
- 506/507的macroenvelopes与508generalgrammar不是自动包含关系；
  若结合须证同一word/referencepushforward与成本，不免费换库。
- 新增未Lean，主次ACTIVE，无agents。
