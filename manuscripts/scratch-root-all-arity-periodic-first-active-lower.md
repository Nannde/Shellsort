# §484 任意 arity 的 moves-only 增长下界：首次有效 pass 的净步数分枝与无趟数有限桥梁

2026-10-16。Root 独立继续 §481，从 binary scalar fold 推广到全部
k-periodic integer bijections。复用 §319 的实际周期 complete-chain
sort、net/gross 付款及 charge conservation，§345 的全时 numerical
core，§432 的 direct-sum block embedding；新增几何分枝计数完全不
借用 comparisons scans。新结果未 Lean 验证，不作一般编码、周期排序
或条件合并研究的文献首创声明。

### 1. 主结果与原问题范围

beta_(k,W)(N) 是对全部普通 k-sorted N-key inputs，选择 ONE fixed
合法 standard insertion word 的最小 worst moves。Word 可任意顺序、
重复和任意趟数。存在绝对常数 c>0，使 N>=16k、k>=2 时，

\[
 \boxed{\quad
 \beta_{k,W}(N)\ge
 cN\,{\log(N/k)\over
              \log(k+1)+\log\log(N+3)}.
 \quad}
 \tag{484.1}
\]

特别对每个固定 k>=2，包括奇数 k=3，

\[
 \beta_{k,W}(N)=
   \Omega_k\!\left({N\log N\over\log\log N}\right),
 \qquad
 \beta_{k,W}(N)=O_k(N\log N).
 \tag{484.2}
\]

上界复用 §319 的 fixed-k consecutive-anchor 构造，不在本节重做。
因此 fixed-arity 的 O(N)-move merger 不存在；这与 §319 的 comparison
Theta_k(Nlog N) 不同，是独立于扫描/趟数的实际 moves 下界。
仍留 loglog 间隙；不是 unrestricted Shellsort 的 matching 定理。

### 2. 有限周期 state universe，固定原始 key 身份

令 U_(k,D) 为所有 inverse-position windows
p_a=a+u_a，0<=a<k，满足 p_(a+k)=p_a+k、
|u_a|<=D、sum_a u_a=0，且 residues p_a mod k 各异。
它们给 Z 上的普通 integer bijections，实际 forward array 满足
X_(i+k)=X_i+k，因而真 k-sorted。

这是 finite universe，不把相同归一 count state 的不同 charge/free
phase 混同。Zero charge 使最后 gap 1 的 output 唯一为 identity。
每次 complete q-sort 保持 k-periodicity、zero charge 和 displacement
bound D；q>=2D 时整趟无 inversions，故真正惰性。

固定一个 complete word w。每个 state 的 whole-word actual period
moves A_w(u) 是非负整数，并且 A_w(u)=0 iff u=0。
所有 standard words 要 sort Fix(k) 必含 1：仅含一个 adjacent inversion
的 ordinary input 已在 Fix(k)，而任何 gap>=2 都对它无效。
所以对 U_(k,D) 的全 word 轨道同样以 identity 结束。

### 3. 首次有效 pass 给同一个 full word 的 ancestry

对 u≠0，令 q 是沿 w 从这个原始 u 出发的首次 positive-fee pass，
输出 state u'，period fee delta>=1。此前 passes 都 genuinely inert；
u 原来持有它们的 orders，complete q-sort 保留这些 orders，
所以 u' 上那些 passes 和 q 自己也都 inert。严格有

\[
 A_w(u)=\delta+A_w(u'),\qquad
 u_a=u'_a+q n_a,\quad n_a\in\mathbb Z,\quad
 \sum_a n_a=0,\quad
 \sum_a|n_a|\le2\delta.
 \tag{484.3}
\]

最后一项是实际每个 key 的 absolute net q-steps 不超过 gross steps，
每次 swap 付两端 steps。没有令 net transport 等于 gross moves。
由于 delta>0，按 A_w 严格下降形成以 identity 为唯一根的 ancestry；
不需要给 word 预先规定 pass count 或 monotone gap order。

### 4. 一个真实相邻逆序强制净步数差至少 2

q-pass positive 时，存在一个初始 adjacent-in-q-chain inversion：
positions i、i+q 的 actual keys A>B。它们在同一个 q-chain，排序后
A 的位置至少比 B 靠右 q。写 a=A mod k、b=B mod k。由 484.3，

\[
 p'_A-p'_B
   =(i-q n_a)-(i+q-q n_b)
   =q(n_b-n_a-1)\ge q,
 \qquad L:=n_b-n_a\ge2.
 \tag{484.4}
\]

令 C=u'_b-u'_a。初始 rank span 是严格正整数

\[
 z:=A-B=(L-1)q+C>0,\qquad z\le2D-q<2D.
 \tag{484.5}
\]

这条真实 inversion 是分枝证明的见证。不能随意选一个 net-step
差最大的 pair 而不核对它确实是相邻 q-inversion。
k 与 q 不必互素；q 是 k 的倍数时 k-sortedness 使它惰性，故不可能
成为此处的 positive first pass。

### 5. 固定输出、净步数、见证与 q residue 的几何分离

固定 parent u'、delta、net vector n、见证 key residues (a,b)，以及
q mod k。在这个类中，不同 q 唯一决定 child u=u'+q n。
按它们首次有效 pass 在 word 中的时间排列 q_1,q_2,...。

考察较后的 candidate q，并取它的 actual inversion A>B、
physical sites i,i+q。若一个此前的 gap h 满足 h≡q mod k，
k-periodicity 给

\[
 X(i+h)=B+(h-q).
 \quad\text{若 }h<q+z,\text{ 则 }X(i)>X(i+h).
 \tag{484.6}
\]

但 u 在首次 q 之前的所有 passes 都 inert，必须 h-held。
因此此前同类 q_prev 必满足

\[
 q_{\rm prev}\ge q+z=Lq+C>q,\qquad
 z_{\rm prev}=(L-1)q_{\rm prev}+C\ge Lz\ge2z.
 \tag{484.7}
\]

所以候选 gaps 的 decreasing order 是由真实 first-active 条件推出来
的，不是对 arbitrary k-sorted words 伪造 binary descending normal form。
由于 1<=z<2D，每个固定类的 children 至多

\[
 B_D:=1+\lfloor\log_2(2D)\rfloor.
 \tag{484.8}
\]

整个证明用的是实际 prefix holds、同一 parent、相同 key-residue
身份与 net vector；没有把来自不同输入的 per-pass maxima 相加。

### 6. 任意高度 state-cost 容量

给定 fee delta，整数 n 的 l1<=2delta 可注入到长 2delta 的
alphabet {0,+/-e_0,...,+/-e_(k-1)} words：把单位坐标 steps 排成
固定顺序，剩余补 0。因此候选 net vectors 至多 (2k+1)^(2delta)。
Pair residues 至多 k^2、gap residue 至多 k；合并 484.8，令

\[
 P_k=(2k+1)^2,\qquad
 L_{k,D}=k^3 B_D,\qquad
 {\cal R}_{k,D}=P_k(1+L_{k,D}),\qquad
 \#\{\text{一个 parent 的 fee-delta children}\}
      \le L_{k,D}P_k^\delta.
 \tag{484.9}
\]

令 c_h=#{u∈U_(k,D):A_w(u)=h}，c_0=1。由 ancestry 对每个 cost-h
child 的实际 fee delta 分类，递推后得到

\[
 c_h\le L_{k,D}P_k^h(1+L_{k,D})^{h-1}\quad(h\ge1),\qquad
 \#\{u:A_w(u)\le h\}\le{\cal R}_{k,D}^{\,h}.
 \tag{484.10}
\]

例如前一式可按 path 总费用 h 的 compositions 求和：
有 r 次 positive steps 时，至多 binom(h-1,r-1)
L^r P^h 个 label choices；求 r 得该式。再累加 c_h 用 P>=1 即得
第二式。它对全部高度成立，不依赖 bounded-degree polynomial
potential 或有限高度 ternary-capacity 猜想。

### 7. 有很多真实 input states 的显式 family

令 M=floor(D/k)、J=floor(k/2)。自由选择 J 个 integers t_r∈[-M,M]，
令

\[
 u_{2r}=k t_r,\qquad u_{2r+1}=-k t_r,
 \quad(\text{odd }k\text{ 的最后 }u_{k-1}=0),\qquad
 F_{k,D}=(2M+1)^J.
 \tag{484.11}
\]

这给 F 个不同的、zero-charge、真实 k-periodic input bijections，
全部属于 U_(k,D)。Residues p_a mod k=a，故没有 hidden collision。
若 K 是满足 R^K>=F 的最小非负整数，484.10 强制其中至少一个
actual original state 有 A_w(u)>=K。

新 pure 算法计算这个 integer K，不用浮点 logarithms；
若要输出一个输入 witness，显式枚举该 family 并逐 word 计真实
period fee；family 太大返回 UNKNOWN，无 optimum word/value 声明。
有限普通输入标准化后可能有重复，不需要把 F 宣称为 distinct finite
rank permutations；F 用于无限 states 的计数，每个 state 的同源
有限桥梁单独成立，最大 fee state 仍给真实 finite lower。

### 8. 逐全历史 numerical-core 桥梁，完全没有 pass-count 损失

取 D=floor(N/16)，N>=16k。选择上述 fee 最大的同一个 source，
限制其 raw keys 到 physical 0,...,N-1，再 rank-standardize。
它是 ordinary k-sorted N-input。沿完整 word、每个 checkpoint，
§345 保证原 numeric labels a∈[D,N-D) 的 finite/infinite positions
严格一致，任意 gap 顺序/重复/趟数均成立。

任意 actual checkpoint 仍 displacement<=D，因此一个 infinite
inverted key pair 的 rank span <=2D-1。所有 larger keys
a∈[3D,N-D) 的 smaller inversion partners 都在 [D,N-D) 内；
这些完整 pairs 在 finite input 上全被真实执行。

令 K_w(a mod k) 是沿同一 infinite word、归给 larger key 的全部
g-chain entry inversions 数。它按 named rank residue 周期 k，
sum_(a=0)^(k-1)K_w(a)=A_w(u)。因此

\[
 W_w(x_{\rm finite})
 \ge\left\lfloor{N-4D\over k}\right\rfloor A_w(u)
 \ge\left\lfloor{N-4D\over k}\right\rfloor
       \left\lceil\log_{{\cal R}_{k,D}}F_{k,D}\right\rceil.
 \tag{484.12}
\]

这是可直接复现的全 N finite lower。这里 coefficient 至少 N/(2k)，
而 log F>=c k log(N/k)、
log R=O(log(k+1)+loglog(N+3))，得到 484.1。
旧 §319 的 O(passcount*D) spatial locality margin 不在这里使用；
否则不能得到任意趟数的 moves-only 结论。

### 9. 与任意 k-block source 合并后的 uniform arity 门槛

§432 的真实 direct-sum embedding 把任意 k-key ordinary sorting
问题放进 Fix(k)；复用已证明 §187 的 arbitrary-word moves
Omega(klog k)，对所有 2<=k<=N 得 beta_(k,W)>=cNlog(k+1)。
与 484.1 结合，

\[
 \beta_{k,W}(N)\ge
 cN\max\left\{\log(k+1),\
 {\log(N/k)\over\log(k+1)+\log\log(N+3)}\right\}
 \quad(2\le k\le N/16).
 \tag{484.13}
\]

k>N/16 时第一项已给 Omega(Nlog N)；k>=N 时入口类为所有输入。
按 log k 是否至少为 sqrt(log N) 分两种情况，即得一个对所有
arity 同时有效（但不声称 sharp）的 positive lower：

\[
 \boxed{\qquad
 \inf_{k\ge2}\beta_{k,W}(N)=\Omega(N\sqrt{\log N}).
 \qquad}
 \tag{484.14}
\]

这里 inf 只对入口约束 k，不是对 unrestricted 初始 inputs 变更定义；
任一实际 k-held merger 都不能在 worst case uniformly 只付 O(N) moves。
对于 even k，§481 的 Fix(2) subset Fix(k) 给更强的
Omega(Nlog N/loglog N)，仍应优先使用，不被本节较弱的 uniform envelope
取代。

### 10. 任意奇偶 completed-barrier 树的同源后果

与 §271/319 相同，只限定“先完整排序各 residue children，再执行
fixed parent merger”的真实架构。给 parent hard target 的每个
child rank set，按 relative order 嵌入该 child 的 hard original；
完整 child sorting 输出唯一确定的递增链，parent 仍精确遇到所选
target。递归得到 ONE common original，实际 node fees 可相加。
它不需要各节点的 witness 与 word 无关。

若 N=2^H、top nodes（size>=sqrt N）上的 arity 至多 K_N，任意
root-to-leaf 的 log-size 一步下降至多 log(2K_N)。用 484.1 或大 k
的 block source 逐 node 支付并按 leaves 双计数，得到

\[
 W_{\rm completed\ barriers}^{\max}
  =\Omega\!\left(
    {N(\log N)^2\over
       \log(2K_N)\,[\log(K_N+1)+\log\log(N+3)]}
      \right).
 \tag{484.15}
\]

固定 arity（包括 3）给 Omega(Nlog^2 N/loglog N) moves；
最大 arity polylog N 给 Omega(Nlog^2 N/(loglog N)^2)。
因此这种架构若要达到 O(Nlog N) moves，必要
log K_N=Omega(sqrt(log N))，或必须离开 completed-barrier 假设。
这是必要条件，不声称巨大 odd arity 足够；全部 even arity 的更强
§481 门槛仍保留。真正跨层 interleaving schedules 不受 484.15 直接覆盖。

### 11. 独立核验和下一步

独立 verifier 通过1316736个 actual periodic pass 的双实现交叉检查：
新算法直接数左右 inversion partners，reference 独立对 q-cycle lifts
求排序与 floor-pair 计数；包含 arbitrary q、非互素 q/k 和 odd k。
另145884条 first-active parent edges、145401个分枝 groups、
483个实际多分枝 geometric pairs、420个全部有限周期 universes、
2836个全高度 cost-capacity coefficients。

普通 numerical insertion 另核335040个全 word protected key positions、
192个同 original finite lower transfers、192个 all-arity 费用 witness、
4个 bounded-witness API 的实际 finite attainers，另有5个大整数参数
公式和3个 UNKNOWN boundaries。全部通过，全部 finite lower 计的是
实际 standard insertion successful shifts，不从 comparison proxy 推断。

本节是一个已证明的 all-arity positive moves theorem，排除了此前
尚可设想的 fixed 3-way linear merger 构造。它没有完成 unrestricted
Shellsort 的 moves 或 comparisons matching；原始输入的更强约束、
跨尺度非 completed 混合和 actual endpoint flux 仍可能绕开本架构。
单个 worst source family 也没有 uniform ORIGINAL INPUT 质量结论，
不能把本节直接升级成 odd-arity average lower。Goal 继续 ACTIVE，
次方向和用户“反向结果不能作为收束依据”的要求均保留。

| verifier/source | SHA-256 |
|---|---|
| scratch_root_periodic_first_active_branching.py | db513de770c47b70474e20ea3ef282d705f9c6a845c836a5f830099cc4e2ae5e |
| verify_root_periodic_first_active_branching.py | ce82c03e0b81ddb572d981f70baf728a40732dcee454eca810fe9dc3c382dd76 |
| scratch-root-periodic-first-active-branching-audit.json | 087fd1f738e8236c54d8f169096a064c1257ceda52409566a0f41aa8122b7bb9 |
