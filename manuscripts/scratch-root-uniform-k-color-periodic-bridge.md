# §485 真 uniform INPUT 的固定 arity moves 下界：原始 rank-window 到周期费用的精确桥梁

2026-10-16。Root 独立继续 §484。复用 §276 的实际 LOW+marker 费用、
§484 的全高度周期容量，结合精确多元超几何计数。随机性只在 INPUT，
word 始终固定。未 Lean 验证，不作一般概率工具的文献首创声明。

### 1. 结论和适用分布

令 U_(k,N) 为所有普通 k-sorted N-key permutations 的均匀 law。
对每个固定 k>=2，任意预先固定、合法、完成该入口类排序的标准
insertion Shellsort word w（任意顺序、重复、趟数）都有

\[
 \boxed{\quad
 \mathbb E_{U_{k,N}}W_w
   =\Omega_k\!\left(\frac{N\log N}{\log\log N}\right).
 \quad}
 \tag{485.1}
\]

下界直接是 moves，不从 comparisons 扣扫描。常数依赖 k，尤其没有
用该式证明 growing-k 的 uniform mean lower。旧 fixed-k upper
O_k(Nlog N) 保持，仍有 loglog 间隙。本节也将该 law 接回真实的
uniform-original completed-child prefix；不假定一般中途像均匀。

### 2. 原始 rank-prefix counts 的精确概率

实际 physical k-chain 长度为 ell_r=ceil((N-r)/k)，0<=r<k。
按初始 numeric ranks 递增读 residue color，得到均匀 multiset
colorword，各颜色有 ell_r 次。令 rank tau 前的 counts 为 a，
sum a_r=tau。其概率和接着 k 个 ranks 的 canonical colors
0,1,...,k-1 的条件概率分别为

\[
 {\cal P}_{\tau}(a)=
 \frac{\prod_r\binom{\ell_r}{a_r}}{\binom N\tau},
 \qquad
 \pi_\tau(a)=
 \frac{\prod_r(\ell_r-a_r)}
             {\prod_{r=0}^{k-1}(N-\tau-r)}.
 \tag{485.2}
\]

后者只用于 tau+k<=N；有某个 a_r=ell_r 时为零。这是原始 rank
path 的 without-replacement 计数，与执行到哪个 gap 无关。

### 3. 一个 rank block 的 actual periodic fee

固定 a 且所有 a_r<ell_r。构造 infinite ordinary integer bijection

\[
 X_a(i)=i+\tau-k a_{i\bmod k},
 \qquad \tau=\sum_r a_r.
 \tag{485.3}
\]

其 forward displacement 为 v_r=tau-k a_r，sum v=0；
key residues r+tau mod k 各异，是真 k-periodic zero-charge bijection。
|v_r|<=N+k，所以其 inverse window 属于 §484 的 U_(k,N+k)。
固定 tau 时 a->X_a 是注入，可由 v 直接还原 a。

设事件 E_a 为 rank window [tau,tau+k) 的原始 colors 恰为
0,1,...,k-1。此时 key tau+r 初始在 r+k a_r，和 X_a 相同；
在 threshold tau 时两边的有限 LOW set 都是 B(a)。
对 thresholds tau,...,tau+k，X_a 在 [0,N) 外左侧全 LOW、
右侧全 HIGH，且这 k 个 marker keys 都真在窗口内。

Complete sorts 与同一 numeric threshold 相容；constant exterior
padding 经任意多趟保持。因此沿完整 fixed word，两边 LOW+marker
的实际轨道及每个 marker 的 smaller-endpoint move fee 完全相同。
这只要求这些 thresholds 一致，未要求整个 finite numeric array
与周期数组相等，也没有冻结其他 gates。

令 F_w(a) 是 X_a 的 whole-word moves per k-period，W_tau(x) 是
归给这 k 个原始 numeric ranks 的实际 smaller-endpoint moves。
连续 k 个 keys 恰覆盖一个周期的全部 key residues，所以

\[
 \boxed{\quad E_a\ \Longrightarrow\ W_\tau(x)=F_w(a).\quad}
 \tag{485.4}
\]

原始 rank-window 之外的 lower/higher ranks 可采用任意相容 k-chain
内部次序；§276 的 intrinsic marker fee 只依相应 LOW mask/marker。
不会因为其他数值 background 变化而失去此同 word identity。

### 4. 精确 finite mean contribution

选择一组互不重叠、仅依 N,k 的 rank windows，其起点集合为 T。
其他 color patterns 的费用非负，故严格有

\[
 \mathbb E W_w\ge
 \sum_{\tau\in{\cal T}}\sum_{\substack{\sum a_r=\tau\\a_r<\ell_r}}
   {\cal P}_{\tau}(a)\,\pi_\tau(a)\,F_w(a).
 \tag{485.5}
\]

所有项来自同一 uniform original rank-color law、同一个 fixed word。
不同 windows 可以高度相关，线性期望即可。每个 move 按 smaller key
归属唯一 window，不重复收费。新算法用 exact Fractions 计算右侧；
它不是完整 mean 或最优 word value。状态超上限返回 UNKNOWN。

### 5. 超几何 point-probability 与周期容量

当 N>=2k、tau 在 [N/3,2N/3] 时，有统一固定-k peak bound

\[
 {\cal P}_\tau(a)\le C_k N^{-(k-1)/2},
 \quad C_k=2^{k+2}(2k)^{\lceil k/2\rceil}.
 \tag{485.6}
\]

证明令 p=tau/N。485.2 等于 k 个 Bin(ell_r,p) point probabilities
的乘积，除以 Bin(N,p) 在其 mean tau 的 point probability。
Elementary Stirling bounds 分别给每个 numerator<=2/sqrt(ell_r)，
denominator>=1/(4sqrt N)，并用 ell_r>=N/(2k)。
不需要正态近似，也不先假定 a 典型。

由 §484，所有费用至多 h 的 periodic states 个数至多
R_(k,N+k)^h。固定 tau 下 485.3 注入，故

\[
 \#\{a:\sum a_r=\tau,\ F_w(a)\le h\}\le R_{k,N+k}^{h},
 \qquad
 \Pr_\tau\{F_w(a)\le h\}
    \le C_k N^{-(k-1)/2}R_{k,N+k}^{h}.
 \tag{485.7}
\]

这里 R_(k,D)=(2k+1)^2(1+k^3 B_D)，
B_D=1+floor(log_2(2D))。没有把不同 tau 的公共平移重复当新 states。

### 6. Canonical event 的真实概率和全尺寸 lower

定义 typical counts 为 ell_r/6<=a_r<=5ell_r/6，对全部 r 同时成立。
超几何 mean=tau ell_r/N、variance<=ell_r/4。在 bulk tau 范围，
到任一 bad boundary 距离至少 ell_r/6，Chebyshev 和 union bound 给

\[
 \Pr_\tau\{\text{not typical}\}\le18k^2/N,\qquad
 \text{typical }a:\ \pi_\tau(a)\ge(12k)^{-k}.
 \tag{485.8}
\]

第二项直接来自各 remaining count>=ell_r/6>=N/(12k)，
485.2 分母每项<=N。没有把下一个 actual gap 当均匀，随机的是原始
输入 rank-color 的一段。

取 N>=72k^2，选择 h>=0 满足

\[
 16C_k^2R_{k,N+k}^{2h}\le N^{k-1}.
 \tag{485.9}
\]

则 cheap-state 概率<=1/4，not-typical<=1/4，
至少1/2的 count 质量同时满足 typical 且 F_w(a)>h。
在这些 counts 上，canonical event 条件概率至少 (12k)^(-k)。

令 T 为 [ceil(N/3),floor(2N/3)-k] 中 k 的倍数，起点相距 k，
个数 L_(N,k)>=N/(6k)。代入 485.5，

\[
 \boxed{\quad
 \mathbb E W_w\ge\frac{L_{N,k}(h+1)}{2(12k)^k}.
 \quad}
 \tag{485.10}
\]

每个固定 k，R_(k,N+k)=Theta_k(log N)，最大合法 h 是
Theta_k(log N/loglog N)，所以得到485.1。
若有限 N 尚不允许 h=0，则 API 返回合法0 lower；
整数工作量超 cap 返回 UNKNOWN，不输出伪造值。
窗口个数按整数闭式算，不枚举巨大 N 的全部起点。

常数 (12k)^(-k) 的衰减是本证明的真实限制；不得据此声称
polylog(N) arity 的同阶平均 lower。更强 growing-k mean 门槛仍需
其他 actual occupation 分析。

### 7. Uniform original INPUT 经完整 k-child prefix 的真实推前

在一个 n-key node 内，parent merger 前只操作各 physical residue
child，直到它们全部完整排序。原始输入均匀，仅条件于该 node 的
key set。每个 child rank allocation 恰有 prod ell_r! 个 original
preimages，完整排序后 output 唯一。因此

\[
 \Pr\{\text{completed-child output }x\mid\text{node key set}\}
   =\frac{\prod_r\ell_r!}{n!},
 \qquad x\in\operatorname{Fix}(k).
 \tag{485.11}
\]

即真实 uniform U_(k,n)，含不等长 children、odd/even k。
不条件于全部已观察 child histories 或 costs；也不推广到一般
cross-child mixing prefix。所有 child acquisition fees 仍计入其他
实际节点，parent/child fees 可以相关而不影响线性期望。

### 8. 任意 bounded arity 完成屏障架构的 mean moves

若所有 node 的 2<=k_v<=K，其中 K 固定不依 N，
取有限集合2..K中的 lower 常数最小值 c_K>0。对每个足够大的 node，
485.11 和485.1给 expected cost>=c_K n log n/loglog n。

每个 child size>=parent size/(2K)。从 root 降到 sqrt N 以下，
每条 leaf path 至少有 Omega_K(log N) 个 top nodes。
按 N 个 leaves 双计数，再对同一 original uniform law 线性相加，
对任意 N 得

\[
 \boxed{\quad
 \mathbb E_{\mathrm{uniform}\ S_N}
     W_{\rm bounded\ completed\ barriers}
    =\Omega_K\!\left(
            \frac{N(\log N)^2}{\log\log N}\right).
 \quad}
 \tag{485.12}
\]

包括固定三路和混合二/三/五路等。Comparisons 和 TOTAL 都>=moves，
所以这类架构不能完成次方向的平均 TOTAL O(Nlog N)。
这一限制不能扩大到真正跨层混合 schedules；它们不满足485.11。
§483 给本类一个明确 full sorting 构造，mean Theta(Nlog^2 N)，
本 lower 仍差 loglog，并非最终 matching。

### 9. 独立核验与证明边界

Verifier 通过12756个 ordinary canonical rank-block/period fees、
54753条全部小 uniform INPUT histories、736个 exact prefix laws、
516个 exact 条件 color-block 概率、57个 exact pattern-lower means
（其中12个非零）、216个较大 finite rank-window bridges、
88个 exact 超几何 peak/typical profiles。

另138648条 uniform ORIGINAL permutations 的 k-child 推前、
14个真实完整 child laws、50个巨大整数参数 finite certificates、
2个资源限制 UNKNOWN，全部通过。初版巨大 N 检查展开全部窗口而触发
MemoryError，已改用整数 closed count，未改变证明。
字面 insertion、rank-color counting 和 periodic pass 分别实现；
all-size结论来自概率界、周期容量和精确 LOW/marker 桥梁，
不是样本或正态拟合。

这把奇数 arity 的周期 worst sources 合法接回 uniform INPUT 质量，
没有用 rare-source 个数代替平均证明。原 unrestricted moves/
comparisons matching 和一般 schedules 的平均 TOTAL NlogN 仍开放。
继续研究 growing arity 或跨层混合的正向构造及实际 endpoint/
Carleson 付款；goal保持 ACTIVE，不把架构排除当作终局。

| verifier/source | SHA-256 |
|---|---|
| scratch_root_uniform_k_color_periodic_bridge.py | 83d5561d2116b989fcc43bc429edae0d859a4be79fad71e67dba7b50d364c78f |
| verify_root_uniform_k_color_periodic_bridge.py | 8206556087d7c218d35f892d663847fd5cf3c176638da64d20c9dede984a4db8 |
| scratch-root-uniform-k-color-periodic-bridge-audit.json | 7a70157fe6db0b882cde0987295d41796880ef74dfb90558506176f03f3f1abe |
| scratch-root-uniform-k-color-periodic-bridge-lab.json | 230ceee1db8b3ddd2b97534c62d26e6def12147dae420b7bbf940c7823d15fb7 |
