# §495 实际周期轨道的奇 gap 退火：统一二次 drift 与已付款清理

2026-10-16。Root 独立续 §494。证明一个对任意当前周期状态成立的
正向能量下降；随机选择完整 ordinary insertion gaps，word 在 INPUT
出现前抽取。状态始终沿实际轨道演化，不重置 residue 独立性。未 Lean。
本节首先给周期 WORD-mean 上界；真实 INPUT 与全 N 的结论另行拼接。

### 1. 模型、精确能量账与 footrule

令 k>=2 为 2 的幂，X(i)=i+v_(i mod k) 是 Z 上的双射，sum_r v_r=0。
记 Q(X)=sum_r v_r²，K_g 为完整 g-sort 的每 period successful shifts。
输出 X' 仍是相同 period 的零 charge 双射，且 Q(X')<=Q(X)。有

\[
 Q(X)-Q(X')=2g\sum_{i=0}^{k-1}\sum_{a\ge1}
       (v_i-v_{(i+ag)\bmod k}-ag)_+.
 \tag{495.1}
\]

这是实际 inversion pairs 的 value-span 账。有限 g-chain 中，每个
initial inverted pair 恰好交换一次；相邻 chain sites 上交换 A>B
将 sum(value-position)² 降低 2g(A-B)。取增长的 period 窗口，边界
仅有固定宽度受影响，除以 period 数即得上式。v、g 固定时 inversion
span 有界，所以不存在未付的无限 boundary 密度。各 gcd(g,k) 轨道
的排序 alignment 由该轨道的 charge 保留，与已验证的 affine pass
一致。这里不假定 gcd(g,k)=1。

令 u,u' 为 inverse displacement vectors，均有平方范数 Q、Q'。
有限 permutation 的 inversions 与 footrule 满足 Inv<=F<=2Inv；
可逐 insertion 或相邻交换证明。对各 g-chain 取同样的窗口极限，得

\[
 K_g\le E_g:=\frac1g\sum_{r=0}^{k-1}|u'_r-u_r|
      \le2K_g,\qquad
 K_g\le\frac{\sqrt{kQ} +\sqrt{kQ'}}g
      \le\frac{2\sqrt{kQ}}g.
 \tag{495.2}
\]

inverse squared norm 与 forward 相同，因为 output residues 是一个
permutation。495.2 计算每 pass 的实际 net endpoint movement；没有
把全 word 的净变化误认成累计 moves。

### 2. 全部奇 lag 的 residue 覆盖与严格 drift

取整数 h>=2k，g 均匀分布在 [h,2h) 的奇数上。任意奇 a 乘法置换
mod k 的奇 residue；每个奇 residue 在 gap 区间出现至少 floor(h/k)
次，故其概率至少 1/(2k)。在 495.1 中保留奇 a，使用 g>=h、g<2h，
对每一对相反 parity 的 i,j 得

\[
 \mathbb E_g[Q-Q']\ge\frac h k
    \sum_{i-j\ {\rm odd}}\sum_{\substack{a\ge1\\a\ {\rm odd}}}
                  (v_i-v_j-2ah)_+.
 \tag{495.3}
\]

对 x>=0，令 m 为使 (4m-2)h<x 的正奇 lag 个数，即
`m=max(0,(x+2h-1)//(4h))`（整数 x）。其和为 mx-2hm²；m 距离
x/(4h) 至多 1/2，故该和 >=x²/(8h)-h/2。负 x 使用 x_+ 后仍成立。
另一方面 sum v=0 给出完整 cross-parity coercivity：

\[
 \sum_{i-j\ {\rm odd}}(v_i-v_j)_+^2
       =\frac k2 Q+2\left(\sum_{i\ {\rm even}}v_i\right)^2
       \ge\frac k2Q.
 \tag{495.4}
\]

ordered cross-parity pairs 有 k²/2 个。代回 495.3，得绝对常数的
**任意当前状态** drift：

\[
 \boxed{\quad \mathbb E_g Q(X')\le\frac{15}{16}Q(X)+\frac14kh^2.
       \quad}
 \tag{495.5}
\]

zero charge、power-of-two period 与完整奇 gap 分布是证明前提，不能
改成任意 period、非零 charge 或只选一个随机 residue。此 drift 可
条件于任意真实 prefix history 使用；没有 post-pass iid 假设。

### 3. 对 cap n 的输入无关有限退火 word

设 h_0=floor((n-1)/2)，h_stop=max(128,4k)。只要 h_t>=h_stop，独立
均匀选该温度区间的奇 gap，然后令 h_(t+1)=ceil(63h_t/64)。温度
是确定性的，所有 gaps 可在 INPUT 前一次抽取；合法地同时适用于
actual sizes n,n-1（小于 actual length 的才产生实际 pass）。若没有
高温 pass，使用 full Pratt<n 作为有限 basecase。

对高温阶段，有

\[
 \frac{63}{64}h_t\le h_{t+1}\le\frac{127}{128}h_t<h_t,
 \qquad L_{\rm hi}=O(\log n),\qquad
 \mathbb E Q_t\le64kh_t^2
       \quad\text{若 }\max|v_r|\le2n.
 \tag{495.6}
\]

初始 Q<=4kn²<=64kh_0²（有高温 pass 时 n 远大于 6）。归纳用
`(15/16)*64+1/4 <=64*(63/64)^2`。由 495.2 与 Jensen，每个高温
pass 的期望 K 至多 16k。即使状态与所有过去 gaps 高度相关，条件
drift 后取期望仍成立。

最后执行温度 h_last 满足 h_last<64h_stop/63，其奇 gap q_last
满足 q_last<256k。此时保留 k-order 与 q_last-order，gcd(k,q_last)=1。
两生成元 semigroup conductor 为 (k-1)(q_last-1)<256k²。因此所有
数值 gaps>=c:=256k² 的 order 已经真实持有。

随后按数值降序执行全部 2^a3^b<c 且 <n 的 gaps。任何 cleanup gap g
的 2g、3g 不是已由 conductor 持有，就是已在 cleanup 实际完成。
于是它的 g-chains 上只有互不相交的 adjacent inversions：2g、3g
及加法闭包包含所有 >=2 的 chain distances。因此每 cleanup pass
W<=m/2，周期 K<=k/2。gap1 确保排序；不存在失败概率。

cleanup pass 数 P<=O(log²(k+1))，得到全 word 的正向预算

\[
 \boxed{\quad
 \mathbb E_{\rm WORD}K_w(X)
      \le A(n,k):=16k L_{\rm hi}+\frac k2 P
      =O\bigl(k[\log n+\log^2(k+1)]\bigr).
 \quad}
 \tag{495.7}
\]

适用于每一个 max displacement<=2n 的零 charge k-period 输入，同一
word 分布不依赖 X。常数统一于 n,k。ordinary finite Fix(k) 入口也
始终被该 word 排序，但 **不能**将周期每 period 预算直接乘以 m/k
当作 finite INPUT upper；需要 §494 的全 rank transport。

### 4. 独立核验与证明边界

verifier 检查 14000 个精确 odd-lag triangular bounds，156 个 parity
coercivity，7761 个独立 initial rank-span 计算与 Qdrop/footrule，
468 个枚举全部 odd gaps 的完整 drift。另 18 个两阶段 exact 积分
保留真实相关状态；180 个 ordinary 有限完整插入 pass 核验 central
key period 的 shifts 与 inverse alignment，不调用 affine sorter 来
产生该普通输出。16 个温度/conductor 参数、102 条完整 periodic
退火和 cleanup histories、1536 个 finite Fix(k) 实际 sorting inputs
均通过。有限核验支持实现；全 size 证明是 495.1–7 的推导。

本节是正向 universal periodic WORD-mean theorem，并且给出了真实
有限排序 words；未将 WORD 随机性冒充 uniform ORIGINAL INPUT。
§494 的量化误差、simultaneous n/n-1 word 选择与全部 children 取得
费用还须在完整平均复杂度结论中逐项支付。主目标与次方向仍 ACTIVE。
不声称 literature novelty，不声称 worst-case 匹配已解，未 Lean。

| verifier/source | SHA-256 |
|---|---|
| scratch_root_periodic_odd_gap_annealing.py | 2b41039a2bd19a254b7a457750a124a7d9c56aae50138beec049ff3c685e15a0 |
| verify_root_periodic_odd_gap_annealing.py | 0f63adb71549edbc624192e83571cdde17db9ec2eb3eed29ba32e802f35e4250 |
| scratch-root-periodic-odd-gap-annealing-audit.json | c4cbc9237c324ae1a3e73789dc088ff631356ab1adb99d175c41f78aa4d90dd8 |
