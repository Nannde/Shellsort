# Root continuation through §520

2026-10-16。本goal turn PROGRESS：520完整word高阶矩、tunable
moment law、sameword finite-family exact证书及真cover付款已登记。
原主ALL-schedule deterministic worst matching仍OPEN，goal ACTIVE；
不调用complete/paused/blocked。次519原始uniform INPUT平均TOTAL
Theta(NlogN)项目内证明保持，新增未Lean/未外部独立审阅，不主张
文献首创。Root独立，无agents，不读具体Lean源码/高中生导读。
用户negative不能单独结束回合规则保持。无blocker/live process。

## 权威状态与冻结

- Main through520，ledger371，README/roadmap同步520。
- scratch-root-sections-174-520-audit.json：1542pairedunique tags，
  1237matching hashes，zero controls/mismatches。
- through520登记全部成功，NEVER重跑registration。Registered
  notes/modules/verifiers/audits冻结；standaloneverifier会覆写audit，
  不常规重跑。safeaggregate python verify_registered_sections_root.py。
- 520stem whole_word_moment_risk，note/audit用hyphen，source/verifier
  underscore；register为scratch-root-register-520.py。
- 最后新verifier/register/aggregate均terminal exit0，无session待poll。
- 518–519关键证明和次方向范围详见through519及已冻结
  scratch-root-518-519-proof-audit.md。不要重新把519当尚未闭合，
  但保持其未Lean/未外审状态和可审查性，不当作main complete。

## 520数学：actual Q单调 + constant drift给moment tower

沿518 delta1/1024、B0=2^51。每actual fullpass Qnext<=Q，所以
 E[Qnext^s|history]<=(1-delta)Q^s+B0*n*h²*Q^(s-1)，s>=1。
这是真实同input wholehistory，不需要pass/rank/divisor独立。

原519 wordlaw保持不变：alpha8191/8192、H2^14，取A8=2^76。
精确alpha^(2s)>=1-delta+B0/A8，s1..4；moment induction给
 E Q_j^s<=A8^s*n^s*h_j^(2s)。footrule与Minkowski付款得
 ||TOTAL(w,x)||_L8(原519law)<=2^57*n*bitlength(n)，每fixed input。
没有为这个claim偷偷换成更慢wordlaw，q1 sampler也和519逐项同law。

任意energy degree q>=1，预先定义不同law R_(N,q)：
 H_q=16384q，d_q=8192q，hnext=ceil((d_q-1)h/d_q)，
 fulloddgap independent uniform [h,2h)，末1；smallbase Pratt。
q只依risk目标、不看实际INPUT。A2^64，B0/A=delta/8。
Bernoulli alpha_q^(2s)>=1-delta/4，所有s<=q共同moment invariant：
 E Q_j^s<=A^s*n^s*h_j^(2s)。L<=16384q bitlengthN。
highpass TOTAL L2q norm<=(2^34+2)N；末1 norm<=(2^49q+2)N。
smallbase N<=32768q时PrattTOTAL<=26qNb，全部费用支付。因此
 K_q(N)=2^51*q*N*bitlengthN，||TOTAL(w,x)||_L2q<=K_q。
word生成bits O(qlog²N)，integer arithmetic另付polynomial(q,logN)。

Markov：P_WORD(T(w,x)>aK_q)<=a^-2q。对抽word之前固定的任意
INPUT prior nu，||E_nu T(w,x)||_L2q(WORD)<=K_q，来自同word
Minkowski，不能用word出现之后选择的adversary替换nu。
不是一条固定wordlaw拥有全部q阶同一K的exponential风险，386
风险边界未撤销；提高q确实减慢law并增加scans。

## finite family精确同词构造、真cover及main边界

F为M个预先指定N-inputs，q=ceil log2(2M)。同一R_(N,q) word：
 P(max_F TOTAL>2K_q)<=M*2^-2q<=1/4。
离线循环抽word，对F每个input完整真实执行，全部<=2K才accept。
支持word自身总排序正确。无资源限制a.s.终止，expected trials
<=4/3，expected validation sortingfee<=4M K_q/3；每trial费用
可与成功事件相关，用renewal/Tonelli，不要求二者独立。
生成/复制输入等offline费用另计。有限预算到达UNKNOWN，不输出
partial/failingword当certificate。输出附同一word对所有F的W/C/B。

506各W/C的rankmetric1-Lipschitz、B输入无关 ⇒T差<=2d_K。
若F真cover完整S_N且半径R，则同一verifiedword的ALL-input bound
<=2K_q+2R。必须证明真正fullcover，不从sampleuniverse推定。
此为main充分接口，不是已有matching小cover。F=S_N时q~NlogN，
界差于Pratt，且大q时本身已回smallbase Pratt；不能宣称worst新阶。

## 本轮新核验：已冻结，勿重跑

- 原519law八阶4个exactmargin；8610conditional scalar cases，
  2089Bernoulli tower、268all-q base参数、69q1和519完整law一致。
- 21个真实tunable边界supportatom，4个N=2^24+1大word实际生成，
  q1/2/4/8的passes53313/95264/167785/290018。
- 2880个明确provided-support全word exactmoments；同word INPUT
  cost covariances -11/4、255/16、-8（未假独立）。
- 真实finitefamily排序测试：N8三输入，word(1)失败两次后接受
  (3,2,1)，各TOTAL50/51/50，全部validation实际fee437。
- 3个production actual INPUT的sameword证书，N98305,q3，真实
  两pass word，并非用observed smallfees证明asymptotic risk。
- 完整S8 40320输入、三参考给exactradius19，familyworst51，
  ALL-S8证书89、独立actualworst62；40320逐input cover transfers。
- 1003family概率参数，5真UNKNOWN分支。最终verifier3秒exit0。
  旧冻结verifiers/audits未改/未重跑，allsize由520.1–9证明。

## 主方向接下来应解决的内容

- 高moments现在完整支付，但为提高q付O(qlogN)passes，这是实际
  comparisons/scans负担，不能忽略。要改善main需要更小共同risk
  描述或强于firstmoment+Qmonotone的actual increment规律。
- simple rankmetric cover对全部permutations可能巨大，当前未给
  matching可用cover；不得把finitefamily证书名称当ALLinput完成。
- 可探索付prefix后的rank-residue graph/cycles作共同adversary族，
  但其取得费、boundary和representative length都须实付，不能把
  已有430–433 graph语义/有限maxcycle当数值小预算。
- 518实际Fourier high-denominator能量与coalescence尾或许有更强
  wholeword联合risk；需要保持单一INPUT和真实gap顺序。不能直接
  max/E交换或从519平均最小化选词改称worst最小化。
- 主Poonen lower/Pratt deterministic upper的gap、187moveslower
  全保留；次519结论在nonmonotone/repeats模型内保持。goalACTIVE。
