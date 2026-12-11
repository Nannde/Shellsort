# Expander--Apéry ratio-zero family：soft-footrule coercivity 的参数化反例

第 73 篇排除了 uniform maximum-displacement halvers。随后
[soft rank footrule scratch note](scratch-soft-rank-footrule-halvers.md) 改用

$$\mathcal F(x) = \sum_{v=0}^{N-1}|\mathrm{pos}_x(v)-v|$$

作为 $$L^1$$ 状态量，并把 soft route 的决定性问题收缩为：是否存在绝对常数
$$c_0>0$$，使所有 gcd-one prefix gap sets $$P$$ 都满足

$$\mathcal F_N^*(P) \ge c_0W_N(P;1).$$

本篇达到第 74 篇的参数化反例门槛。对无穷多个 prime multiplicities $$m$$，我们
构造一个含 $$O(\log m)$$ 个、全部位于 $$[m,2m)$$ 的 gcd-one prefix $$P_m$$，并在
明确 cutoff $$N_m=2c(S_m)$$ 上证明

$$\boxed{ \frac{\mathcal F_{N_m}^*(P_m)}{W_{N_m}(P_m;1)} = O\!\left(\frac{\log\log m}{\log m}\right) \longrightarrow0. }$$

所以不存在上述 universal constant $$c_0$$。有限 $$N\le12$$ 中约 $$0.73$$ 的最小
exact ratio 是真实有限现象，但不能外推为 coercivity theorem。

构造的机制是一个有限截断下完全严格的 expander--Apéry 对偶：

- residue Cayley expansion 强迫每个 position-poset order ideal 的 chain-height
  profile 只有 $$O(m)$$ 的 $$L^1$$ 波动，因而所有 fixed permutations 都满足
  $$\mathcal F=O(Nm)$$；
- 同一个 Cayley graph 的平均 word distance 至少为
  $$\Omega(\log m/\log\log m)$$，这强迫 Apéry genus 为
  $$\Omega(m\log m/\log\log m)$$，因而 deep cutoff 中的 weighted hole mass 为
  $$\Omega(Nm\log m/\log\log m)$$。

本篇否定的是“footrule 与 weighted hole mass 绝对常数等价”。它没有构造完整的
worst-case $$O(N\log N)$$ Shellsort schedule：单个 prefix 在同一尺度使用
$$O(\log m)$$ 个 gaps，而不是每层常数个 gaps；各尺度之间能否兼容、总 pass 数能否
保持 $$O(\log N)$$，仍需另证。

## 1. Fixed-image footrule 与 weighted holes

令 $$P\subseteq\{1,\ldots,N-1\}$$ 是 prefix gap set，$$T_P$$ 是把这些 gaps
各执行一次的任意 composite。Preservation 与 retraction theorem 给出

$$\mathrm{Im}(T_P) = \mathrm{Fix}(P).$$

定义

$$\mathcal F_N^*(P) = \max_{x\in\mathrm{Fix}(P)}\mathcal F(x).$$

令 $$C_N(P)$$ 为截断正加法闭包，并定义

$$W_N(P;1) = \sum_{\substack{1\le d<N\d\notin C_N(P)}}(N-d).$$

它正好是 prefix position poset 中 unordered incomparable pairs 的总数：对
$$i<j$$，二者可比当且仅当 $$j-i\in C_N(P)$$。既有一般上界为

$$\mathcal F_N^*(P) \le 2W_N(P;1).$$

本篇构造说明不存在反向的绝对常数下界。

## 2. 一个显式 small-bias residue set

固定充分大的奇 prime $$m$$，令

$$d_m=\lceil16\log m\rceil.$$

在

$$\{1,2,\ldots,(m-1)/2\}$$

的所有 $$d_m$$-element subsets 中，取 lexicographically first 的 $$B_m$$，使

$$\boxed{ \min_{1\le r<m} \frac1{d_m} \sum_{a\in B_m} \sin^2\!\left(\frac{\pi ra}{m}\right) \ge \frac14. } \qquad\text{(2.1)}$$

这个定义是有限、确定且输入无关的。下面先证明这种 subset 对全部充分大 $$m$$
确实存在。

### Lemma 2.1（existence）

对全部充分大的奇 primes $$m$$，满足 (2.1) 的 $$B_m$$ 存在。

### Proof

从 half residue system 中 uniformly without replacement 选择 $$d_m$$ 个元素。对固定
$$r\ne0\pmod m$$，由于 $$\sin^2(\pi r a/m)$$ 在 $$a$$ 与 $$m-a$$ 上相同，half
system 上的平均值等于全部 nonzero residues 上的平均值：

$$\frac1{m-1} \sum_{a=1}^{m-1} \sin^2\!\left(\frac{\pi ra}{m}\right) = \frac{m}{2(m-1)} \ge \frac12.$$

Without-replacement Hoeffding inequality 因而给出

$$\Pr\left[ \frac1{d_m}\sum_{a\in B_m} \sin^2\!\left(\frac{\pi ra}{m}\right)<\frac14 \right] \le \exp(-d_m/8).$$

对 $$m-1$$ 个 nonzero frequencies 作 union bound：

$$(m-1)e^{-d_m/8} \le m^{-1}<1.$$

所以至少一个 subset 同时满足全部 inequalities，lexicographically first choice
因此有定义。 $$\square$$

## 3. Prefix 与 residue Cayley graph

定义 gap set

$$\boxed{ P_m = \{m\} \cup \{m+a:a\in B_m\} \cup \{2m-a:a\in B_m\}. } \qquad\text{(3.1)}$$

这些 gaps 两两不同，并满足

$$m\le p<2m, \qquad |P_m|=1+2d_m=O(\log m).$$

由于 $$m$$ 是 prime 且 $$B_m\ne\varnothing$$，$$\gcd(P_m)=1$$。令

$$S_m=\langle P_m\rangle$$

为 numerical semigroup。它的 multiplicity 恰为 $$m$$。记 genus 与 conductor
分别为 $$G_m$$ 和 $$c_m$$。

同时在 $$\mathbb Z/m\mathbb Z$$ 上考虑 undirected Cayley graph

$$\Gamma_m = \mathrm{Cay} \bigl(\mathbb Z/m\mathbb Z,\ \{\pm a:a\in B_m\}\bigr).$$

其 degree 为 $$2d_m$$。式 (2.1) 是这个 graph 的 normalized Fourier spectral
gap 下界；本篇只使用下一节写出的精确 Poincaré 形式。

## 4. Order-ideal residue heights 是 uniformly Lipschitz

把 positions 写成

$$n=r+qm, \qquad 0\le r<m.$$

由于 $$m\in P_m$$，任意 prefix position-poset order ideal $$I$$ 在每个 residue
chain 上都是 initial segment。令

$$\ell_r = \mathrm{card}\{q:r+qm\in I\}.$$

### Lemma 4.1（generator Lipschitz bound）

对每个 $$a\in B_m$$ 与每个 residue $$r$$，都有

$$\boxed{ |\ell_{r+a}-\ell_r|\le2, } \qquad\text{(4.1)}$$

其中 residue subscript 取模 $$m$$。这个结论对任意 finite cutoff $$N$$ 成立。

### Proof

令 $$s=r+a\pmod m$$。Gap $$m+a$$ 把 residue $$r$$ 的 level $$q$$ 连到 residue
$$s$$ 的 level

$$q+1+\mathbf1_{r+a\ge m}.$$

目标位置若属于 order ideal，则所有仍在 finite position set 内的 predecessor 都
属于 ideal。因此

$$\ell_s \le \ell_r+1+\mathbf1_{r+a\ge m} \le \ell_r+2.$$

反向 generator $$2m-a$$ 从 residue $$s$$ 回到 residue $$r$$，其 level increment
为

$$2-\mathbf1_{r+a\ge m}\in\{1,2\}.$$

同理得到 $$\ell_r\le\ell_s+2$$。两式合并即为 (4.1)。当某条 chain 在 bottom 或
top boundary 被截断时，所需 inequality 要么仍由存在的 predecessor 给出，要么因
$$\ell\le2$$ 自动成立，所以没有 cyclic-cutoff 假设。 $$\square$$

## 5. Spectral expansion 压低全部 fixed-output footrule

### Lemma 5.1（height Poincaré bound）

每个 prefix position-poset order ideal 的 height vector 都满足

$$\sum_{r=0}^{m-1}|\ell_r-\bar\ell| \le 2m, \qquad \bar\ell=\frac1m\sum_r\ell_r. \qquad\text{(5.1)}$$

### Proof

对任意 real vector $$z=(z_r)$$，discrete Fourier expansion 与 (2.1) 给出

$$\frac1{d_m} \sum_{a\in B_m}\sum_{r=0}^{m-1} (z_{r+a}-z_r)^2 \ge 4\cdot\frac14 \sum_{r=0}^{m-1}(z_r-\bar z)^2. \qquad\text{(5.2)}$$

取 $$z_r=\ell_r$$。由 (4.1)，(5.2) 左侧至多 $$4m$$，故

$$\sum_r(\ell_r-\bar\ell)^2 \le 4m.$$

Cauchy--Schwarz 给出 (5.1)。 $$\square$$

### Theorem 5.2（uniform soft-image upper bound）

对任意 cutoff $$N$$ 和任意 $$x\in\mathrm{Fix}(P_m)$$，

$$\boxed{ \mathcal F(x) \le 3m(N-1) < 3Nm. } \qquad\text{(5.3)}$$

因此

$$\mathcal F_N^*(P_m)<3Nm.$$

### Proof

对 threshold $$0\le t<N-1$$，令

$$I_t(x) = \{i:x_i\le t\}.$$

因为 $$x$$ 是 position poset 的 linear extension，$$I_t(x)$$ 是含 $$t+1$$ 个
positions 的 order ideal。令 $$\ell_r(t)$$ 为其 residue heights。

自然 prefix

$$J_t=\{0,1,\ldots,t\}$$

在 residue chains 上的 counts 记为 $$u_r(t)$$。两组 counts 总和都为 $$t+1$$，且
每个 $$u_r(t)$$ 与共同均值

$$\bar\ell(t)=\frac{t+1}{m}$$

相差小于 $$1$$。Threshold dirtiness 因而满足

$$\begin{aligned} E_t(x) &= |I_t(x)\setminus J_t|\\ &= \frac12\sum_r|\ell_r(t)-u_r(t)|\\ &\le \frac12 \left( \sum_r|\ell_r(t)-\bar\ell(t)| + \sum_r|u_r(t)-\bar\ell(t)| \right)\\ &< \frac32m. \end{aligned}$$

使用 footrule integral identity

$$\mathcal F(x) = 2\sum_{t=0}^{N-2}E_t(x)$$

即得 (5.3)。 $$\square$$

## 6. Apéry genus 记录 growing average word distance

令 $$\mathrm{dist}_m(0,r)$$ 是 $$\Gamma_m$$ 中从 $$0$$ 到 $$r$$ 的 graph
distance。写 Apéry set

$$\mathrm{Ap}(S_m;m) = \{w_0,\ldots,w_{m-1}\}, \qquad w_r=r+k_r m.$$

则

$$G_m = \sum_{r=1}^{m-1}k_r.$$

### Lemma 6.1（word-distance lower bound）

对每个 residue $$r$$，

$$k_r \ge \mathrm{dist}_m(0,r). \qquad\text{(6.1)}$$

### Proof

对 $$r\ne0$$，Apéry minimum $$w_r$$ 的最短 generator representation 不使用
$$m$$，否则减去一个 $$m$$ 会得到同 residue 的更小 semigroup element。设它使用
$$L$$ 个其余 generators。每个这样的 generator 至少为 $$m$$，所以

$$w_r\ge Lm.$$

另一方面，把 $$m+a$$ 与 $$2m-a$$ 分别投影为 $$+a$$ 与 $$-a$$，这个
representation 给出 $$\Gamma_m$$ 中长度 $$L$$ 的 residue walk，故
$$L\ge\mathrm{dist}_m(0,r)$$。由 $$w_r=r+k_r m$$ 且 $$0<r<m$$，整数性给出
$$k_r\ge L$$，从而得到 (6.1)。$$r=0$$ 时两侧均为零。 $$\square$$

### Lemma 6.2（average distance diverges）

令

$$R_m = \left\lfloor \frac{\log(m/2)}{\log(2d_m+1)} \right\rfloor. \qquad\text{(6.2)}$$

则

$$\boxed{ G_m \ge \frac m2R_m, \qquad R_m = \Omega\!\left(\frac{\log m}{\log\log m}\right). } \qquad\text{(6.3)}$$

### Proof

Degree $$2d_m$$ graph 中，距 $$0$$ 至多 $$R_m$$ 的 vertices 数不超过长度至多
$$R_m$$ 的 words 数：

$$1+(2d_m)+\cdots+(2d_m)^{R_m} \le (2d_m+1)^{R_m} \le \frac m2.$$

所以至少 $$m/2$$ 个 residues 的 distance 大于 $$R_m$$。结合 (6.1) 并略去只会
加强结论的一个单位，得到 (6.3)。又因 $$d_m=\Theta(\log m)$$，式 (6.2) 的
渐近下界成立。 $$\square$$

## 7. Deep cutoff 给出 ratio-zero family

取

$$\boxed{ N_m=2c_m. } \qquad\text{(7.1)}$$

对充分大 $$m$$，全部 gaps in $$P_m$$ 都严格小于 $$N_m$$。事实上 numerical
semigroup 的全部 $$G_m$$ 个 holes 都位于 $$\{1,\ldots,c_m-1\}$$，所以
$$c_m\ge G_m+1$$；由 (6.3)，最终有 $$N_m>2m$$。

在 cutoff $$N_m$$ 中已经包含全部 semigroup holes，而且每个 hole
$$h<c_m=N_m/2$$。
因此

$$\boxed{ W_{N_m}(P_m;1) = \sum_{h\notin S_m}(N_m-h) \ge \frac{N_mG_m}{2}. } \qquad\text{(7.2)}$$

结合 Theorem 5.2、(6.3) 与 (7.2)：

$$\begin{aligned} \frac{\mathcal F_{N_m}^*(P_m)}{W_{N_m}(P_m;1)} &< \frac{3N_m m}{N_mG_m/2}\\ &= \frac{6m}{G_m}\\ &\le \frac{12}{R_m}\\ &= O\!\left(\frac{\log\log m}{\log m}\right) \longrightarrow0. \end{aligned} \qquad\text{(7.3)}$$

这证明了所需的参数化 soft escape。

## 8. 主结论与 coercivity 猜想的否定

### Theorem 8.1（expander--Apéry ratio-zero theorem）

存在一列明确的 gcd-one prefix gap sets $$P_m$$ 与 cutoffs $$N_m\to\infty$$，满足：

1. $$|P_m|=O(\log m)$$；
2. 每个 $$p\in P_m$$ 都满足 $$m\le p<2m<N_m$$；
3. $$\mathcal F_{N_m}^*(P_m)<3N_m m$$；
4. $$W_{N_m}(P_m;1)=\Omega(N_m m\log m/\log\log m)$$；
5. 因而
   $$\frac{\mathcal F_{N_m}^*(P_m)}{W_{N_m}(P_m;1)}\to0.$$

特别地，不存在绝对常数 $$c_0>0$$ 使全部 gcd-one prefixes 与全部 cutoffs 满足

$$\mathcal F_N^*(P) \ge c_0W_N(P;1).$$

## 9. 与 Apéry-height candidate 的关系

工具中的第一个显式 candidate 按

$$(q-k_r,\ n)$$

排序 positions。这里补出其合法性接口。若

$$i=r+qm, \qquad j=s+um, \qquad j-i\in S_m,$$

令

$$a\equiv s-r\pmod m, \quad 0\le a<m, \quad \varepsilon=\mathbf1_{s<r}.$$

则

$$j-i = a+(u-q-\varepsilon)m\in S_m$$

强迫

$$u-q-\varepsilon\ge k_a.$$

另一方面，$$w_r+w_a\in S_m$$ 与 Apéry minimality 给出 Kunz inequality

$$k_s \le k_r+k_a+\varepsilon.$$

所以

$$u-k_s \ge q-k_r.$$

若严格大于，height key 正确；若相等，则 $$j>i$$ 由第二 coordinate 打破 tie。
因此这个 ordering 对任意 gcd-one numerical-semigroup prefix 都是 position poset
的 linear extension。

但它只是一个 single scalar height orientation，不是 $$\mathcal F_N^*$$ 的一般
公式。

既定 $$N\le12$$ closure scan 已显示二者必须区分。最弱 candidate case 为

$$N=12, \qquad P=(6,8,9,10,11),$$

其中

$$W=50, \qquad \mathcal F(x^{\mathrm Ap})=22, \qquad \mathcal F^*=40.$$

所以 candidate/W 已降到 $$11/25$$，但 exact optimum/W 仍为 $$4/5$$。本篇的
ratio-zero theorem 不依赖这个 candidate，也没有把 candidate 的下降误当成 exact
下降；它直接对全部 order ideals 使用 spectral Poincaré upper bound。

反射--补值 dual 保持 candidate 的总 footrule，不能自行修复这个差距。真正的新
机制是同时约束所有合法 residue-height profiles，而不是再挑一个 opposite
orientation。

## 10. 对 soft-footrule route 的准确含义

本篇推翻了以下预期链条：

$$\mathcal F_N^*(P) \asymp W_N(P;1) \quad\Longrightarrow\quad \text{weighted-hole coercivity 自动关闭 soft route}.$$

因此第 67 篇的 weighted lower bounds 与第 73 篇的 sparse-tail obstruction不能仅靠
一个 universal footrule/weighted-hole constant 重新接起来。

同时，本篇没有证明：

- $$P_m$$ 本身给出完整 sorting schedule；
- 把多个 $$P_m$$ 嵌套后仍保持每层 soft bound；
- 可以把每尺度 $$O(\log m)$$ 个 gaps 压成 constant width；
- 最终总 gaps 或 comparisons 为 $$O(\log N)$$、$$O(N\log N)$$；
- 任意 spectral expander prefix 都有同样精确常数。

它严格交付的是此前设定的结果 B：一个由明确 Apéry/Kunz geometry 解释的
parameterized ratio-zero family。这些 prefixes 因而成为 soft construction 的第一批
有正面结构理由的候选，而不是因“尚无 lower bound”被动入选。

## 11. 经典输入与主张边界

本篇使用的以下 ingredients 都是标准工具：

- sampling without replacement 的 Hoeffding concentration；
- finite cyclic Cayley graph 的 character diagonalization 与 Poincaré inequality；
- numerical semigroup 的 Apéry set、Kunz coordinates、genus identity 和 conductor；
- bounded-degree graph 的 word-ball counting；
- Spearman footrule 的 threshold integral identity。

项目内新增的是把这些接口接到 Shellsort prefix common image：generator pairs
$$m+a,2m-a$$ 同时给出 order-ideal height Lipschitz bound，而同一 residue graph
又通过 Apéry minima 给出 genus lower bound。本文没有做足以支持“文献首次”的独立
系统检索，因此只主张上述对象级组合与参数化反例，不主张 small-bias、Poincaré 或
Apéry 理论本身新。

## 12. 计算回归与复现边界

Apéry finite diagnostics 继续由
[shell_sort_arithmetic_halver_search.py](../../tools/shell_sort_arithmetic_halver_search.py)
提供：

    python -B tools\shell_sort_arithmetic_halver_search.py --soft-closure-scan-max-n 12

它计算 multiplicity、Apéry set、Kunz coordinates、height candidate、exact
position-poset optimum 和 residue-wise weighted hole mass。Finite scan 只用于验证
definitions 与发现 single-candidate failure；Theorem 8.1 的 asymptotic proof 不依赖
该扫描，也没有扩大原定 $$N\le12$$ box。

工具 SHA-256：

    C7AA9C1BA7CB9067D07AAA8ADF3F20460188CC1EAFCFCC279844018AE40F9DFE

## 13. 路线决定

原二分已经得到明确答案：

$$\boxed{ \text{universal Apéry-footrule coercivity 为假；存在 expander--Apéry ratio-zero family。} }$$

当时唯一合理的后续问题是这些 ratio-zero prefixes 能否组成递减、multiscale、
总长 $$O(\log N)$$ 的 flag。
[第 75 篇](75-local-band-necessity-for-soft-footrule-scales.md)
随后证明 local-band necessity：每个成功 soft scale 都必须在自己的 constant-factor
band 中支付 $$\Omega(\log H)$$ 个 gaps，故 geometric cumulative flags 总计需要
$$\Omega(\log^2N)$$ passes。因而这条 multiscale 压缩逃逸现已关闭。

不能把 single-scale ratio collapse 直接写成 Shellsort $$O(N\log N)$$
construction，也不再通过 finite beam search、small-bias 常数优化或新的
$$L^p$$ potentials 继续该路线。
