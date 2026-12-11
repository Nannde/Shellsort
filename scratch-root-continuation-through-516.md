# Root continuation through §516

2026-10-16。本goal turn为PROGRESS：新增统一随机word生成与多项式
期望离线固定化，已正式登记516/ledger367。主ALL-schedule worst
matching与次原始uniform INPUT TOTAL NlogN仍OPEN，goal ACTIVE。
不调用complete/paused/blocked。Root独立，无agents，不读具体Lean
源码/高中生导读，新增未Lean。全部新验证/登记/聚合exit0，无live
process。用户规则持久记录于goal附录：negative/反例/勘误不能
单独结束研究回合，部分正向定理不完成长期goal。

## 权威状态及冻结

- 主文through516，总账367，README/roadmap同步516。
- scratch-root-sections-174-516-audit.json：1503pairedunique tags，
  1224matching hashes，zero controls/mismatches。
- through516登记均已成功，NEVER重跑registration。全部registered
  notes/modules/verifiers/audits冻结。Standalone verifier会覆写audit，
  不常规重跑。安全聚合python verify_registered_sections_root.py。
- 最新note/module/verifier/audit共同stem uniform_annealed_word_constructor，
  文档/audit用hyphen；register为scratch-root-register-516.py。
- 515和更早详细边界见scratch-root-continuation-through-515.md。
- 新goal附录再次确认规则的行政更新未改变goal API的objective文本；
  API不提供编辑objective，只持久携带验收条件，原goal保持ACTIVE。

## §516实质正向内容及必须保持的随机性区分

固定n0=2^256。cap n>n0继续496的k=2^floor(sqrt(floor(log2(n-1))))，
child ceil(n/k)，先执行scaled同一child word，再采样495完整
temperature odd-gap product law + Pratt cleanup。只看N，待排序
INPUT出现前生成。每depth共用一次word，不按key set选词。

base改为Pratt<n，actualcap及cap-1都确定排序；因2g/3g真实已持，
每pass W<=m/2、TOTAL<=3m。Pratt<n0的P<33000，base TOTAL
<=100000m，不用原496的巨大n0*m预算。

每parent在同一WORD分布、原始真实uniform Fix(k,m)下：
 E(W+C+B)<=m(258L+10P+2)<=33400m(b+1)，p<=133(b+1)。
children均排序，其输出law不依child随机word，因此INPUT law
pushforward和全部已付children不变。parent bits与INPUT独立。

令S=floor sqrt(floor log2(N-1))，N1单独：
 E_WORD,originalINPUT TOTAL<=N[100000+33400(S+2)^3]；
 passcount p_N<=33000+133(S+2)^3，且p_N仅依N。
精确拒绝采样odd index，理想无偏独立bits；期望生成bit工作
O(log^(5/2)(N+1))，存储同阶bits，计入随机算法仍平均TOTAL
O(Nlog^(3/2)N)。每个有限支持word均对ALL inputs确定排序。
seeded PRNG仅重放，不承担独立bits证明。

这不是每条抽出的word都有同一INPUT均值界；sample_word输出
word_input_mean_total_upper是联合WORD/INPUT law upper。
不是主worst上界，亦未改善496的log^(3/2)指数。

## 固定化：全费用、事前概率、无exact证书冒充

对p_N支持中word，fee=W+C+B<=H=N(N-1)+2Np_N。
解析law mean U取上述upper（base为3Np）和H的min。给整数q>=2：
 r=ceil log2(2q)，A=bitlength(4rq)，m=ceil(16HA/U)。
独立r candidate words + 独立m original uniform训练inputs，训练
可在candidates共用；按真实TOTAL样本和选第一minimum。

Markov每word有>=1/2概率mu<=2U；bounded-cost Chernoff给好word
samplemean>3U或坏mu>4U word samplemean<=3U各<=e^(-mU/8H)。
union推出P_preprocessing(mu(selected)<=4U)>=1-1/q。
每个candidate始终排序，故排序正确性无概率失败。未来taskINPUT
不参与训练/选词。sampled output的mu没有逐次exact验证，不把
PAC当确定证书。genericoracle要求已证law mean premise。

期望validation fee<=rmU<=rH(16A+1)，wordRAM训练输入生成也被
此阶覆盖（U>=N）；random bits O(mNlogN)另计。训练可stream，
O(N+rp) integers存储。固定化是多项式期望offline，若算入首次
单次排序不能仍称Nlog^(3/2)；直接随机算法没有此训练费用。
q_N=Q*N*(N+1)给可数all-N同时mu<=4U概率>=1-1/Q。
base或4U>=H时直接给确定upper，无须训练。
UNKNOWN超预算无部分word/猜均值；sample_word非标准base_bits
明确CALIBRATION_ONLY，law bound None。

## 新核验（终态exit0，不重跑）

- 256exact rejectionranges，5913exact permutation supportpaths；
  46233全部originalinputs，230246basepass真实费用核。
- 64全部local WORD supportatoms，768periodic全word真实重放；
  162ordinary cap/cap-1全histories。
- 5个256..512bit巨大N真实生成（passes29336..250141），28个
  paidrank-transfer cap参数；10001integer staircase/bitwork。
- 5个含真实非零失败事件的exact训练概率积分、2个literal
  tournament，96个实际固定word确定budget，4个UNKNOWN真触发，
  15个exact countable-union partialsums。
- verifier只写新516audit；旧冻结verifier未改/未重跑。

## 继续研究：真正数量级缺口仍未改变

- 495 high-temperature统一drift只证h>=2k；497 robust low-period
  drift已存在，但small V_d取得仍未证明。不要重复登记497接口。
- 未证明h>=3任意k的uniform odd-gap drift：E Qnext<=(1-c)Q+Ckh²。
  若能证明，可望消除cleanup瓶颈，但绝不能从目前samples声称成立。
  h2只含g3，g3-sorted大Q状态直接排除该特定版本。
- 本turn前的ephemeral extreme q-sorted tests：k32,64,128，h3..32
  denseodd支持，observed fractional drift约.49起；无all-size证明，
  未注册为定理，未保存成权威lab。此前随机仿射状态测试亦仅选方向。
- 二值投影给一个候选等价接口：有限binary zeros A、tau=|A|，
  I1=sumA-tau(tau-1)/2；gIg=sumA-sum_r r*a_r-
  (g/2)sum_r a_r(a_r-1)。需控制同一个A的跨moduli counts，不能
  独立取各modulus最坏值后相加。uniform drift的binary充分式
  avg_g gIg>=c I1-C h²尚未证明。
- 503全部J_d,tau和504exactlag shifted-hinges共同单调，actual
  Wg=Qdrop/(2g)-H_g1；跨gap库存与rankspan退款共同量化才可能
  改善主阶，单独多项式可计算/随机生成不替代该证明。
- 515仅same-pass residual reserve；跨g->h target/stock transfer
  及共同occupation小预算仍无证明。
- 本turn浏览Sedgewick1996和Zang2607.08997v3(2026-10-14)原文，
  未将任何新外部结论写进已注册516；Tokuda/rational-geometric下界
  已由旧S33等引用审计，171已有orderfree扩展，勿再当本轮新成果。
- 最终ALL legal fixedwords匹配、ALL N、全部divisor/rank×residue、
  paidprefix/stitching、comparisons/scans及次original INPUT NlogN
  完整保留；主次ACTIVE，无blocker，不使用agents。
