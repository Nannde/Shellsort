# §491 固定奇基数的完整grouped schedule：真平均主项与实付最优基数11/7/3

2026-10-16。Root独立接§483、§490。给一个明确完整all-N schedule族，
解析计算uniform ORIGINAL INPUT上的实际W/C/scan主项，并在该固定奇
基数族内优化它们。2/b乘法gap support是经典Pratt式构造的推广；不
声称新的全局时间阶、文献最佳常数或unrestricted最优性。新增未Lean。
以下log为natural log；基数b固定，不依赖N。

### 1. 可直接执行的all-N word

给任意固定奇整数b>=3，令P_(b,N)为全部b^j<N按j递减排列。
完整G_(b,N)包含全部distinct 2^a b^j<N，先按a递减、同a内j递减：

\[
 P_{b,N}=(b^j:b^j<N,\ j\text{递减}),\qquad
 G_{b,N}=\mathop{\rm concat}_{a\text{递减},\,2^a<N}
                  2^a P_{b,\lceil N/2^a\rceil}.
 \tag{491.1}
\]

实际输入不补dummy；所有执行gaps在1,...,N-1，次序固定且独立于
realized input。N1时word为空。b为奇数保证不同a有不同2-adic valuation，
因此没有重复support元素。

当d=2^a-column开始时2d-order已经由更大的a-columns完整取得，或
2d>=N vacuous。各physical d-residue list的两个parity children已
完整排序，该column恰执行一个纯b-power binary merger。
最后到d1/gap1，整个array完整有序。这是actual history上的归纳。

### 2. 纯奇基数merger的actual action与weighted mean

令s=(b-1)/2。整数e的唯一balanced base-b expansion的digits在[-s,s]，
记H_b(e)为各digit绝对值之和。§273的centered quotient fold对同一
word逐层满足A(e)=|d|+A(residual)，其符号只翻转residual；action为
偶函数。因此

\[
 A_{P_{b,N}}(e)=H_b(e),\quad0\le e\le\lfloor N/2\rfloor,
 \qquad
 D_b:=\frac1b\sum_{d=-s}^{s}|d|=\frac{b^2-1}{4b}.
 \tag{491.2}
\]

all-N合法性：若b^J<N<=b^(J+1)，可表示radius为(b^(J+1)-1)/2。
它包含floor(N/2)：若等号N=b^(J+1)，N为奇数；若N偶数，下一odd
power至少N+1。故无需非法的大gap。

复用§482同一INPUT rank bridge的mu_e与§483已证moments，m=floor(N/2)：
mu_1=O(sqrt m)，S=sum mu=m+O(sqrt m)，Q=sum e mu=O(m^(3/2))。
第j个absolute digit f_j(e)周期p_j=b^(j+1)，每周期平均为D_b，任意
prefix discrepancy绝对值<=s p_j。mu非增，Abel求和给

\[
 \left|\sum_{e=1}^m\mu_e f_j(e)-D_bS\right|
       \le s p_j\mu_1.
 \tag{491.3}
\]

取b^J<=sqrt m<b^(J+1)。低位j<J的总误差为O_b(m)。高位必须付款：
若f_j(e)>0，则e>=(b^j+1)/2；又f_j<=s，所以

\[
 \sum_{j\ge J}f_j(e)\le\sum_{j\ge J}\frac{2se}{b^j}
      =\frac{be}{b^J},\qquad
 \sum_e\mu_e\sum_{j\ge J}f_j(e)\le\frac{bQ}{b^J}=O_b(m).
 \tag{491.4}
\]

因此对uniform U_(2,N)，真正完整merger的moves mean为

\[
 M_b(N):=\mathbb E W_{P_{b,N}}
    =\frac{b^2-1}{16b\log b}N\log N+O_b(N).
 \tag{491.5}
\]

这不是Gaussian拟合，也不在每一pass重置输入law。固定b的O_b常数
不允许直接用于b随N增长的schedule。

### 3. 实际comparisons与全部scan付款

每个merger entry始终2-sorted。任意odd g-chain的strict prefix MIN
records最多为root和第二个token，因为第三个及以后的token有更小
的同parity predecessor。若R_g包含roots，则R_g<=2g。精确地

\[
 C_{P_{b,N}}=W_{P_{b,N}}+N t_{b,N}-\sum_gR_g,
 \qquad t_{b,N}=\lceil\log_bN\rceil,\quad
 \sum_{g\in P_{b,N}}g=O_b(N).
 \tag{491.6}
\]

所以E C_(P_b,N)=[1+(b²-1)/(16b)]NlogN/logb+O_b(N)。
root-inclusive记录约定与nonroot公式C=W+(N-g)-R_nonroot完全一致。
没有用C=W+scan的错误逐趟等式。

### 4. 真uniform ORIGINAL INPUT上的all-N完整主项

每个d-node的uniform original rank allocation在两个children完成后，
按实际factorial fibers推前成uniform Fix2。仅条件于node key set，
不条件于全部已观测histories，node费用可相关，线性期望足够。
设n=floor(N/d)、r=N-dn，则exact same-original identity为

\[
 \mathbb E W_{G_{b,N}}=
 \sum_{\substack{d=2^a\\d<N}}
       \bigl[rM_b(n+1)+(d-r)M_b(n)\bigr],\qquad M_b(1)=0.
 \tag{491.7}
\]

不等长nodes共享同一column word，多出的local gap>=node size，实际
完全惰性。所有取得children的费用已包含在别的columns。

support的lattice count p_b(N)=(logN)^2/(2log2 logb)+O_b(logN)，
sum_(g in G)g=O_b(NlogN)。每个global g-pass也真实持2g-order，因此
sum R_g<=2sum g=O_b(NlogN)。将491.5在全部nodes求和，得到

\[
 \boxed{\begin{split}
 \mathbb E W_{G_{b,N}}
  &=\frac{b^2-1}{32b\log2\log b}N(\log N)^2+O_b(N\log N),\\
 \mathbb E C_{G_{b,N}}
  &=\frac{b^2+16b-1}{32b\log2\log b}N(\log N)^2+O_b(N\log N),\\
 B_{G_{b,N}}:=\sum_g(N-g)
  &=\frac{1}{2\log2\log b}N(\log N)^2+O_b(N\log N).
 \end{split}}
 \tag{491.8}
\]

B是确定的physical nonroot scan数。它不作为免费开销省略，也不和
实际key comparisons混为一谈。若指定非负固定cost weights alpha,
beta,gamma，则mean(alpha W+beta C+gamma B)主项常数为

\[
 K_b(\alpha,\beta,\gamma)=
 \frac{(\alpha+\beta)(b^2-1)+16b(\beta+\gamma)}
             {32b\log2\log b}.
 \tag{491.9}
\]

本节没有假定三种basic operations必然具有相同实际机器时间。

### 5. 在全部固定奇基数中的严格最优选择

按实际mean comparisons最优的固定奇基数为11，按等权W+C为7，
按moves为3。精确主项分别为

\[
 \begin{array}{c|c|c}
 \text{objective}&\text{optimal fixed odd }b&
        \text{coefficient of }N(\log N)^2\\\hline
 C&11&37/(44\log2\log11)\approx0.505933428\\
 W+C&7&13/(14\log2\log7)\approx0.688441548\\
 W&3&1/(12\log2\log3)\approx0.109433135
 \end{array}
 \tag{491.10}
\]

比较baseline §483(b3)的mean-C常数为0.766031944，所以b11严格下降
约33.95%；等权W+C的b3常数0.875465079，b7下降约21.36%。这是该
明确family相对本研究baseline的改进，不是文献最佳算法声明。
W+C+B等权时491.9恰为2倍C-leading，故仍选b11。

严格最优性不限于数值搜索。C-leading去掉共同正因子后，导数符号为
G16(b)=(b²+1)logb-b²-16b+1；有G16''=2logb+1-1/b²>0。
只用log13>5/2即可得G16(13)>0、G16'(13)>0，故ratio在b>=13
严格递增。剩余b3,5,7,9,11,13用exact rational log intervals比较，
11严格最小。W+C类似用G8，log9>2给b>=9严格递增，有限比较3,5,7,9
选7。W用G0，log3>1给b>=3严格递增，故选3。

有理log证书使用logx=2sum_(j>=0)t^(2j+1)/(2j+1)，t=(x-1)/(x+1)，
以几何尾上界严格包住剩余项；不是浮点近似认定最优。
没有声称在所有word、所有变基数架构或b(N)中最优。

### 6. 全输入worst付款与边界

排序正确性对所有inputs成立。在实际g-pass上已持2g与bg，缩放后用
§290的2/(2s+1)-sorted bound，W_g<=N(b-1)/4，C_g<=N(b+3)/4。
因此每个固定b的worst W/C均为O_b(Nlog²N)。b11平均C常数较小，
不意味着worst常数也较小；没有改善已知worst渐近阶。

这仍是completed binary-barrier架构，受§482/§485的平均moves下界
约束，不能达到一般平均TOTAL O(NlogN)。本节是一个全N、输入无关、
所有prefix和comparisons实付的正向构造改进；主ALL-schedule matching
和一般INPUT平均目标继续ACTIVE，不能把family内最优当最终答案。

### 7. 独立验证

verifier用ordinary literal insertion，核135888个balanced-digit/fold
identities，21762个全部小uniform binary histories，277398条全部
original complete-word histories；48个exact original move means和
48个actual comparison means与真实child pushforward/marked bridge
独立相符。另576条较大all-N实际sorting histories、6432个record及
worst bounds、24个digit period means、120个weighted Abel bounds、
3种objective的有理log最优证书，全部通过。all-size主项由以上Abel/
高位尾付款和same-history node求和证明，未由有限拟合外推。

| verifier/source | SHA-256 |
|---|---|
| scratch_root_odd_radix_grouped_schedule.py | c5f255a1f26d966d0bcdf17269bdcfe88584bb2771f8f43825a449fa59c8ada6 |
| verify_root_odd_radix_grouped_schedule.py | f1aa913fe7b853904f426137d54aeaf9981878b1030121a0d79cdbe64c1266c6 |
| scratch-root-odd-radix-grouped-schedule-audit.json | b7f32a48a5f71b32a3001c3a903dc28059a800ec3d40404ff4a36268ac34ed7e |
