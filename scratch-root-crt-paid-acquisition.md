# §531 CRT 取得前缀的同源付款：精确单链上界、全部趟共同来源与完整 word 的匹配首项

2026-10-16，root 独立续推530。正向结果回到真实 acquisition：对
P=(q,h_1,...,h_k)，建立比独立 unrestricted chain caps 更小的有限
上界，并构造一个原始普通排列，使 P 的每一趟在同一历史中同时
接近该上界。接 final1 后，moves/comparisons/TOTAL 有明确匹配
二次首项。范围是这个 fixed word family，不是所有合法 schedules
的最优 matching；不以此替代主 goal。新增未 Lean/外部独立审阅，
不主张 sorted-chain poset/凸最大化等标准工具的优先权。

### 1. 一条 m-sorted 链的精确最大逆序数

长度 L=m a+b，0<=b<m，m>=1。对于全部 m-sorted 普通输入，
其最大 inversion 数恰为

\[
 F_m(L)=\binom m2\binom{a+1}{2}+\binom b2(a+1).
 \tag{531.1}
\]

证明同时给全部 residue pairs 的共同 attainer。取 r<s 两个
m-residue chains，长度 A>=B 且 A=B 或 B+1。按物理位置交替为
A_0,B_0,A_1,B_1,...。令 z_i 是按 numeric ascending merge 读到
A_i 前的 B-key 个数，则0<=z_0<=...<=z_(A-1)<=B，cross inversions
恰为 sum_i|z_i-i|。这个凸函数在 order polytope 的 maximum 可取
vertex z=(0,...,0,B,...,B)。若0段长度t，费用为
t(t-1)+(A-t)B-A(A-1)/2，是 t 的凸二次，maximum 在 t=0或A。
两种长度关系都给 B(B+1)/2。

让较早物理 residue chain 的所有 keys 都比后面 chain 大，所有
pairs 同时取 maximum。于是 max=sum_(s=1)^(m-1) s*binom(n_s+1,2)，
n_s=a+1[s<b]，求和即531.1。不是逐 pair 换输入。

### 2. 已保留 q-order 使每个取得 pass 自带 m_i-order

沿530的两两互素 radices m_i，q=product m_i、h_i=q+q/m_i。
先执行 q，随后 h_i 任意固定次序各一次。每一完整 pass 保留 q。
由于 m_i h_i=(m_i+1)q，进入 h_i-pass 时，其每条真实 h_i-chain
已经 m_i-sorted。这不要求先取得 cofinite 全局 class。

对 N=hL+t，定义 U_m(N,h)=tF_m(L+1)+(h-t)F_m(L)。
它是全部不等长实际 h-chains 的合法 fee 上界。记 q-pass 的
unrestricted chain cap 为 C_q(N)。于是

\[
 W_P(x)\le\mathcal A(N):=C_q(N)+\sum_i U_{m_i}(N,h_i),
 \quad
 C_q(N)=t_q\binom{L_q+1}{2}+(q-t_q)\binom{L_q}{2},
 \quad N=qL_q+t_q.
 \tag{531.2}
\]

F_m(L)<=binom(L,2)，所以这总不差于530的 acquisition upper。
它按同一真实 prefix 的已持 q-order 取界，没有省略取得费。
下面证明这些阶段界不仅能安全相加，还有同一 input 的联合 lower。

### 3. 一个原始输入同时为全部取得趟付费

令 c_i(r) 为530的 CRT coordinates，先构造 q-sorted 目标 y：
将全部有位置的 q-residues r 按 (c_k(r),...,c_1(r)) lexicographic
递增排序。按此顺序给每条 q-chain 分配连续 numeric rank block，
链内按物理位置递增。各链长度可不同，也允许 q>N。
将 y 的每条 q-chain 倒置，得到原始普通输入 X_N。
第一趟 q 的费用恰 C_q(N)，输出精确 y。

在第 j 个 h_j 前，所有此前 gaps 都被
d_(j-1)=q/product_(i<j)m_i 整除，所以 keys 没有离开真实旧 atoms。
这些 atoms 固定全部未处理坐标 c_j,...,c_k；由 lex rank blocks，
固定 c_(j+1),...,c_k 时，c_j 较小的 atom 的全部 keys 都较小。
已处理坐标的内部变动不影响这个完整的 numeric block 分离。

沿一条 h_j-chain，c_j 每步恰增加1 mod m_j，全部其它 physical
CRT coordinates 不变。相同 c_j 的每 m_j 步距离为
m_j h_j=(m_j+1)q，已持 q-order 保证其 keys 递增。因此该 pass 的
真实 fee **精确等于**周期 block word 的普通逆序数，独立于以前
passes 在已处理 atoms 内的细节；所有 group blocks 仍属于同一个
当前 numeric input。

这个周期 word 的 phase 为 c、长度 L=m a+b。令
u=min(b,m-c)、v=b-u，S_b=u(2c+u-1)/2+v(v-1)/2。闭式 fee 为

\[
 J_m(c,L)=\binom a2\binom m2+a c(m-c)
       +a[b(m-1)-S_b]+uv.
 \tag{531.3}
\]

各项分别数不同完整周期、同周期 wrap、完整周期与尾部、尾部 wrap。
对 h_j 的每个真实 root r，用 phase=c_j(r)、实际链长代入求和，
即 X_N 的该趟精确 moves。模块 O(kN) 算这一预测，并用独立普通
insertion 重放核验；不求 suffix optimizer，不展开 q>N 时的空链。

### 4. 跨趟相容性误差至多线性，不再独立最大化

周期 block word 的每个 m-residue chain 的 keys 自成 numeric rank
block。对任意两条交替链，它取上述凸函数的某个 endpoint。
若长度相差1，两个 endpoint 相同；若等长 B，两个 endpoint 仅差 B。
故在长度 L 的任意 phase word 上

\[
 0\le F_m(L)-J_m(c,L)\le\frac{(m-1)L}{2},\qquad
 \mathcal A(N)-\frac N2\sum_i(m_i-1)
    \le W_P(X_N)\le\max_xW_P(x)\le\mathcal A(N).
 \tag{531.4}
\]

证明差界可用 sum_(r<s)min(n_r,n_s)<= (m-1)sum n_r/2。
第一趟在 X_N 精确达到，后续每趟的差加总只需各链长度之和 N。
这是一组共同原始 keys 与完整 chronological word 的 lower，
并未将各阶段的 attaining inputs 拼接为一个假想 input。

改变 radix 执行次序时，按新的次序重新安排上述 lex blocks。
这对 worst-case 合法：word 先固定，之后 adversary 选输入。
不会要求算法观察输入再改 word。

### 5. 完整 sorter 的 finite 两侧界与匹配首项

令 U 是530的 rational actual-insertion density upper，可进一步
用 min(NU,binom(N,2)) 控制最后1-pass。设
L_A=max(0,Acal-N sum(m_i-1)/2)，B 为完整合法 word(P,1)的真实
scan sum sum(N-gap)。则

\[
 L_A\le\max_x W_{P,1}(x)\le\mathcal A(N)+NU,\qquad
 L_A\le\max_x C_{P,1}(x)\le\mathcal A(N)+NU+B,\qquad
 2L_A+B\le\max_x\mathrm{TOTAL}_{P,1}(x)
      \le2\mathcal A(N)+2NU+2B.
 \tag{531.5}
\]

lower 使用同一个 X_N；其 final1 fee 非负，比较数至少 moves，
scans B 是所有输入共同的确定费用。upper 在真实 P 输出取得 S 后
用530，P 的比较/扫描完整保留。

定义

\[
 a_{\mathbf m}=\frac1{2q}
       +\frac1{4q}\sum_i\frac{m_i-1}{m_i+1},\qquad
 D_{\mathbf m}=1+\sum_i(2m_i+1),\qquad
 |\mathcal A(N)-a_{\mathbf m}N^2|\le ND_{\mathbf m}.
 \tag{531.6}
\]

一个充分的 elementary 估计是
|F_m(L)-(m-1)L^2/(4m)|<=2mL。
L<m 时直接用 F=binom(L,2)；L>=m 时每条 residue 链长与 L/m 差
至多1，使用531.1的 pair 表达逐项估计即可。
不等长 h-chains 又有 sum lengths^2=N^2/h+delta、0<=delta<=N；
C_q(N) 与 N^2/(2q) 差至多 N/2，合并得到531.6。

因此对每组固定 radices，N->infty 时这个具体 **完整 fixed sorter**
的 worst costs 满足

\[
 \max_x W_{P,1}(x)=a_{\mathbf m}N^2+O_{\mathbf m}(N),\quad
 \max_x C_{P,1}(x)=a_{\mathbf m}N^2+O_{\mathbf m}(N),\quad
 \max_x\mathrm{TOTAL}_{P,1}(x)=2a_{\mathbf m}N^2+O_{\mathbf m}(N).
 \tag{531.7}
\]

系数与 radix 执行次序无关；finite fees 和來源仍可随次序改变。
radices 随 N 增长时，必须用531.2/531.4/531.5等全部 finite bounds，
不能把 O_(m)N 的常数免费统一。这里不声称 a_m 的族内优化等于
Shellsort 的全 schedule optimum，也未给任意 schedule 的 quadratic lower。

### 6. 合法性、资源与下一接口

N=1取空 word；所有>=N gaps直接删除。重复已执行的 gap 在完整
checkpoints 真0moves，但仍付比较/scans；固定有限重复不改531.7
的二次首项。本文的主 word 没有借重复或省略 scans 改变模型。

scalar bounds只需 O(k) exact arithmetic；扩展 X_N 只遍历 min(q,N)
个有位置的 residues，按 radix tuple 排序，赋 N 个 distinct ranks。
构造预算超限返回 UNKNOWN 无 partial input。该 witness construction
是证明用 adversarial input，不是 Shellsort 的免费运行步骤。

本节把530此前单独付 chain cap 的取得费改为利用 q-order 的更强
upper，并完成其跨全部趟的同源匹配，给完整 word 的真实双边界。
主问题仍需允许非传统 schedules，在跨scale固定word上进一步压低
取得费与尾部预算；不能把这一个 family 的匹配提升为全算法下界。

### 7. 可复现文件

pure module scratch_root_crt_paid_acquisition.py：精确 F_m、链长求和、
周期 block fee、O(k)完整word bounds 与一个同源原始输入。
新 verifier 用普通 insertion 与独立全排列/逆序计数核验，既检查
conditional per-stage upper，也逐趟检查同一 original 的 exact fees。
全部参数证明是531.1--531.4的凸极值和 CRT 剩余 atom 不变性，
不是从小值表外推。

新 verifier terminal exit0（14.2秒）：13494 个独立 two-chain merge
words、15 个 exact pair extrema；46233 个普通小排列中的136329个
m-sorted entries、44 个完整极值表；1863 个同源 residue block
attainers；3094 个 exact cyclic block words、2500 个 uniform finite
quadratic error cases；138699 条完全付费的全排列 complete-word
histories。128 个普通原始共同来源（124 个 nonmultiple N），
288 个同历史逐趟 exact acquisition fees，33408 个尚未合并 atom 的
key membership checks；74 条 paid redundant-repeat histories；
4-radix 全部24种次序的共同来源对照；4个 huge scalar ALL-N bounds，
最大q730bits、N到2^1000；1个同大q的N100来源无需q数组；
2个UNKNOWN无partialwitness、5个非法声明拒绝。

| frozen file | sha256 |
|---|---|
| scratch_root_crt_paid_acquisition.py | 1f5469252beef02e42507697bfd55836a806a15c5e8554fc543c261230aacec6 |
| verify_root_crt_paid_acquisition.py | 9318f0920ab23b9857c4541bcc43342765b2ee12a00110ec2232565c9e48adaa |
| scratch-root-crt-paid-acquisition-audit.json | d5531e0eb3ef6b9cdd4e4b1820ea4e5fa936b799fea9a811432f69f0282d3430 |
