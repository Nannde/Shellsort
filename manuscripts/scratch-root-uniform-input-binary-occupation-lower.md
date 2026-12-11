# §482 真 uniform INPUT 的 binary occupation：精确 bridge 系数、增长 moves 下界与完整子排序推前

2026-10-16。Root 独立继续 §481，同时推进用户新增的平均 TOTAL 次方向。
本节的随机性是 **INPUT**，word 始终固定。复用 §273 的实际 paired-edge
action、§481 的全高度 area lower，以及经典二项式 bridge 计数。
新增结论未 Lean 验证，不作一般随机游走或 two-list merger 文献首创声明。

### 1. 结论及输入分布

令 U_(2,N) 为 N-key ordinary 2-sorted permutations 的均匀分布。
每个输入由 even-chain 的 rank subset 唯一确定；其大小为
binom(N,floor(N/2))。对任何预先固定、合法、完成该类排序的标准 gap
word w（任意趟数、顺序和重复）有

\[
 \boxed{\qquad
 \mathbb E_{x\sim U_{2,N}}W_w(x)
   =\Omega\!\left({N\log N\over\log\log N}\right).
 \qquad}
 \tag{482.1}
\]

它是实际 successful-shift lower，不是 comparison lower 扣去 scans。
纯三进制 fixed merger 的已证 worst upper O(Nlog N) 也给该期望 upper；
仍有 loglog 间隙。U_(2,N) 不是任意 Shellsort prefix 的默认输出 law；
本节只在第 6 节证明的一种真实 completed-child 边界使用它。

### 2. 一条共同 rank bridge 的 exact occupation

写 N=2m+epsilon，epsilon∈{0,1}。按 numeric ranks 递增读 A/B parity
颜色，得到均匀 nearest-neighbor bridge H，H_0=0、H_N=epsilon。
对整数 edge h=(h,h+1)，记 U_h 是其 upcrossing 次数。
除 h=0 在 epsilon=1 时多一次 unmatched traversal 外，每个 edge
upcrossings=downcrossings。§273 的 action A_w(0)=0，且对 signed
edge index 偶对称，所以对同一普通输入严格有

\[
 W_w(x)=\sum_{e=1}^{m}A_w(e)C_e(H),\qquad
 C_e(H)=U_e(H)+U_{-e}(H).
 \tag{482.2}
\]

这里先按 §273 作仅保持 moves 的 binary 正规化；even/非record
passes 的原始 comparisons 并未删除。所有 e 使用 ONE 初始 rank path，
不是逐 edge 独立选输入。对本节 word w，A_w 是固定的确定性数组。

### 3. 全尺寸精确系数，含 odd N

定义 b_j(N)=binom(N,m-j)/binom(N,m)，1<=j<=m。
经典 marked-bridge convolution 给

\[
 \mu_e(N):=\mathbb E C_e(H)=
 \begin{cases}
 b_e(N)+2\sum_{j=e+1}^{m}b_j(N),&N=2m,\\
 2\sum_{j=e}^{m}b_j(N),&N=2m+1.
 \end{cases}
 \qquad
 \mathbb E W_w=\sum_{e=1}^{m}\mu_e(N)A_w(e).
 \tag{482.3}
\]

为明确这不是借用一个错误的中途均匀像，给出独立计数证明。
令 F_h(z) 是所有从 0 到 h 的无限制 ±1 walks 按长度的 generating
function。若 R=z(1+R^2)、R(0)=0，则
F_h(z)=R^abs(h)/sqrt(1-4z^2)。
Marked upcrossing h->h+1 将 walk 分成两个独立长度段，因此其总数是
[z^(N-1)]F_h(z)F_(h+1-epsilon)(z)。
使用

\[
 z(1-R^2)=R\sqrt{1-4z^2},
 \tag{482.4}
\]

将上述乘积展开为 binomial tails：even N 时 nonnegative edge h 的
upcrossing 总数为 sum_(j>=h+1)binom(2m,m-j)，negative edge -e
对应 sum_(j>=e)binom(2m,m-j)；odd N 时两侧 e/-e 都对应
sum_(j>=e)binom(2m+1,m-j)。除以 bridge 总数 binom(N,m)，恰得
482.3。其整数 numerator 由新 pure 模块直接输出。

### 4. sqrt(N) 窗口内的统一正 occupation

令 m>=16，L=floor(sqrt(m)/2)、r=floor(L/2)。
对 1<=j<=L，有精确 product

\[
 b_j(2m)=\prod_{t=1}^j
       \left(1-\frac{2t-1}{m+t}\right),\qquad
 b_j(2m+1)=\prod_{t=1}^j
       \left(1-\frac{2t}{m+t+1}\right).
 \tag{482.5}
\]

用 product(1-a_t)>=1-sum a_t。Even 时和至多 j^2/m<=1/4；
odd 时和至多 j(j+1)/m<=1/4+1/(2sqrt(m))<=1/2。
因此两种 parity 都有 b_j>=1/2。由 482.3，

\[
 1\le e\le r:\qquad
 \mu_e(N)\ge L/2,\qquad
 \mathbb E W_w\ge\frac L2\sum_{e=1}^{r}A_w(e)
                 \ge\frac L2\Lambda(r).
 \tag{482.6}
\]

对 r 上的 area 使用 §481 时，可先删除所有 gap>=2r+1；它们在整条
edge-radius-r 轨道上都惰性。剩余 word 仍 ending 1，所以这个 lower
与原 N 的任意 fixed merger word 相容。
L,r=Theta(sqrt(N))、Lambda(r)=Omega(r log r/loglog r)，给出 482.1。

没有将 uniform INPUT 换成 uniform WORD；也没有把不同 e 最大值相加。
平均下界来自 **每个** fixed word 的整段 action area 都必须增长，
而真实 uniform bridge 在整段上有统一正 occupation。

### 5. 不需渐近符号的 finite envelope

系数 mu_e 随 e 非增。对任意 1<=r<=m，截断 482.3 并用 §481：

\[
 \mathbb E W_w\ge
     \mu_r(N)\Lambda(r),\qquad
 \underline B(N):=\max_{1\le r\le m}\mu_r(N)\Lambda(r)
     \le\min_w\mathbb E_{U_{2,N}}W_w.
 \tag{482.7}
\]

新算法用整数 binomial numerators 和 exact Fractions 计算该 lower，
它**不是**最优 word 的 exact value。482.6 是其中一个可解析的
sqrt(N) 选择，保证全尺寸渐近；小 N 也可以使用 482.7 的非零 lower。

### 6. 真实 uniform original INPUT 的特定推前：完整 disjoint-child sorting

考虑一个固定 physical node 的 n 个互异 keys，原始相对排列均匀。
其 parity children 的大小为 a=ceil(n/2)、b=floor(n/2)。
在发生任何跨 children 的 parent merger 之前，只允许每个 child
内部操作，并且两个 child 都被**完整排序**。

每个指定的 even-child rank subset 恰有 a!*b! 个 original relative
permutations；不论内部算法怎么执行，完成后的 child lists 都唯一
等于该 rank subset 及其 complement 的递增序列。因此实际 output law
恰为 U_(2,n)，与 child 算法的 cost 可能相关，但不影响下面的期望相加：

\[
 \Pr\{\text{completed children output }x\mid
          \text{node key set}\}
     ={a!\,b!\over n!}
     ={1\over\binom n b},
 \qquad x\in\operatorname{Fix}(2).
 \tag{482.8}
\]

这是从 uniform original permutations 直接数出的同一个 actual prefix
pushforward，**只条件于 node key set**；没有声称条件于整个已观察
history/cost 后仍然均匀。任意混合 gaps 的一般 prefix 不符合这里的
disjoint-child/complete 假设，仍受 §421 的非均匀像边界约束。

### 7. Completed binary recursion 的真 average moves lower

对 N=2^H 的标准 completed parity-barrier 递归，每个 parent merger
word 预先固定，可含任意内部顺序、重复和 nondivisor gaps。
在全输入均匀原始 law 下，固定一个 node 的 key set 后，其子排序
前相对排列均匀；完成两个 child 后用 482.8，再用 482.6。
不同节点和阶段的费用允许相关，线性期望即可：

\[
 \begin{split}
 \mathbb E_{\mathrm{uniform}\ S_N}W_{\rm recursion}
 &\ge
   \sum_{j=1}^{H}2^{H-j}
       \left[\frac{L_j}{2}\Lambda(r_j)\right]\\
 &=\Omega\!\left(\frac{N H^2}{\log H}\right)
  =\boxed{\Omega\!\left(
       \frac{N(\log N)^2}{\log\log N}\right)},
 \end{split}
 \quad
 L_j=\left\lfloor\frac{\sqrt{\lfloor2^j/2\rfloor}}2\right\rfloor,\quad
 r_j=\lfloor L_j/2\rfloor.
 \tag{482.9}
\]

小 j 若 r_j=0，则该项取零，不影响增长结论。
这里全部输入仍是原始 N-key uniform permutations，不能用“某个
rare worst source 的个数”来解释这个平均 lower。
Odd 或 growing even arity 的 uniform Fix(k) law 不能因 Fix(2) subset
Fix(k) 就继承此平均 lower；本节没有作这种错误的分布转移。

标准 key comparisons 及 total running time 都至少为 moves，因此
同类 completed binary architecture 的平均 TOTAL O(Nlog N) 也被排除。
它不是排除全部合法 schedules 的平均 NlogN：真正跨层 interleaving
的 prefix 不满足 482.8，原次方向仍开放。

### 8. 验证、正向意义和剩余义务

独立 verifier 全部通过：26363 个全部小 uniform bridge paths、
15 个 exact coefficient profiles、72520 条 ordinary insertion/
rank occupation histories、240 个 fixed-word uniform INPUT exact means、
46232 个 uniform original child pushforwards、7 个 exact child output
laws、242076 条 unrestricted original complete-recursion histories、
18 个 exact architecture expected-cost decompositions，以及142个增长
even/odd 参数的有限 lower。Preimages、numeric insertion、bridge
upcrossings 和 binomial coefficients 分别实现，未把同一公式当作
它自身的独立验证。

全尺寸证明由 482.3 的 marked-bridge 计数、482.5 的 product 界、
§481 的 all-height ancestry lower 和 482.8 的真实 preimage 数组成。
本节给出的是一个严格的 INPUT-distribution 增长定理及 paid
cross-level transfer，不是新记账符号或随机 WORD 实验。

主问题仍要求 unrestricted input-independent schedules 的 moves/
comparisons matching；§481/482 只把 completed binary 路线的困难
在 worst/average 两种口径上都定量化。下一步必须允许实际跨层混合，
或为更大的 arity 建立不同的共同核，而不能把本类架构当作全体
schedules。Goal 保持 ACTIVE，所有终局义务与次方向原范围不缩小。

| verifier/source | SHA-256 |
|---|---|
| scratch_root_uniform_binary_occupation_lower.py | 3412f433809c79a209d8b696662a335d0c41f98ca13bba3e3e414ffa71a95115 |
| verify_root_uniform_binary_occupation_lower.py | f3dd55122424ee1ed0420a406d1a479133bcd2cc43676438833cd1434a7a487c |
| scratch-root-uniform-binary-occupation-lower-audit.json | 4991a7bce9c2c63c23699d40473fdb78feef0f80613aa1fa071b459f6c956d57 |
