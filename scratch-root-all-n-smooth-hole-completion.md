# §542 真实 retained 半群的 all-N smooth-hole 完成器与全部取得费

2026-10-16。并行正向全N构造路线，主代理接入。复用Pratt的2/3完成论证，新增
joint semigroup的精确smooth-hole前沿、任意N unequal-chain费用、实际prefix拼接；
比§432仅按conductor截断的fallback更细。详证/独立实现见
`scratch-route-all-n-ferrers-completion.md`及同前缀文件。未Lean/外部验证，主goal ACTIVE。

### 1. 任意 gcd/非cofinite 的精确固定完成 word

A 是实际已持的正gaps，S=<A>含0，允许A空、非cofinite或gcd>1。定义

\[
 D_{S,N}=\{(a,b)\in\mathbb Z_{\ge0}^2:2^a3^b<N,\ 2^a3^b\notin S\},\qquad
 Q_{S,N}=\operatorname{descending}\{2^a3^b:(a,b)\in D_{S,N}\}.
 \tag{542.1}
\]

D是有限Ferrers下闭图，因为持有一个gap就持有它的全部整数倍。Q固定、只依赖
A,N、不看输入。每个实际g-pass前，2g和3g或者已在S、或者≥N vacuous、或者
作为更大的hole已实际执行。因此每条g-chain当时保持局部2/3，所有局部距离≥2
已序；仅可能有相邻不重叠inversion matching。执行一次g即可修复。gap1若未
在入口持有，必在Q，故完整排序。全部旧orders按真实preservation保留，无reset
或free跨divisor atom假设。全局gap可以改变gcd，证明不固定某个divisor partition。

### 2. 不等长真实链的共同sharp单趟账

对所有实际chain lengths，令

\[
 M(N,g)=g\lfloor N/(2g)\rfloor+\max(0,(N\bmod2g)-g),\qquad
 W_g\le M(N,g),\quad C_g\le(N-g)_++M((N-g)_+,g).
 \tag{542.2}
\]

它们对Fix(2g,3g)可由一个普通输入同时达到：偶长链反转(0,1),(2,3),...；奇长链
留root0并反转(1,2),(3,4),...。chain moves≤floor(L/2)；每次非root inversion
才有额外失败比较，故 C≤L−1+floor((L−1)/2)。把这些真chain模板交错即可。
尾部逐pass求和是同一actual history的有效upper，不声称逐pass最坏来源同时可达。
若p=|D|，moves≤Np/2，comparisons≤3Np/2，原始扫描逐趟N−g全付。

### 3. 两基数monomial支持的精确加法闭包简化

若全部retained generators为2^(a_i)3^(b_i)，则所有a,b均有

\[
 2^a3^b\in\langle2^{a_i}3^{b_i}:i\rangle
 \quad\Longleftrightarrow\quad\exists i:\ a_i\le a,\ b_i\le b.
 \tag{542.3}
\]

反向显然；证明非平凡方向：若无generator整除target，每summand或者2指数>a，
或者3指数>b。把假想表示分组得到target=U2^(a+1)+V3^(b+1)。模2^(a+1)迫
2^a|V且V>0，故V3^(b+1)≥3target矛盾。两互素整数bases≥2同证，不需素性。
不能未经证明扩至三坐标，例如30=3·4+2·9却不被4或9整除。

所以行b中holes数恰为有限N cutoff exponent与min_(b_i≤b)a_i的较小者；按整数
幂比较而非浮点log实现。只需指数前沿，无Apéry/LCM大状态。一般非smooth A
则精确Apéry（不可达residue为∞）给membership，每行二分；允许gcd>1。
描述O(logN)行，已取得Apéry表后O(logN loglogN)membership查询，展开word另付p。
这些是离线schedule构造费，不是对input偷偷执行的比较。资源不足无部分word。

### 4. 任意原始prefix P 的合法 all-N 拼接

P可以任意次序、重复、non-smooth gaps。其真实输出保持A=positive gaps(P)，
因此 P接Q是真正对任意原始input完成排序的固定word。删除≥N vacuous passes，
记U(N,h)=Σ_(实际h-chain)binom(L,2)，则保守且完整的原始费用为

\[
 W_{PQ}\le\sum_{h\in P}U(N,h)+\sum_{g\in Q}M(N,g),\qquad
 C_{PQ}\le\sum_{h\in P}U(N,h)+\sum_{g\in Q}[N-g+M(N-g,g)].
 \tag{542.4}
\]

W_h,C_h≤U是原始insertion链上界，repeated scans仍全保留。已有更强same-history
prefix证书可替换此松的取得费，不能省略。所有N包括短链不齐、N1的空word。

例如S=<4,9>的全部smooth holes恰{1,2,3,6}。N≥7时尾固定(6,3,2,1)，相较
conductor24以下10个Pratt gaps只需4个。N200尾上界W397、C1179、scans788、
TOTAL2364。原始P=(4,9)则完整word为(4,9,6,3,2,1)，仍必须加入前两趟取得费。

新verifier terminal0并经root重跑：1590独立coin-DP前沿、10000smooth闭包恒等式、
16289共同W/C单趟attainers、10216穷举held完整历史/45313actual passes、1584任意
paid original-prefix sorters、4097-bit N无Apéry前沿、3UNKNOWN。全部是新独立文件。

正向用途是给任意paid retained-prefix搜索一个更小、可执行且费用完整的尾部，
不是独立atom maxima之和，也不是cofinite下才能使用的收尾。未证明最佳tail、
未改善Pratt的全局O(Nlog²N)阶，最终matching及growing paid prefix预算仍开放。

| 文件 | SHA-256 |
|---|---|
| scratch-route-all-n-ferrers-completion.md | cb9088d1dee076adb626bc8489151703df6cef8d2de7066b11e5b8ed765b890f |
| scratch-route-all-n-ferrers-completion.py | 656f6f783be38752139024e415c375446de9f5682317ed43add134564c129ab8 |
| scratch-route-all-n-ferrers-completion-verify.py | a143a5d51a50a2d9c827be1369e87bc8c16f53fa02c7902e38da7a652d493c76 |
| scratch-route-all-n-ferrers-completion-audit.json | 77a0bd546d2de5ac838a309583c79c96019cb46b812332ceb7ce02c6fcdc9064 |
