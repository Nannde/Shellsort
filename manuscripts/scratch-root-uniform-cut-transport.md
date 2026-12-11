# §489 真uniform INPUT的切口rank transport精确均值与共享几何分块预算

2026-10-16。Root独立续§488。给uniform Fix(k) law下真实初始Cross的
解析期望，将任意word的时间测度误差接到同一个输入law。order statistics
与均匀subset计数是经典工具，无首创声明；新增是与actual whole-word
transport/records联合使用的有限公式。未Lean，未给全局渐近复杂度改进。

### 1. 分布与精确切口公式

令U_(k,N)为所有ordinary k-sorted N-key permutations的均匀law，
N>=1、k>=1。物理chain r=0,...,min(k,N)-1的长度为ell_r；物理prefix
[0,c)在该chain包含a_r个位置。记一个cut的全部真实cross inversions为

\[
 X_c(x)=\#\{0\le i<c\le j<N:\ x_i>x_j\},\qquad
 \ell_r=\#\{i<N:i\equiv r\pmod k\},\quad
 a_r=\#\{i<c:i\equiv r\pmod k\}.
 \tag{489.1}
\]

则对任意N,k,c（含c=0,N），精确有

\[
 \boxed{\quad
 \mathbb E_{U_{k,N}}X_c
 =\frac{N+1}{2}\sum_r\frac{a_r(a_r+1)}{\ell_r+1}
       -\frac{c(c+1)}2.
 \quad}
 \tag{489.2}
\]

证明：对任意排列，不论chain约束，都有
`X_c=sum_(i<c) x_i-c(c-1)/2`。对左侧keys按rank递增读，其rank减去
同侧较小key个数，恰是右侧较小key个数，所以逐key求和得到恒等式。
uniform Fix(k)由均匀rank allocation到chain sets唯一确定，每条chain
set的边缘law是全部ell_r-subsets的均匀law。

对ell-subset的第j个order statistic（j从1起、keys从0起），其期望为
`j(N+1)/(ell+1)-1`。初始/中间/末尾的ell+1个unused-key gaps在均匀
subset计数下可交换，每个期望为(N-ell)/(ell+1)，即得该式。对每条
chain的前a_r个order statistics求和再减c(c-1)/2，得到489.2。
这个推导不要求各chains独立。

### 2. 等长chains的闭式及任意N的简单上界

若N=kL，写c=kA+b，0<=b<k，则各a_r只为A或A+1；由489.2整理得

\[
 \mathbb E X_c=
 \frac{(k-1)c(N-c)+(N+1)b(k-b)}{2(N+k)}.
 \tag{489.3}
\]

对任意N，无需padding，统一有

\[
 0\le\mathbb E X_c\le(k-1)\min(c,N-c).
 \tag{489.4}
\]

证明：ell_r>=floor(N/k)（仅非空chain，空chain的a=0），所以
`(N+1)/(ell_r+1)<=k`。写c=kA+b并补空chain的零项，使用
`sum_r a_r(a_r+1)=c^2/k+c+b(k-b)/k`，得到
`E X_c <= ((k-1)c+b(k-b))/2 <= (k-1)c`。
最后一步用b<=c、b(k-b)<=(k-1)c。对位置反向且rank补数的bijection，
uniform Fix(k) law不变，X_c的law变成X_(N-c)，再得另一端上界。
k=1的退化排序law和k>=N的vacuous约束均包含。

### 3. 一份输入预算同时支付任意suffix的全部时间误差

取任意physical连续partition P，令其cuts为c_1,...,c_(s-1)。对同一
input x，X_P（每个跨block inverse pair只计一次）不超过sum_j X_(c_j)。
令

\[
 B_{\mathcal P}(N,k):=\sum_j\left(
 \frac{N+1}{2}\sum_r\frac{a_r(c_j)(a_r(c_j)+1)}{\ell_r+1}
       -\frac{c_j(c_j+1)}2\right).
 \tag{489.5}
\]

则E X_P<=B_P。结合488.6，对任意预先固定finite word w，得到

\[
 \begin{split}
 \mathbb E\sum_t\left|W_t(x)-\sum_bW_t(x_b)\right|&\le B_{\mathcal P},\\
 \mathbb E\sum_t\left|E_t(x)-\sum_bE_t(x_b)\right|&\le2B_{\mathcal P},\\
 \mathbb E\sum_t\left|C_t(x)-\sum_bC_t(x_b)-B_t(x_b)\right|&\le B_{\mathcal P}.
 \end{split}
 \tag{489.6}
\]

x_b是同一original x的local rank-compression；B_t是正确的§486实际
boundary prefix-min correction。其law是实际继承的block law，**没有**
将x_b当作uniform Fix(k)。绝对值在期望里面，故该式也控制均值时间
向量的l1差；任意不交时间bands可以一起相加，不能每个band再付一次。

### 4. 几何不等长分块无额外logN误差

令R_0=N，每步R_j=floor(R_(j-1)/2)，block长度为R_(j-1)-R_j，直到
剩余零。其cuts为c_j=N-R_j，j>=1且R_j>0。于是

\[
 B_{\mathcal P}(N,k)
 \le(k-1)\sum_{j\ge1}\left\lfloor\frac{N}{2^j}\right\rfloor
 =(k-1)(N-s_2(N))<(k-1)N\quad(k>1).
 \tag{489.7}
\]

s_2(N)是N的二进制digit sum。k=1两边都零。这样O(logN)个不同长度
blocks与任意多趟suffix共用O(kN)的输入误差，不出现O(kNlogN)的
逐cut最坏重复收费。若N=kL，且对quotient L做同样几何分割使cuts
全为k倍数，则489.3还给

\[
 B_{\mathcal P}(kL,k)
 \le\frac{k(k-1)}2\bigl(L-s_2(L)\bigr)
 \le\frac{(k-1)N}2.
 \tag{489.8}
\]

最后block可为k个keys，无需声称每个block中排序已完成。489.7/8只是
whole-word费用近似，不提供local history的小上界。

### 5. 接回真uniform ORIGINAL INPUT并实付取得

若original permutation均匀，先执行一次真正的k-pass，每个sorted chain
allocation恰有prod_r ell_r!个original preimages。因此output的law精确
为U_(k,N)。这条特定pushforward来自真实fiber计数，不能推广为任意
prefix都uniform on its image。实际首趟successful shifts的期望为

\[
 \mathbb E W_k^{\rm prefix}
 =\frac14\sum_r\ell_r(\ell_r-1),\qquad
 \mathbb E W_{(k,w)}=\mathbb E W_k^{\rm prefix}
                 +\mathbb E_{U_{k,N}}W_w,
 \tag{489.9}
\]

comparisons同样保留真实C_k与suffix C_w之和；首趟有
`E W_k <= E C_k <= E W_k+(N-k)_+`，实际scans另由全word计入。
当k小，prefix fee可为二次量；不能把489.7的O(kN)后续近似误写成
full sorting算法的O(kN)总成本。若入口来自其他completed children，
也必须分别证明那次真实pushforward及其取得费用。

### 6. 独立检查和当前尚缺的估计

verifier穷举136329个uniform Fix(k)实际inputs，284个exact cut means，
152个不同固定suffix的均值时间l1 bounds；含不等长chains与vacuous k。
40318条uniform ORIGINAL histories检查27个真实k-pass pushforward
及prefix moves mean。另3000个大整数divisible identities，1500个
几何partitions的精确有理预算，全部通过。随机性仅为INPUT；word固定。

这是一个可复用的正向误差上界，特别是无logN额外损失的多尺度分块。
但当前local inherited laws的实际suffix occupation仍未上界，且没有
取得全局新schedule。不能以错误uniform reset填补这一项，不能把本节
平均近似转成worst-case结论。主ALL-schedule matching、次方向平均
TOTAL O(NlogN)继续ACTIVE；下一步必须在local inherited law上证明
occupation bound，或对同一完整word付清跨层再生，保留所有prefix费。

| verifier/source | SHA-256 |
|---|---|
| scratch_root_uniform_cut_transport.py | f78431ffe6bb9dbb904ddb3416d470c2ab44a416cd3d5fcdc211882fb14c12ae |
| verify_root_uniform_cut_transport.py | 070d13067a5a2915c785151109d03a9ba9f98d9d11e5fb775fa8484c6f91c840 |
| scratch-root-uniform-cut-transport-audit.json | 71d996d464c826c768dba294b9fb0c8aafec7e3922243020883db69b9adc09b3 |
