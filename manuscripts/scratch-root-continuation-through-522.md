# Root continuation through §522

2026-10-16。上一goal turn PROGRESS：522完成并注册正向构造、
全尺寸证明、独立实现/核验。主goal ACTIVE，不是完成或阻塞。
Root独立；不使用子代理，不读具体Lean源码或高中导读。

## 目标与持久终止条件

主方向仍是ALL合法fixed gap words上的standard insertion
Shellsort worst moves/comparisons matching；任意顺序/重复/趟数，
不把局部closure或cover模型替代原minimax。用户要求只有实质
正向结果才允许结束当前研究回合；反例、反向证明、勘误/复核
本身不能结束。规则在goal addendum、README、roadmap持久保存。
局部正向结果不自动满足最终goal完成标准，goal保持ACTIVE。

次uniform ORIGINAL INPUT平均TOTAL方向：518–519有项目内
nonmonotone/repeated合法word模型的正向存在性证明；新增未Lean、
未外部独立审阅、无优先权声明。不要把WORD期望当固定word worst。
主comparison Poonen/Pratt之间gap与move-only最终matching未闭。

## 注册权威状态与冻结

通过522，总账373；主文、README、roadmap、ledger已同步。
安全aggregate：1562 paired unique tags、1243 matching hashes，
0控制字符、0 mismatch，审计scratch-root-sections-174-522-audit.json。
登记522成功exit0，verifier最后一次exit0。当前无已知后台进程。
所有522及之前registered notes/modules/verifiers/audits冻结，
勿重跑registration或旧mutating standalone verifiers。safe算法
imports可；安全aggregate verify_registered_sections_root.py可。

新增冻结文件：
- scratch-root-apery-core-green-budget.md
- scratch_root_apery_core_green_budget.py
- verify_root_apery_core_green_budget.py
- scratch-root-apery-core-green-budget-audit.json

以前521 checkpoint解释518–521，保持有效，不从头重做。

## 522主要正向结果

1. 归一化q-prefix moment state恰为q份经典S-core partition。
   canonical_core O(q)：减min counts，令d为首个zero residue，
   c_r=a_((r+d)modq)-floor((r+d)/q)。不展开高度。moment等于
   partition size；core update与leading LOW prefix平移交换。
   该商仅对moment/held predicates精确，不能商marked rank fees、
   eligible next residue或early failed comparisons。

2. 固定旧q，b_r=r+qa_r，Delta_(r,d)=b_(r+d)-b_r，
   M=var(b)/(2q)-(q²-1)/24。Apéry w给-w_-d<=Delta<=w_d。
   G_q(S)=sum w_d w_-d/(4q)-(q²-1)/24，
   R_S(a)=sum_(d,r)(w_d-Delta)(w_-d+Delta)/(4q²)>=0，
   精确 M+R=G。只算G需O(q)，不枚举全states。
   pair<q,r>互素时maxM=G=(q²-1)(r²-1)/24，明确是经典
   Olsson–Stanton maximal core size公式，非本项目新最大值定理。
   原作者source已核：web.math.ku.dk/~olsson/manus/OS-inclusions8.pdf，
   Lemma2.1–3/Theorem4.1。一般多生成元G不sharp：<6,10,15>
   max60而G195/2，不能把pair独立bounds当实际共同attainment。

3. 新真实gap g，保持旧q，w'_r=min_(0<=k<q/gcd(q,g))(kg+w_(r-kg))。
   模q的g-step cycles各做两圈relaxation，恰2q edges精确更新。
   G不增，但actual R可降。全ordinary同一input所有rankcuts：
   DeltaQ/2=(N-1)(G-G')+Rtotal'-Rtotal。signed退款必须保留，
   不能把结构G下降当actual费用lower。此为连接Green/Abel的主接口。

4. 每温度h>=3，全current cores里bad={M>K h²}，K2^61。
   518给每bad core被uniform odd band真击中概率>1/2048。
   Greedy取击中最多bad cores的first gap，删除命中者，
   至多2048bitlength(#bad)选择；无高次势、无合流multiplicity。
   共同held image恰current full class交所选orders，因而每stage
   任意排列都达同一maxmoment ceiling。个别input输出/费用不必相同。

5. h0=max(3,ceil(conductor/2))，后h=max(3,ceil(h/2))。
   每stage入口M<=4K h²，结束M<=K h²。stage内降序执行，
   前后band共有候选至多是旧band最小候选（h4→3特例共有5）；
   若已选则inert，不会重复。因此整个U_S严格递减，最后真实1。
   全N删除g>=N的vacuous passes，TOTAL<=2^47 N(1+H_core)，
   H_core=sum bitlength(stage entry bad cores)。actual comparisons/scans全付。
   prefix P取得S需额外T_P；一般P U不自动全局严格递减。
   S_N={0}union[N,infty)初始全vacuous，故可定义真正全N、
   pre-INPUT严格递减完整family；未证H_core matching阶，
   不声称主worst新渐近。offline枚举可能指数级。

6. 此uniform moment ceiling精确等价命中每bad core；漏掉者是
   全所选pass的真实fixedpoint，且可linear-extension完成普通
   互异keys的同rankcut witness。最小整数cover kappa可精确枚举；
   uniform fractional cover总价<=2048。每stage取最小cover可给
   TOTAL<=2^35 N(1+sum kappa)。只是这个充分构造类内的精确
   obligation，不能要求所有最优full schedules都必须逐温度闭合。

## 验证与具体样例

3200独立整数DP更新/33456 min-plus residues，60个100bit
高度更新；92031非负产品、2721phase states、16326真实quotient
retractions、6pair maxima。40paid-prefix histories，13216actual
rankcut slack，280精确运输，72slack下降。27complete constructors，
58stage orders，186bad cores覆盖。57exact integer covers、13更小
support的literal bad fixedpoint witnesses。

<6,10,15>初始259cores，threshold1小参数校准word(7,5,3,1)；
该history h3阶段19bad，最小cover2，恰{3,5}。production K2^61
才有uniform2048 theorem；校准只接受实际完整stage验证。
138696原始inputs/words、461398same-history passes、46232
vacuous full descending words、30579retained inputs全通过。
10Pratt sizes至10000恢复TOTAL<=3N*passes，9UNKNOWN无partial
value和1小阈值UNCOVERABLE分支均真触发。所有size证明在note，
不由有限测试外推。新增未Lean。

## 继续主问题应做的事

- 优先运输522.6的真实rank×residue slack，结合503–505/Abel
  shared clocks，以减少逐温度均匀maxmoment的过度付款。
- cover只给一个确定性可执行接口，不代替ALL-schedule最优性。
  若研究sum kappa，必须是同一被选history的full core class，
  不能逐stage选独立有利S或sample cores当全部。
- 若用给定retained S，获取prefix真费用仍须加；S_N全vacuous
  才可以空prefix。若更改q，单态G upper可合法重算，但522.6的
  telescoping必须付representation repricing，不免费换q。
- pair最大size已是经典prior art；多生成元G一般非sharp。
- 辅助certify_schedule用exact prefix semigroup、g-chain全部
  divisor交集与Green/genus/paircapacity minimum，从第一pass付
  完整W/C/B。只是baseline校准，不宣称certificate min即true optimum。
