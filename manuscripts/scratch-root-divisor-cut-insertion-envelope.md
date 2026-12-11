# §529 全部 divisor 原子共同填充高度：非互素 residue 混合的 actual-word 费用界

2026-10-16，root 独立续推528。新增为可验证的正向 actual-moves
上界：多个单独不连通的 residue 循环通过同一高度分布共同付款，
全部 divisor bottlenecks 有精确有限公式，不要求选出一个互素 gap。
未 Lean、未外部独立审阅，不主张图割/uncrossing/线性规划的首创。
原始 prefix 获取、比较 scans 与跨 divisor 的实际流转继续保留。
主 ALL-schedule 最优 matching 尚未解决，goal ACTIVE。

### 1. 共同入口与只需 q 个 Apéry 值的参数

设 S 是实际已保留的 cofinite 正加法半群，q>=2 属于 S。
w_u 是 S 在 residue u mod q 的最小非负元素，w_0=0。
挑选一个有理概率 p_u，1<=u<q，sum p_u=1；正权重 residues
与 q 的共同 gcd 必须是1。每个 w_u 都是已保留 orders 的正和，
不用真的另执行一个 w_u-pass 来获得它，但原始 retained generators
的取得费用仍在 P 中。定义

\[
 \alpha_u=\frac1{w_u}+\frac1{w_{-u}},\quad
 \kappa=\min_{\substack{d\mid q\\d>1}}
        \frac1d\sum_{d\nmid u}p_u\alpha_u,\quad
 H=\kappa^{-1},\quad
 A_1=\sum_u p_u\frac{w_u w_{-u}}{w_u+w_{-u}},\quad
 A_2=\sum_u p_u w_u w_{-u}.
 \tag{529.1}
\]

这些是同一个概率混合下的联合量，不是每个 residue 各取一个输入。
若某 divisor 分母为0，即所选支持未连接全部 residues，不输出有限界。

对 ALL N/ALL 普通 S-held 输入，有

\[
 \operatorname{Inv}(x)=W_1(x)\le N U_S(p),\qquad
 U_S(p)=\frac H6+\frac{A_1}4+\frac{A_2}{12H}
       +\frac{3(q-1)}4+\frac{(q-1)(q-2)}{12H}.
 \tag{529.2}
\]

它只需 q 个 Apéry 值、一个 residue 概率向量和 q 的全部 divisors，
不枚举 normalized rank ideal 图。全参数证明在下面各节。

### 2. 精确 cut 定理：最坏的共同瓶颈就是 divisor 子群

对非空真子集 B subset Z/qZ，令 n_u(B) 为 B 到 B^c 的 u-step
有向边条数。置 gamma_u=p_u alpha_u。
n_u(B)=n_u(B^c)，因为一个 permutation 从 B 走出去与走进来的
条数相等。每个 directed cut 是 submodular，故 F(B)=sum gamma_u
n_u(B) 是非负、对称、submodular、平移不变的 cut function。

在全部达到 minimum nontrivial cut 的集合中，选基数最小的 A，
利用补集对称可令 |A|<=q/2。A 与其任意平移若相交但不同，则
交集非空、并集不是全群；submodularity 和 minimum 性强制交集
也为 minimum cut，违反 A 的最小基数。因此 A 的不同平移不相交。
平移使0 in A 后，每个 a in A 令 A+a 与 A 在 a 相交，故 A+a=A；
有限性说明 A 是子群。

循环群的子群为 dZ/qZ，d|q、d>1，大小 q/d。
若 d|u，没有 u-边出子群；否则每个子群元素的一条 u-边都出去。
所以精确地

\[
 \min_{\varnothing\ne B\ne\mathbb Z/q\mathbb Z}F(B)
  =\min_{\substack{d\mid q\\d>1}}
       \frac qd\sum_{d\nmid u}\gamma_u
  =q\kappa.
 \tag{529.3}
\]

这里包括全部 proper subgroup atoms。单独一个非互素 step 有零割，
多个非互素 steps 的共同 gcd 为1时可令所有 divisor 割同时为正。
有限测试核对所有小 subsets，但一般结论来自上述 uncrossing 证明。

### 3. 一条真实 rank path 的共享插值测度

沿真实 x 的全局 rank clock，记 counts a_s、beta_s=s+q a_s，
X 在 q 个 beta 上均匀。随机选 s 均匀、u 按 p_u，在线段
[beta_s,beta_(s+u)] 上用均匀插值时间取得 Y；同高度的零段形成 atom。
所有选择只构造同一时刻的分析测度，没有重采样真实算法的 word。

每个 s->s+u 是 residue permutation，故 E Y=E X。由真实 S-ideal，
-w_-u<=beta_(s+u)-beta_s<=w_u。对一个 regular height v，令 B
是高度低于 v 的 residues。正穿越的每条边贡献至少
p_u/(q w_u) 的高度密度，负穿越的每条边至少 p_u/(q w_-u)。
正负穿越数均为 n_u(B)，所以总密度至少 F(B)/q>=kappa=1/H。
同一测度的每个 regular height 都被全部 residue 共同填充。

利用528的 continuum inequality，并保留离散插值误差：
各 u 的平均增量为0，平均增量平方<=w_u w_-u，平均绝对增量
<=2w_u w_-u/(w_u+w_-u)。因此

\[
 \mathbb EY=\mathbb EX,\qquad
 0\le\operatorname{Var}(X)-\operatorname{Var}(Y)\le A_2/6,\qquad
 0\le\mathbb E|v-X|-\mathbb E|v-Y|\le A_1/2,
 \quad
 \frac{\mathbb E|v-X|}{2}
  +\frac{\operatorname{Var}(X)-(v-\mathbb EX)^2}{2H}
  \le\frac H6+\frac{A_1}4+\frac{A_2}{12H}.
 \tag{529.4}
\]

取528同一个 cubic 形式、但用这里由全部 divisors 算出的 H：
Psi=(1/2-(q-2)/(2H))*M+sum c_s^3/(6qH)。
真实 smaller-endpoint fee 的 ceil 误差仍在[0,q-1]；528.4 的
精确差分不依赖 polygon 选的是什么 residue cycle，所以得到
每条真实 edge 的 f<=U_S(p)+Delta Psi。任意有限 N 的两端 beta
multisets 是连续 q 个整数的平移，Psi 两端精确0。相加即证529.2。

若只选一个与 q 互素的 u，唯一最坏 divisor 是 d=q，H=q/alpha_u。
529.2 正好恢复528的双向循环公式；现在还覆盖单独每个循环都不
连通的情况。没有把不同循环各自的 centered means 当成同一个 mean。

### 4. 权重可以有精确的全部-divisor LP 证书

最大化 kappa 是有限线性规划。对任意 divisors 上的概率 y_d，
任意 residue 概率 p 都满足

\[
 \kappa(p)\le
  \max_{1\le u<q}\alpha_u\sum_{\substack{d\mid q,\ d>1\\d\nmid u}}
                \frac{y_d}{d}.
 \tag{529.5}
\]

若某 p 的所有 divisor 约束 minimum 与某 y 的右边相等，即得 exact
最优共享 density/最小 H 的证书。它不是 U_S(p) 的精确优化，也不是
实际最坏 inversions 的 exact price，不能混淆这三个优化问题。

例如 S=<6,10,15> 的 w=(0,25,20,15,10,35)。选
p_3=9/25、p_4=16/25，其余0；这两个 residue 单独都不互素。
所有 divisors 给 kappa=3/125、H=125/3。取 y_2=1/25、y_6=24/25，
529.5 对全部 residues 的 maximum 恰为3/125，故 H 已在全部 residue
混合中最优。单独互素循环最小 H 是175/2。
真实 moves 界分别为 U_mix=116047/9000，单独互素循环最小有效
上界为38357/1680；这里没有声称 U_mix 就是真实 max W/N。

### 5. O(k) 解析构造：k 个非互素约束共同付款，收益无界

取任意 k>=2 个不同 primes p_i，q=product p_i，
h_i=q+q/p_i，S=<q,h_1,...,h_k>。每个 h_i 单独都与 q 不互素，
全部 generators 的 gcd 为1。置 D_i=1-1/p_i^2、D=sum D_i。
在 residue u_i=q/p_i 上取 p_(u_i)=D_i/D。

模 p_i 看任意非负表示，只有 h_i 不被 p_i 整除，因此
w_(u_i)=h_i、w_(-u_i)=(p_i-1)h_i 精确成立。这给

\[
 \alpha_{u_i}=\frac1{qD_i},\qquad
 \gamma_{u_i}=\frac1{qD},\qquad
 H=\frac{q^2D}{k},\qquad
 A_1=q\frac{\sum_iD_i^2}{D},\qquad
 A_2=q^2\frac{\sum_iD_i^2(p_i+1)}{D}.
 \tag{529.6}
\]

证明 H 的 all-divisor 断言：任意 d|q 对应非空 prime 子集 J，
仅 i in J 的 u_i 不能被 d 整除。该约束 kappa_d=|J|/(dqD)。
由于 (q/d)|J|>=2^(k-|J|)|J|>=k，全部 kappa_d 都不小于
k/(q^2D)，而 d=q 取等。无需枚举2^k个 divisors，更不用建 q 个
Apéry 元素；给定 primes 后529.6只有 O(k) 个 exact arithmetic 操作。
prime 检验费用另行显式计预算，不藏在这句 O(k) 中。

3/4<=D_i<1 给 H in[3q^2/4,q^2)。由 A_1<=q、
A_2/(12H)<=(max p_i+1)/9、末项<=1/9，可得全部 k 的显式正向界

\[
 \operatorname{Inv}(x)\le N U_S(p)
       \le N\left(\frac{q^2}{6}+2q+1\right),
 \qquad x\in\operatorname{Fix}(q,h_1,\ldots,h_k).
 \tag{529.7}
\]

这是真实所有输入上界，不含 k 倍的额外费用。

对照单个互素循环方法：若 u 是 mod q 的 unit，任何 S 中属于 u 的
表示必须包含每个 h_i 至少一次，否则被缺失的 p_i 整除。
w_u 和 w_-u 因而都至少为 sum h_i>=kq，故该方法必付的高度参数
H_unit=q/(1/w_u+1/w_-u)>=kq^2/2。
相应528/529单循环 upper 的数值至少 H_unit/6>=kq^2/12。
所以新的共享 upper 比任意该单循环 upper 数值改进至少
k/(2+24/q+12/q^2) 倍，随 k 无界。
这是旧 **证书方法付款** 的比较，不是实际运行费的 k 倍下界。
也不声称529.7首项已匹配；S 的真实约束可能使它更小。

### 6. 一次预算覆盖全部实际后续 word，扫描与前缀实付

对一条真实 inverted gap-chain adjacent exchange，交换 A>B 的
普通 inversion drop 是1+2*#{中间位置的值在(B,A)}，至少1。
因而任意顺序、重复、任意趟数的真实后续 word Q，都有同一历史界

\[
 W_Q(x)\le\operatorname{Inv}(x)-\operatorname{Inv}(F_Qx)
           \le N U_S(p)-\operatorname{Inv}(F_Qx),\qquad
 C_Q(x)\le N U_S(p)-\operatorname{Inv}(F_Qx)+B_Q,\quad
 \mathrm{TOTAL}_Q(x)\le2N U_S(p)+2B_Q,
 \quad B_Q=\sum_{h\in Q}(N-h).
 \tag{529.8}
\]

这里复用已注册 ordinary-inversion 的标准耗散，不声称 cubic Psi
本身能跨不同坐标免费转移。先用一个共同入口的全部-divisor 势取得
ordinary inversion reserve，再让同一个真实 Q 消耗这个 reserve；
不对后续每个新 semigroup 重新独立收费，也不遗失 output reserve。

若实际 prefix P 从任意原始 input z 取得 S，则
TOTAL_(P,Q)(z)<=TOTAL_P(z)+2N U_S(p)+2B_Q。
所有比较/扫描和原始 acquisition 继续付在这条同一历史上。
选 Q=(1) 是明确完整 sorter suffix，但 P 的 worst fee 尚需另证。
真正 gaps 必须<N；N=1用空 word，>=N的空趟删除。

按一个外部 divisor d 缩放，held dS 时单个 d-pass 仍有 W_d<=N U。
若整段未来 word 的每个 gap 都为 d 的倍数，则局部 d-chain inversion
总数也能给529.8同样的一次预算。若未来 gaps 混合 d-atoms，局部
inversion reserve 可能再生，不能免费套用这条 whole-word 推论；
跨 atom transport 仍是主目标未完成的部分。

### 7. 可复现边界

pure module scratch_root_divisor_cut_insertion_envelope.py：q 个 Apéry
值的 Dijkstra、全部 divisor cut 精确公式、任意有理权重、全边 cubic
核验、density 权重 LP dual 检验、prime-product 的解析大参数构造，
以及一次 actual-word budget。资源不足/支持不连通返回 UNKNOWN，
不带 partial move claim。没有 state-graph oracle 冒充复杂度定理。

新 verifier 独立枚举小 q 全部 subsets 检查 cut 公式，核对实际
held rank edges 的多循环 interpolation、普通 insertion histories、
原始 paid prefix、缩放 d-chains 与 prime-product 解析式。
一般证明来自529.3的uncrossing和529.4的共同分布；有限检查仅审实现。

新 verifier terminal exit0（5.4秒）：55 个 weighted cut models，
40830 个全部小 subsets、11 个 nonunit-only cut models；43 个独立
coin-DP Apéry 值；5 个完整 actual models（3 个单独全部非互素的
混合支持），10593 条全部真实 rank edges、29915 个共享密度/插值
检查；38 个528单循环精确恢复；1 个全部 residues 的 density-LP
最优证书及1个不紧 dual 的识别；46233 个小排列中的16476个 held
inputs/真实 arbitrary future-word 历程；63 条随机原始 input 的 paid
prefix/完整后续历程、9 条保持 divisor 的整段 word；5 个 prime-product
Apéry families、23 个全部显式 divisors、34 个小 unit 证书界；7 个
不建 q 数组的大参数解析 families，最大 q 为730 bits（100个primes）；
4 个 UNKNOWN 无 partial move claim，6 个非法声明拒绝。

| frozen file | sha256 |
|---|---|
| scratch_root_divisor_cut_insertion_envelope.py | 76c2e5cace2557e362947c03b26a2382ac13b730a9f7221e2aa70a8332920364 |
| verify_root_divisor_cut_insertion_envelope.py | 8b5906463b108d272dc58eaffae00c1358abacdea12791da4f230a196b9ad476 |
| scratch-root-divisor-cut-insertion-envelope-audit.json | 050749b1793dd000579fee1d33a3e154fae3d59ef4a70ae4e00335fd8d867786 |
