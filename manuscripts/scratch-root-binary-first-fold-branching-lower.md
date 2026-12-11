# §481 首 fold 父图的几何分枝：任意高度 binary moves 下界与同源递归付款

2026-10-16。Root 独立继续主目标的 binary actual-orbit 门槛。
复用 §273 的严格实际 fold、moves 公式及 binary 正规化，使用计数树与
几何分离给一个不依赖 pass 数的全高度 moves 下界；不把比较下界扣除
不受控扫描后冒充 moves 下界。新增推导未 Lean 验证，不作一般编码或
二路合并研究的文献首创声明。完整 ALL-schedule matching 仍未解决。

### 1. 范围和结论

令 beta_(2,W)(N) 为标准 insertion gap words 在所有 N-key 2-sorted
入口上的最小 worst-case successful shifts，word 预先固定，可任意
顺序、重复和任意趟数。则对所有充分大的 N，

\[
 \boxed{\quad
 \beta_{2,W}(N)=
   \Omega\!\left({N\log N\over\log\log N}\right),\qquad
 \beta_{2,W}(N)=O(N\log N).
 \quad}
 \tag{481.1}
\]

上界是已证明的 pure-three fold 构造，本节新增 lower。
这尚未匹配；它把原先只在有限高度认证的门槛推进成真正的增长下界，
并且排除了 fixed binary merger 的 O(N) moves。不得将其扩大成
unrestricted Shellsort 的 super-NlogN moves 下界。

### 2. 任意 word 的准确 moves 正规化

在 Fix(2) 上 even gaps 都惰性。完成 odd q 后，任意更大的 odd gap
q+2a 已由保序和正加法闭合持有，因此以后的非 record-low odd passes
也惰性。执行 gap 1 后的所有 passes moves 为零。
所以一个完整 merger 的 moves 可以不变地归约为
strictly descending odd word w ending 1。Comparisons 不作这种
免费删除；原始 word 的扫描仍然存在。

令 M=floor(N/2)。所有 q>=2M+1 对测试 edges 0,...,M 惰性，
正规化 word 的有效 gaps 在 1,...,2M-1。
对 positive edge e，定义

\[
 d_q(e)=\left\lfloor{e+(q-1)/2\over q}\right\rfloor,\qquad
 E_q(e)=(-1)^{d_q(e)}(e-q\,d_q(e)),\qquad
 A_w(e)=\text{沿同一 word 的累计 absolute quotient action}.
 \tag{481.2}
\]

A_w(0)=0，所有非零 e 有 A_w(e)>=1；最后 gap 1 保证全部归零。
这是实际 gross moves 的 paired-edge action，不是 endpoint 净位移。

### 3. First-fold ancestry：同一个 word 的严格父图

对每个 1<=e<=M，取 word 中第一个满足 q<=2e-1 的 gap。
此前全部 gaps 都对 e 惰性，故这个 q 正是首次非零 action。
令 p 是其在正规化 word 中的 immediate predecessor；若 q 是
首个 gap，使用 sentinel p=2M+1。写

\[
 e=dq+\epsilon t,\qquad
 d\ge1,\quad \epsilon\in\{-1,1\},\quad
 0\le t\le(q-1)/2,\quad
 p\ge2e+1,\qquad
 0\le t<e.
 \tag{481.3}
\]

t=0 时任选 epsilon=1，避免重复命名。
因为 word 在 q 之前的所有 gaps 都大于 q>=2t+1，它们对 t 也惰性；
q 自己对 t 惰性，且 action even。因此严格有

\[
 \boxed{\qquad A_w(e)=d+A_w(t).\qquad}
 \tag{481.4}
\]

注意右边是 **同一个完整 word** 在较小 edge t 上的费用，而不是
为 e 单独挑选的 suffix 或另一个输入。这使 0,...,M 形成一个
按整数大小严格下降、以 0 为根的有权 ancestry tree。

### 4. 每个父 edge/每个 action 的几何分枝数

固定 parent t、首 action d 和 epsilon，列出所有对应 child e 的
首次 gaps，按递减为 q_1>q_2>...。对较后的 q_j，其 immediate
word predecessor p_j 不大于前一个候选 q_(j-1)。由 481.3，

\[
 q_{j-1}\ge p_j\ge 2d q_j+2\epsilon t+1.
 \tag{481.5}
\]

作精确整数平移 z(q)=(2d-1)q+2 epsilon t。Canonical remainder
条件 q>=2t+1 保证 z(q)>0，即使 epsilon=-1 也成立。于是

\[
 z(q_{j-1})\ge2d\,z(q_j)+(2d-1),\qquad
 {z_{\max}\over z_{\min}}<4M.
 \tag{481.6}
\]

第二式可直接用 z_min>=2d-1、
z_max<=(2d-1)(2M-1)+2M 验证。
因此对每一个固定的 (t,d,epsilon)，候选个数至多

\[
 B_M:=1+\lfloor\log_2(4M)\rfloor,\qquad
 \text{固定 parent }t\text{ 和 action }d\text{ 的 children 数}
       \le2B_M.
 \tag{481.7}
\]

这里没有使用实际 pass 数上界：某个 word 可以很长，但在这个固定
parent/action 类中，可行首 gaps 必须几何分离。
这与先前失败的“当前原像质量常数比例”或“Mersenne 全 word 最优矩”
假设无关。

### 5. 低费用 edge 的全高度容量

令 c_k=#{0<=e<=M:A_w(e)=k}，S_k=sum_(j=0)^k c_j。
c_0=1。对 k>=1，每个 cost-k child 在 481.4 的 parent 满足
A_w(t)<k；对给定 parent，首 action 必是 d=k-A_w(t)，因此只对应
一个 d，不会再额外乘一个 k。由 481.7，

\[
 c_k\le2B_M S_{k-1},\qquad
 S_k\le D_M^k,\qquad D_M=1+2B_M.
 \tag{481.8}
\]

这是任意高度、全部合法正规 word 的已证容量界；它弱于尚未证明的
sharp ternary radius，却已足以产生增长的 moves lower。
旧 §281/284 的有限 sharp bounds 仍然有效，不能将本节误写成它们的
全高度 sharp 延伸。

### 6. 有限 area 下界和同一个 ordinary input

由非负整数 action 的 tail-sum identity，

\[
 \sum_{e=1}^M A_w(e)
   \ge \Lambda(M):=
       \sum_{k\ge0}\bigl(M+1-D_M^k\bigr)_+.
 \tag{481.9}
\]

它是可用整数运算直接计算的 finite bound。若 K 是满足
D_M^K>=M+1 的最小非负整数，则

\[
 \Lambda(M)=K(M+1)-{D_M^K-1\over D_M-1}
     =\Omega\!\left({M\log M\over\log\log M}\right).
 \tag{481.10}
\]

等号包括 M+1 恰为 D_M 的幂时的零 tail 项，不影响式子。
渐近来自 D_M=Theta(log M)，
K=log(M+1)/log D_M+O(1)，几何和为 O(M)。

§273 的合法 rank path B^M A^(M+epsilon)，epsilon=N mod 2，
给一个与 merger word **无关** 的 ordinary 2-sorted 输入：

\[
 X_N(2i)=M+i,\qquad X_N(2i+1)=i,\qquad
 W_w(X_N)=\sum_{e=1}^M A_w(e)\ge\Lambda(M).
 \tag{481.11}
\]

Even 位置长度 M+epsilon，odd 长度 M。这是交错高低源，不是两个
连续半数组的 half rotation；不要混淆旧 §169 的 sharp source。
原始任意 order/repetition word 的 moves 与其 binary 正规形相同，
所以 481.11 直接适用于原始 word，证明 481.1 的 lower。
没有把不同 e 的独立 maxima 相加。

### 7. Literal divisor atom lift

在 d 个实际 physical d-residues 中，各放一个 n-key X_n，并为各
atom 分配互不相交 rank ranges。它真 2d-sorted。
对全部 gaps 是 d 的倍数的实际完整 word，每个 atom 恰执行同一个
scaled binary merger，故

\[
 W_{\rm word}(X_{\rm lift})\ge d\,\Lambda(\lfloor n/2\rfloor).
 \tag{481.12}
\]

任意 N 不整除 d 时，可先取 d*floor(N/d) 个真实位置构造 lift，
再追加最大递增 tail；§276 的 padding 证明使 moves 不变。
**非 d-multiple 的额外 pass 不自动惰性**；若要穿插，必须另证实际
保持这个 atom 轨道。这里只在明确的 physical lift/架构中使用。

### 8. 完成 binary barrier 递归的同源 moves lower

令 N=2^H。限定架构：先用只含 even gaps 的递归 word 完整排序两个
parity 子序列，再执行一个预先固定的合法 binary merger Q_N。
Q_N 内部允许任意顺序、重复、even gaps、非 divisor gaps 和任意趟数；
限制是父 merger 之前，两个 children 已经完成。

One common original 可以选
X(i)=N-1-bitrev_H(i)。它的两个 parity children 的相对排列都是
较小的同一种 complement-bit-reversal；children 完成后，
父节点入口恰为 481.11 的交错高低源。由归纳，每一层的费用可以在
同一个原始输入上累计，而不是逐层换 witness。因此

\[
 W_{\rm completed\ binary\ recursion}(X)
 \ge\sum_{j=1}^H 2^{H-j}\Lambda(2^{j-1})
 =\Omega\!\left({N(\log N)^2\over\log\log N}\right).
 \tag{481.13}
\]

这是 moves-only 的架构下界；纯三进制 fixed mergers 给这类架构
O(Nlog^2 N) moves upper，仍留一个 loglog 间隙。
已有 §318 的 comparison 架构结论不被本节取代。
普通 bit-reversal 没有 complement 时底层有序，不能用作这个共同源；
verifier 已显式使用 complement。

### 9. Even arity 的共同输入推广

若每个 completed barrier 节点的 arity k 为偶数，481.11 的入口
2-sorted 因而也 k-sorted。给每个 k-child 指定该入口的真实 rank set，
再将 child 的共同 hard pattern 按相对秩嵌入；子排序比较保持，完成后
恰还原父交错高低源。递归给定架构即可构造 ONE common original，
无需知道各 merger words。源码提供这一实际构造并字面验证。

对 dyadic 尺寸 N=2^H、arity 是 2 的幂且最大 arity K_N=2^a，
每层 total size 为 N。Top 半数 exponent range 至少有
Omega(H/a) 个 completed levels，每层由 481.10 支付
Omega(NH/log H)。所以

\[
 W_{\rm even\ completed\ barriers}
   =\Omega\!\left({N H^2\over a\log H}\right),
 \qquad H=\log_2N,\quad a=\log_2K_N.
 \tag{481.14}
\]

固定 even arity 给 Nlog^2 N/loglog N；polylog(N) 最大 even arity
给 Nlog^2 N/(loglog N)^2。
若该架构要实现 O(Nlog N) moves，则必要
log K_N=Omega(log N/loglog N)，或者必须离开 completed-even-barrier
假设。它不是所有合法 Shellsort schedules 都必须遵守的架构。

### 10. 独立验证和原目标边界

新 verifier 通过16383个全部小 odd-subset words、212993条 first-fold
parent edges、170680个几何分枝 groups；32766条同一源的普通 numeric
insertion histories；2664个 arbitrary-order/repeated raw words；
240个较大高度 ancestry instances；180个同 original binary completed
recursions；120个 mixed-even-arity 同源递归；126个真实 divisor lifts；
249个大整数 finite lower formulas。全部通过。

证明本身是 481.3--481.8 的 first-fold 几何分枝计数，不从这些 finite
instances 外推；§273 的 exact actual-fold/source theorem 接回普通
insertion moves。初始 verifier 的普通 bit-reversal 见证未通过底层
付款，改成正确 complement 后全部通过；不是修改原始下界假设。

这一正向 theorem 关闭了“用 fixed O(N)-move binary merger 直接递归
取得全局 O(Nlog N) moves”的路线，并为所有 even completed arities
给出了同源增长下界。它**没有**证明排除 unrestricted interleaved
schedules，也没有完成 arbitrary-pass move optimum 或 Poonen--Pratt
comparison matching。主目标保持完整；后续必须研究真正跨层混合或
更大 arity，而不能把本架构验收当作全体 schedules 的必要条件。
次方向 uniform ORIGINAL INPUT 没有由一个确定性 source 推出平均
下界。Goal 保持 ACTIVE，新增结果不标记终局完成。

| verifier/source | SHA-256 |
|---|---|
| scratch_root_binary_first_fold_branching.py | 77fb95a4db941cc7a09eb7b01d9a2565cb222ddb48baccb4d18517fc924e13d4 |
| verify_root_binary_first_fold_branching.py | 8a887a7e92b8792bba8fc2f757906e3276911dc91f01cc2685d73daf5aed1472 |
| scratch-root-binary-first-fold-branching-audit.json | c17802ce46b528674b5c918f1ad747288e03515beeaee49875681a0666ec95a2 |
