# Root continuation through §490

2026-10-16。本轮为PROGRESS：实际修正两处登记文字错误，并证明、实现、
核验§488–§490。长期goal仍ACTIVE。没有全局matching、没有新全局
渐近upper、没有暂停/blocked/completed；不使用子代理、不读Lean源码
或高中生导读，新增未Lean。

## 当前权威状态

- Main: scratch-chebyshev-prime-weighted-critical-refresh.md，通过§490。
- Ledger: 40-proved-results-and-prior-art-ledger.md，通过341。
- README与roadmap同步。
- 安全聚合scratch-root-sections-174-490-audit.json：1253个配对unique
  formula tags、1143个matching hashes、zero controls/mismatches。
- 所有注册脚本通过490已成功，**不要重跑注册脚本**。
- 登记算法/verifier/audit冻结；standalone verifiers可能写audit，不能
  常规重跑。安全聚合python verify_registered_sections_root.py。
- 新verifiers全部terminal exit0，无在运行的研究进程。没有491草稿。

## 必须携带的总目标

ALL合法、输入无关fixed schedules，任意顺序/重复/pass counts；worst
moves/comparisons matching。Poonen比较lower已排除worst O(NlogN)，
对照Pratt O(Nlog²N)的matching gap未闭；move optimum不能从比较数
减掉不受控scan来得到。次方向是真uniform ORIGINAL INPUT的平均
TOTAL O(NlogN)是否存在，含W/C/scans；不是WORD randomness。

用户要求反向结果/反例/模型勘误不结束对话。partial positive lemma
也不能把goal标为完成；保留完整all-schedule验收义务。

## §486–487的勘误，§488优先

1. §486.2漏了global rank offset A_b，现已补上。
2. §486.4正确boundary indicator是[A_b+(i mod q)>=q]；原文的
   [A_b+i>=q]错误。原verifier实际已用前者；原文与main现已纠正。
   Literal witness (1,0|2,3,4),gap1实际C4，错误公式给5。
3. §487的R加和不要求q-held；R>=0需要真实q-sorted entry及区间包含
   单调非负核。Witness x(1,3,0,2),q1/g2有I3,W2,T2,R=-1。
4. 原§487 verifier并未直接测V/R/external flux，原audit/文字覆盖
   过度。§488独立新driver直接补核；不要把原10950 cases说成包含
   那些检查。原冻结verifier/audit未改，旧文存before-488快照并hash登记。
5. §486–487主干是旧432/442 direct-sum的扩展，不能当全局阶改进。

## §488：任意交错输入的时间测度与joint E传输

E_t=sum_keys |p_t-p_(t-1)|/g_t，即325的全rank joint Haar endpoint
energy，W_t<=E_t<=2W_t。

相邻numeric ranks r,r+1的两个输入在首次同chain pass j合流；记
首次方向s、307的record flag chi，以及eta=[其sorted adjacent sites
落在两entry sites之间]。整时间向量差恰为
  delta W=s delta_j, delta C=s chi delta_j, delta E=2s eta delta_j。
E公式来自同g格的区间交集长度，不能逐Haar/atom coordinate外推。

于是任意两个输入的全时间l1差<=d_rank,d_rank,2d_rank。
压成physical consecutive rank-separated blocks后d_rank=initial Cross。
任意多个不交时间bands共用这一预算，**不乘趟数或每band另付一次**。
comparison仍要补局部history的正确boundary MIN records。

对于真实held S，有限共享hole capacity为
  H_P=sum_(h<N,h notinS) [(N-h)-sum_b(L_b-h)+]。
每个cross-block pair只计一次，允许非cofinite/gcd>1。取得S不免费。

Files:
- scratch-root-temporal-block-transport.md
- scratch_root_temporal_block_transport.py (pure explicit shortest-rank-edit
  event certificate; exact/UNKNOWN，非schedule optimizer)
- verify_root_temporal_block_transport.py
- scratch-root-temporal-block-transport-audit.json

Audit:21622 adjacent-label histories,6538 arbitrary-input block histories,
400 explicit rankpath certificates,800finite hole capacities；直接补核
90288W/V/R、59028held-q R>=0、20412signed atom flux，2文字反例。

## §489：uniform Fix(k)的exact cut mean与共享几何预算

入口U_(k,N)的actual chains长度ell_r，cut c前的chain counts a_r：
  E X_c=(N+1)/2 sum_r a_r(a_r+1)/(ell_r+1)-c(c+1)/2。
来自X_c=sum_(i<c)rank_i-c(c-1)/2与uniform subset orderstats。
all N/k有E X_c<=(k-1)min(c,N-c)。N=kL、b=c modk时exact closed form
  [(k-1)c(N-c)+(N+1)b(k-b)]/[2(N+k)]。

几何不等长partition剩余R_j=floor(N/2^j)给sumcut预算
  B_P<=(k-1)(N-popcount(N))，没有额外logN。
接488逐点再取同一law的期望：时间W/C误差<=B_P，jointE误差<=2B_P。
局部blocks不能重置成uniform Fix(k)。真original单k-pass的fiber是
prod ell_r!，取得mean W=1/4 sum ell_r(ell_r-1)必须支付。

Files:
- scratch-root-uniform-cut-transport.md
- scratch_root_uniform_cut_transport.py
- verify_root_uniform_cut_transport.py
- scratch-root-uniform-cut-transport-audit.json

Audit:136329uniform inputs，284exact cut means，152fixed suffix平均
时间l1bounds，40318original histories/27pushforward laws，3000大整数
identities，1500geometric partitions。All-size由证明，不由数值外推。

## §490：精确真实block law与O(nN|w|)全word均值

uniform Fix2(N)，任意physical slice[s,s+n)。global两链长度ell_c，
block前a_c、block内m_c、block后t_c。局部colors要转phase s mod2。

对local word z：若>=3runs、首color f/run r、末color l/run v，fiber
  binom(a0+a1+r,a_(1-f))*binom(t0+t1+v,t_(1-l))。
恰2runs则有独立超几何尾490.2（两段重叠，不能用乘积）。一色block
唯一word，fiber=D=binom(N,ell0)。已给全size计数证明。

无需枚举local z：global rank-count state(u0,u1)截断到
  b_c=clip(u_c-a_c,0,m_c)，tau=b0+b1，h=b_phase-b_other。
eligible nextcolor c的真实global bridge概率
  binom(u_c+u_other,u_c)*binom(N-u_c-u_other-1,ell_c-u_c-1)/D。
所有mu_e由local upcrossings h=+-e求和，O(nN)算exact occupation。
与273 A_w点乘给任意fixed word的exact inherited-law mean moves。

整个prefix fold H_j(h)保linked adjacent thresholds：
  delta_j=H_j(h+epsilon)-H_j(h)=+-1；
  marker P_j=tau+H_j(h) (delta+), tau-H_j(h)+1 (delta-)。
同名key endpoints给joint E_t=sum_marks pi |P_t-P_prev|/g。
实际2g-order使nonroot MIN record只在g<=P<2g出现；检查P-g不在
LOW域给exact R。C=W+(n-g)+-R，未假定C=W+scan。

pure module expected_profile以O(nN|w|)次integer arithmetic给全
W/C/E均值；位复杂度另计，work超capUNKNOWN不编造值。它不重置中间
数组、不更换输入law。完整law输出函数仍有指数word cap。

Files:
- scratch-root-binary-block-inherited-law.md
- scratch_root_binary_block_inherited_law.py
- verify_root_binary_block_inherited_law.py
- scratch-root-binary-block-inherited-law-audit.json

Audit:364allphysical block laws、126249global projections、8432exact
fibers，875fixedword逐趟W/C/E/records，119whole-input closed482系数
checks，120较大polynomial-vs-enumerated laws，非枚举N400/s101/n120
word81/27/9/3/1 exact profile（120600marked state/pass terms，local
words>10^34），3UNKNOWN boundaries。Verifier全部terminal0。

## 下一研究要求

490补上489二路local-law的精确计算缺口，但并没有把它的数值均值证明
成一个新word族的uniform asymptotic upper。后续要估计同源occupation，
而非再登记等价重写当作突破。尤其不得以uniform local reset省掉run
fibers、MIN records或prefix acquisition。

主线需返回growing arity/真正cross-layer mixing与全word共同Green
预算；binary first-fold capacity仍只有481的全高度log/loglog lower，
sharp radius/area的allheight gate未解决。此前486/487一类direct-sum
扩展不能被误写成all-schedule final theorem。次方向维持严格uniform
ORIGINAL INPUT TOTAL口径；主次均未完成，没有阻塞。
