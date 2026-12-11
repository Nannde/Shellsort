# Root continuation through §495

2026-10-16。本轮 PROGRESS。§495 universal periodic odd-gap annealing
正向定理已证明、核验、登记。Main/ledger/indexes through495/346。
goal ACTIVE，主 ALL-schedule worst matching 未解，次 uniform-original
INPUT expected TOTAL NlogN 未解。Root 单独，不读具体 Lean 或高中生
导读，新推导未 Lean。没有运行研究进程。

用户再次明确：反向结果不能结束对话，只有真正的实质正向结果可以
结束当前回合。已在 goal addendum/README/roadmap 消除“完整反向界
可以结束”的旧措辞。Goal API 无 objective 编辑功能；未伪造完成以
重建目标。Partial positive 为进展，不可标 goal complete。

## 冻结与权威状态

注册脚本 through495 已成功，永不重跑。已登记 notes/modules/verifiers/
audits 冻结，standalone verifier 往往重写 audit，不常规重跑。安全
aggregate：`python verify_registered_sections_root.py`。
through494 的基数 1299 tags/1155 hashes；495 新增 7 tags/3 hashes。
through495 aggregate 应为 1306 paired unique tags、1158 matching hashes，
zero control/mismatch。旧 checkpoint through492 被本文件与493–495
notes 覆盖；无496草稿/注册。

## 必须继承的 §493–494 接口

493：真实 uniform Fix(k,m) rank-edge 超几何 flow 与所有颜色排列
auxiliary cycles 的流比较，S<=24k G；strong interior G<=8S/k。
周期 profile Y_(a,sigma)(r+kz)=tau+pos_sigma(r)+k(z-a_r)，zero charge，
max displacement<=2m，cycle moves 恰好是该 periodic input 的 whole
word per-period moves。不是 canonical rare event，也不是 INPUT reset。

494：任意 whole word 对 uniform Fix(k,m)，设 B=bit_length(m)，
M=73728k³B，H=M+k，要求 m>=8H。全rank正向 upper
  E W <=8 S_W^M/k + T_H + R_m，
  T_H<=(k-1)H²，R_m<=m^-8。
actual C<=W+sum(m-g)_+，全部 scans 显式支付。统一 k<=m^(1/8)，
additive error O(k7 log²m)=o(m)。每key initial binary moments 一次付
rank tails，hypergeo Chernoff 加全word Inv cap 付 bad states。

coherent cap：同一 merger word 对 sizes n,n-1，Q_n=kQ_ceil(n/k)||w_n。
children actual sizes 均 childcap 或 childcap-1；无概率 padding。真实
uniform-original 子节点条件其 key set 内部均匀，完成 children 后
uniform Fix(k) 是 actual factorial pushforward。按深度总 sizes=N。

## §495 已成立的正向定理

文件 scratch-root-periodic-odd-gap-annealing.md；对应 module/verifier/
audit stem 为 periodic_odd_gap_annealing。Module bound status 已改为
PROVED_WORD_EXPECTATION_BOUND 后注册，不再是 pending。

对 zero-charge affine bijection X(i)=i+v_(i mod k)，k power2，Q=sumv²：
  Q-Qnext=2g sum_i sum_(a>=1)(v_i-v_(i+ag)-ag)_+。
实际 initial inversion pairs 每对一次交叉，finite window limit 支持；
joint inverse footrule gives K<=E<=2K，K<=2sqrt(kQ)/g。

g 均匀选 [h,2h) 中奇数，h>=2k。每 odd lag a 置换 odd residues，
每对应 residue 概率>=1/(2k)。odd triangular sum>=x_+²/(8h)-h/2。
cross-parity positive-square sum=kQ/2+2(sum_even v)²，得
  E Qnext <=15Q/16 + kh²/4。
条件于任意 prefix history 有效，无 iid residue reset。

cap n，h0=floor((n-1)/2)，stop=max128,4k；hnext=ceil63h/64。
每高温随机 gap 在 INPUT 前抽取，Ologn 趟。初始 max|v|<=2n 时
E Qbefore<=64kh²，每趟 E K<=16k。末奇 gap q<256k，与 k 互素。
k 与 q orders 保留 => conductor<256k²。追加降序全部 2^a3^b<256k²
且<n，各 pass 的 2g,3g 已持有，实际 inversions matching，K<=k/2，
finite W<=m/2。P_cleanup=O(log²(k+1))，gap1 保证所有输入均排序。
故统一每一个 initial periodic input：
  E_WORD K_w <= A(n,k):=16k L_hi+(k/2)P_cleanup
            =O(k(logn+log²k))。
该 word 分布不依 INPUT，有限 support。不能直接乘 m/k 当 finite
mean，必须用494。

Verifier 全通过：14000 triangular、156 parity、7761 独立 span/
Qdrop/footrule、468 full odd-band drift、18 exact two-phase correlated
integrals、180 普通完整 insertion central-key period bridges、16 温度/
conductor、102 全period histories、1536 finite Fix(k) sorting。全size
证明是解析推导，非有限样本外推。没有 Lean 验证/文献首创声明。

## 下一实质正向任务（尚未宣称完成）

考虑 arity k(n)=2^floor(sqrt(floor(log2(n-1))))，充分大 n 有
k<= (n-1)^(1/8)，log²k=Ologn。495 word 随机分布可同时适用
m=n,n-1，所有周期 profiles maxD<=2m<=2n。

Fubini 与495给 E_WORD S_w^M(m,k)<=m A(n,k)。可在有限 word support
上选择同一 deterministic word 最小化
  S_w^M(n,k)/n + S_w^M(n-1,k)/(n-1)。
则每 size 的 S<=2mA。S 是有限有理数，允许有限穷举 exact selector。
若完整写清该选择及494条件，得到 deterministic merger actual mean
W/C/scans O(m(logn+log²k))=O(m logn)。禁止把随机 INPUT 与 WORD
混淆；deterministic synthesis 可极慢，需明说通常 fixed-schedule
offline 模型，不把 exponential synthesis 伪装在 sorting runtime 中。

coherent cap nnext=ceil(n/k(n))，logcap 每步下降 Theta(sqrt(logcap))。
因此 sum_depth logcap = O((logN)^(3/2))。若逐项完成上述证明，可能
得到真实全N fixed-word uniform-original expected TOTAL
  O(N(logN)^(3/2))。
这**尚未写成登记定理**；下一回合需独立审计 finite simultaneous word
选择、all-rank transfer 适用阈值、全树真实 uniform law、scans/pass
overhead、legal gaps 与有限 basecase。不要仅凭本 checkpoint 宣称
已经解决 secondary NlogN 或 main worst matching。

如果上式成立，是实质正向阶进展；不声明文献最佳/首创，必要时查
primary sources。Goodrich randomized region compare-exchange 的
NlogN 不等于这里 standard fixed-gap insertion 模型，不可替代。

仍需寻求主方向 all-input occupation/risk bound；WORD expectation 的
同一 choice 不能自动同时控制每个 INPUT 的 worst cost。主匹配界与
次 NlogN 都继续 ACTIVE。无 agents。
