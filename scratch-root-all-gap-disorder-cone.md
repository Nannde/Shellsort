# §503 去周期的全 gap binary 库存、Green 势实际解码与时变权重实付

2026-10-16。Root 独立续 §502。证明每个 Green trace 分量精确等于
一个 ordinary complete pass 可消去的平方位移能量，得到对任意
长度、所有正整数 gaps 同时成立的 binary actual-orbit 库存及其
跨 divisor conservation。将动态 repricing 明确计入同一输入，
不把静态库存在每个 stage 重新发放。新增未 Lean，不作首创声明。

### 1. 不依赖任何 periodic padding 的 actual binary 库存

ordinary rank permutation x 长度 n。对每个正整数 d、threshold
tau=0,...,n，定义

\[
 J_{d,\tau}(x)=\#\{(i,j):i<j,\ d\mid(j-i),\ x_i\ge\tau>x_j\},
 \quad
 S_d(x)=\sum_{\tau=1}^{n-1}J_{d,\tau}(x),\quad
 E_d(x)=2dS_d(x).
 \tag{503.1}
\]

J 是从同一输入投影成 LOW/HIGH 后，执行 d-pass 的实际 binary
successful exchanges。S_d 是 ordinary initial d-chain inverted
pairs 的总 rank-span，每对贡献 x_i-x_j。普通 W_d 则每对只贡献1，
不能在这里把 S_d 与 W_d 混同。所有 d>=n 的量为0。

令 Q(x)=sum_i(x_i-i)²，F_d 是完整 ordinary d-sort。conceptual
d-adjacent inverted exchange A>B 将 Q 降低 2d(A-B)，完整插入
排序恰好交叉所有 initial chain inversions 一次。因此

\[
 \boxed{\quad
 E_d(x)=2d\!\sum_{\substack{i<j,\ d\mid j-i\\x_i>x_j}}(x_i-x_j)
           =Q(x)-Q(F_dx).
 \quad}
 \tag{503.2}
\]

它是实际 finite array 上的可求值 quantity，亦是末尾假想增加一个
d-pass 将消去的能量；不要求算法实际选择该额外 pass。

### 2. Green trace 身份与所有 binary thresholds 的共同单调性

给定 d，可取 M=d ceil(n/d)<n+d，追加 ordered sentinels 到M，
使所有 d-chains 长度 ell=M/d。此临时扩展只服务证明，actual
inventory不变。§500的 K_d 对任意 d|M有效，不限dyadic。

在真正完成 d-pass 后，每个 threshold 的 HIGHs 在每链为一个
后缀。该链的 rank-basis displacement 为
M1_(j>=a)-r-dj，0<=j<ell。减去链均值后，其平方和精确为
d²ell(ell²-1)/12，与 suffix起点a无关。因此 K_d^(tau,tau) 的
sorted baseline 在 d-sorted state 已经达到，所有 diagonal为0。
结合 d|d 的 exact charge conservation，得到

\[
 K_d^{\tau\tau}(x)=2MdJ_{d,\tau}(x),\qquad
 \frac1M\sum_{\tau=1}^M K_d^{\tau\tau}(x)=E_d(x).
 \tag{503.3}
\]

由 §500 的逐条目耗散，任意另一完整 gap-pass g 都有

\[
 \boxed{\quad
 J_{d,\tau}(F_gx)\le J_{d,\tau}(x),\qquad
 E_d(F_gx)\le E_d(x)
       \quad\text{对所有 }n,d,g,\tau.
 \quad}
 \tag{503.4}
\]

只需对各 d 选其临时 M，503.1–2 已证明最终 quantity 与 M 无关，
故所有 d 的不等式同时作用于同一有限 actual word，不需要一个
巨大的公共 lcm，也不隐藏扩大输入的费用。原始 word 未添加 keys。
任意 binary string 可作为一个 ordinary permutation threshold
投影，故 503.4 也直接覆盖所有 binary inputs。

这里只声称 K_d 的 **diagonal** 在 d-sorted state 为0；offdiagonal
不必为0。例如 M4、x=(0,2,1,3)已2-sorted，但 K_2^(2,4)=8。
不能把 trace inventory 解码扩大为整个 kernel 消失。

### 3. 跨 divisor 的 exact conservation，而非重新估计库存

若 d|g，所有 rank-basis mod-d charges逐个保留，§500给
Delta K_d^(tau,tau)=2Mg J_(g,tau)。代入503.3得

\[
 d[J_{d,\tau}(x)-J_{d,\tau}(F_gx)]=gJ_{g,\tau}(x),\qquad
 E_d(x)-E_d(F_gx)=2gS_g(x)=Q(x)-Q(F_gx).
 \tag{503.5}
\]

这也可从 binary d-chain 内的 g/d 步 inverted exchange直接看出：
一次 1/0 交换恰降低 g/d 个该链普通 binary inversions。
d不整除g时，只使用503.4的非负额外耗散，不宣称503.5仍有等号。

因此对任意正整数 gap集合上的非负 coefficients a_d，定义
P_a(x)=sum_d a_dE_d(x)，A_a(g)=sum_(d|g)a_d。它们满足

\[
 \boxed{\quad
 P_a(x)-P_a(F_gx)
       \ge2g A_a(g)S_g(x)\ge2g A_a(g)W_g(x),\qquad
 \sum_t2g_tA_a(g_t)S_{g_t}(x_t)\le P_a(x_0)-P_a(x_T).
 \quad}
 \tag{503.6}
\]

这覆盖所有 non-dyadic divisors与所有合法 schedules，无order、
repetition或pass-count限制。可逐threshold设置非负 coefficients，
同样对 J 库存和实际 binary crossings 做上述付款。非负coefficients
保证未明确计费的其余 gap耗散不产生负项。

### 4. §502 势的直接 actual inversion 解码

§502 dyadic weights c_d=d^alpha 的Abel coefficients是 a_1=1、
a_d=d^alpha-(d/2)^alpha（dyadic d>=2）。503.3立即给

\[
 \Phi_\alpha(x)=E_1(x)+\sum_{\substack{2\le d<n\\d\ \mathrm{dyadic}}}
           (d^\alpha-(d/2)^\alpha)E_d(x).
 \tag{503.7}
\]

所有 d>=n 项为0，所以它甚至不依赖最初选取的 dyadic padding
长度。设 D(l)=2^(v2(l))，alpha=1时化成

\[
 \boxed{\quad
 \Phi_1(x)=\frac23\sum_{\substack{i<j\\x_i>x_j}}
               (x_i-x_j)[2D(j-i)^2+1].
 \quad}
 \tag{503.8}
\]

这精确解释了 §502 absolute-rank Green式：它等于上述非负
rank-span weighted inversion库存。此前配对、核、Green形式均
仍有效；现在得到原始数组上的直接表达。不是一次性找到势就
完成复杂度：rankspan付款可能远大于successful moves，具体
schedule仍须控制实际库存随尺度消耗及每个scan。

### 5. 时变权重：exact repricing identity与正部上界

给同一实际 word 的每个状态x_t指定非负价格a_(t,d)，可依赖
当前状态作为分析权重，不改变预先固定的gaps。记P_t=P_(a_t)，
A_t(g)=sum_(d|g)a_(t,d)。从503.6逐pass望远镜，严格有

\[
 \begin{split}
 \sum_{t<T}2g_tA_t(g_t)S_{g_t}(x_t)
   &\le P_0(x_0)-P_T(x_T)
      +\sum_{t<T}\sum_d(a_{t+1,d}-a_{t,d})E_d(x_{t+1})\\
   &\le P_0(x_0)-P_T(x_T)
      +\sum_{t<T}\sum_d(a_{t+1,d}-a_{t,d})_+E_d(x_{t+1}).
 \end{split}
 \tag{503.9}
\]

新增持仓在 **pass后的真实状态** 按其实际剩余库存支付；不能
使用旧状态库存、另一个worst输入或重置均匀分布代替。若每趟
2g_tA_t(g_t)>=1，则右侧也支付全部ordinary moves。actual C<=W+B，
TOTAL<=2W+2B，B=sum(n-g)_+仍须独立计入。

503.9给下一步选time/scale weights的可核验目标：找到固定word及
权重，让initial势、所有price increases的真实剩余库存、scans
一起达到所需阶。这里只给exact付款接口，不断言这些项已经小。

### 6. 任意 n 的真正 uniform-original 平均库存

原始 X~Unif(S_n)，任何d，令P_d(n)=sum_r binom(ell_r,2)，ell_r
是实际physical d-chain长度。不同位置的随机distinct ranks有
E(A-B)_+=(n+1)/6，所以

\[
 \mathbb E E_d(X)=\frac{d(n+1)}3 P_d(n),\qquad
 P_d(n)=\frac{dq(q-1)}2+rq,\quad n=qd+r,\ 0\le r<d.
 \tag{503.10}
\]

n1或d>=n公式均给0。d|n时为n(n+1)(n-d)/6，恢复此前divisor
trace mean，并去掉power2及均匀链长限制。将503.7中的coefficients
与这些exact means相加，得到所有原始n的Phi精确mean。只是同一
INPUT law的线性期望，不声称不同d的inventories独立，也不用于
每一趟后重新均匀化。

### 7. 实现、核验与正确的费用边界

energy_fast通过实际排序每个d-chain，exact计算Qdrop；直接
pair/threshold inventory程序作为独立实现交叉核验。单个d用
O(nlog(1+n/d))比较算术操作即可求E_d。§502更快的联合dyadic
charge evaluator保持O(nlogn)。这些是分析量计算成本，不当作
Shellsort complexity已经达该阶。

verifier核6870个普通input/pass energy identities、9980个exact
binary divisor conservation、34254个all-gap全threshold单调、
992个旧Green势与去周期式相等；25个枚举全部原始INPUT的exact
mean。独立枚举binary完整排序核52212项，192个rank-kernel
diagonal与actual库存身份，120条同输入complete histories核
全部signed repricing/正部上界与moves付款，均通过。

**不能误读为unweighted库存单调。** x=(1,3,2,4,5,0)，g=3后成为
(1,3,0,4,5,2)；普通d=2逆序对数从2增至3，但其rank-span从7降至4，
所有threshold J都不增。已保存exact边界核验。此例要求下一步
继续控制 rankspan 对successful-shifts的利用率，而非把权重删掉。

本节完成了去周期、全gap、全部ordinary输入的binary实际库存与
跨divisor、时变分析价格共同付款。没有改变排序primitive，没有
给一族schedule的反例冒充主目标。主worst matching与次uniform
TOTAL NlogN仍OPEN/ACTIVE；§496平均TOTAL Nlog^(3/2)N保持，新结果
未Lean。

| verifier/source | SHA-256 |
|---|---|
| scratch_root_all_gap_disorder_cone.py | 4e97253acc4f37aa21a59312a9752c7517251fc2e18bac0a6a32030f3da93677 |
| verify_root_all_gap_disorder_cone.py | c06f5f52ffe31e5a268674d7283c7691bcddd82e991a2cc86154ba2425fa40b9 |
| scratch-root-all-gap-disorder-cone-audit.json | 3ab967777bc0005288ef4a73b7fa0b87ff94e62bc8e1c9eef6a4aaa912121543 |
