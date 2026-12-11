# 周期秩位移编码与有限同源桥梁：任意 arity 的希尔合并比较下界

2026-10-11。Root 独立续推 §318，补上 odd arity 的 inclusion 缺口。
本文没有把一般 k-way count DP 当作小值证明：用 affine periodic inputs、每个整数秩的
net q-displacement code、有限 odd-even sorting network 的 locality，将模型费用接回
同一个实际有限输入，再用 §318 的 signed-ball 容量。新增未 Lean 验证，无首创声明。
标准 Shellsort 的 unrestricted matching 仍开放；本文下界小于已有 Poonen 全输入下界。

## 1. 定理与范围

令 beta_(k,C)(N) 为所有长度 N 的 Fix(k) 输入上，选择同一个固定合法标准 insertion
Shellsort word 的最小 worst key comparisons，word 次序、重复、pass count 任意。
存在绝对 c>0,N0，使全部 N>=N0、整数 k>=2 都有

    beta_(k,C)(N)>=c N ln N.                            (PT1)

对每个固定 k>=2，既有 retained consecutive-gap upper 给 O_k(N log N)，因此

    beta_(k,C)(N)=Theta_k(N log N).                     (PT2)

PT1 的 lower 常数对 k uniform；PT2 的 upper 常数可依 k，不声称 growing-k 最优
也是 NlogN。特别 k>=N 时 Fix(k) 是全部输入，Poonen 的更强 lower 依然适用。
本节不是平均情况定理，也未用 comparisons scan 证明 move-only 的匹配最优。

## 2. 辅助无限输入：周期 integer bijections 和 displacement

把所有整数 a 看作互异 key。取 k-periodic inverse positions

    p_(a+k)=p_a+k,

其中 p_0,...,p_(k-1) 的 residues modulo k 各异，因而是 Z 上的 bijection。
实际 raw array x_i 是其 inverse：x_(p_a)=a，x_(i+k)=x_i+k。定义

    D=max_{0<=a<k}|p_a-a|=sup_i |x_i-i|.

每次成功 q-chain adjacent swap 是位置 i<j=i+q、keys A>B 的互换。
若交换前两个 |key-position|<=D，则交换后仍如此：

    -D<=B-j<=B-i<A-i<=D,
    -D<=B-j<A-j<=A-i<=D.

所以 D 不增。q>=2D 时不可能出现 inversion（keys 互异排除边界相等），整个 pass inert。
有限 restriction 的 raw integer keys 同样满足这一点。最后可 standardize 成普通 permutation；
standardization 保比较次序与 W,C，但不需要声称其 displacement 仍为 D。

## 3. 无限 q-sort 的有限深度定义、周期性与 transport payment

对每条 bi-infinite q-chain，用 alternating odd/even adjacent comparator layers 排序。
第 l 层比较 chain indices j congruent l modulo2 的 pairs (j,j+1)。
给定任意 rank threshold t，x_i<t 的 binary word 在 i<t-D 全为 low，在 i>=t+D
全为 high，只有长度不超过 ceil(2D/q)+2 的 q-chain 窗口可能交错。
窗口外的 low/high 不能被 inverted comparisons 跨越；odd-even transposition sorting
在窗口长度加1层以内完成。因此统一执行

    R=2 ceil(2D/q)+4

层后，对每个 threshold 都已经 q-sorted，故 integer keys 本身 q-sorted。
这个充分层数是保守的，不需 sharp depth。q<2D 时 Rq<=16D。
在有限 q-chain 上运行相同 layers 也完全排序，output 与 insertion q-pass 一样，
总 adjacent chain swaps 都等于原 q-chain inversion 数，因而与标准 W_q 一样。

无限 output 与选择初始 layer parity 无关。精确解释如下：对 q-residue r，threshold t
的有限 charge

    c_r(t)=sum_{i congruent r (q)} [1{x_i<t}-1{i<t}]

仅在 [t-D,t+D] 非零。sorted binary prefix 的最后 low position 必为

    r+q[floor((t-1-r)/q)+c_r(t)].

这唯一确定全部 integer keys 的 output，也表明 intrinsic q-sort 与任意整数平移交换。
因此完整 pass 保 k-periodicity。对 key a、旧位置 p_a、r=p_a modq，其新位置为

    p'_a=r+q[floor((a-1-r)/q)+c_r(a)+1].               (PT3)

这是 charge conservation 的输出公式，未把 mean 当作排序结果的额外假设。

每层 network 的 spatial period L=lcm(k,2q)。在一个 L-period 内，swap 的两个 key
orbits 各移动 +q、-q，总 inverse-position charge 不变。完成后恢复 k-periodicity，
所以 sum_{a<k}(p'_a-a)=sum_{a<k}(p_a-a)。若这个 sum 初始为0，最后 gap1 的
infinite sorted integer bijection 必为 identity：递增 integer bijection 是 x_i=i+b，
zero charge 迫使 b=0。

记

    W_q^inf(p)=sum_{i=0}^{k-1} sum_{j>=1} 1{x_i>x_(i+jq)}.

它是一个 k-period 的 q-inversion density 总量，j q<2D，所以有限。
每个 q-adjacent swap 减少 q-inversion 数1；按 L-period 计数后 telescoping 到 sorted
output，再除 L/k，得到每period gross swap数正好 W_q^inf。令

    d_a=(p'_a-p_a)/q in Z,

每个 key 的 absolute net steps 至多该 key 的 gross steps；一个 swap 付两个 key steps，故

    sum_{a<k}|d_a|<=2W_q^inf(p).                      (PT4)

不把 net transport 直接等同 gross moves；这里只使用安全 lower payment。

## 4. 有限同源 locality 与费用桥梁

令固定 word w 在无限模型上执行，同时在 raw restriction x_0,...,x_(N-1) 上实际执行。
若某 pass 前两者在 [A,N-A) 一致，q<2D 的上述 R-layer network 在每个位置最多
依赖 Rq<=16D 距离内的输入，所以 pass 后在 [A+16D,N-A-16D) 一致。
finite/infinite networks 的 phase 使用同一 physical q-chain index；即使 k 为 odd、
intermediate layers 不保 k-period，也不影响 complete-pass agreement。
q>=2D 时两边都 inert，不扩大边界。每趟 D 仍不增。

令 p=# {passes q<=N/2}，取 D=floor(N/[128(p+1)])，假设 k<=D。
全部可能 active q<2D 都是 paid passes，数量至多 p；之前最多产生 A<=16pD 的边界。
当前 entry 上，left endpoint 在 [A+2D,N-A-2D) 的每个 infinite inverted q-pair
的 right endpoint 也在旧 agreed region，因此这些 pairs 都是 finite entry 的真实
q-inversions。其 left-endpoint counts 是 k-periodic，完整 periods 给

    W_q^finite >= [(N-2A-4D-k)/k] W_q^inf
                >= [N/(2k)] W_q^inf.                 (PT5)

第一式用 floor(L/k)>=(L-k)/k；2A+4D+k<=(32p+5)D<=N/4，所以第二式有余量。
W_q 的 finite inversion equality 正是标准 insertion 成功移动计数。
对同一个 original restriction 和整条实际轨道求和，得到

    W_w^finite >= [N/(2k)] K(p_initial),
    K(p_initial)=sum_{q in w} W_q^inf(current p).       (PT6)

没有逐趟换输入，没有用 risk density reset。边界控制是一般 bounded-displacement
sorting network locality，与 §280 特殊 perfect-matchings 的单 q 缩边界不同。

## 5. 多个周期输入的 injective signed net-displacement code

取 M=floor(D/k)>=1、J=floor(k/2)。任选 J 个 z_r in [-M,M]，令

    z_(2r)=z_r, z_(2r+1)=-z_r，odd k 最后 z_(k-1)=0,
    p_a=a+k z_a.

initial displacement <=kM<=D、zero charge，并且 x_(i+k)=x_i+k，finite restrictions
全部 Fix(k)。这些 B=(2M+1)^J 个不同 infinite inverse-position windows 是编码对象。
不需要把 B 声称为 distinct finite standardized inputs；finite bridge 对每个对象的
restriction 都成立，所以可传回最大实际费用。

任何 sort 全部 Fix(k) finite inputs 的 word 必含 gap1：只有一个 adjacent inversion
的排列本身 Fix(k) 且固定所有 gap>=2。故该 word 在 infinite models 上也以 identity
结束。每key代表 a 的全程 net digits d_(i,a)，保其 initial numerical key identity，给

    p_initial,a = a-sum_i q_i d_(i,a).                 (PT7)

因而不同 initial windows 的 digits vectors 必不同。q>=2D 全为 zero coordinates，
只剩至多 kp 个 coordinates。令 K_* 是这些 B 个周期输入的最大 K，PT4 给每个
vector l1<=2K_*。利用 §318 signed-ball bound：

    B<=D_(kp)(2K_*)<=2^(2K_*)3^(kp).                 (PT8)

取实际 restriction 对应最大 K_*。其 comparisons C 同时满足

    C>=W>=[N/(2k)]K_*,
    C>=sum_{q<=N/2}(N-q)>=Np/2.

把这两个 same-source bounds 代回 PT8，得到

    C >= [N J/(2k ln12)] ln(2M+1)
      >= [N/(6ln12)] ln(2M+1),
    M=floor(floor(N/[128(p+1)])/k).                   (PT9)

这是带 word scan count 的有限 quantitative lower；前提 k<=D 明写保留。
无假定 p=O(logN)，也无假定 odd words normal form。

## 6. uniform all-k 下界及 fixed-k upper

把情况分开即可从 PT9 得 PT1，常数全 uniform：

* k<=sqrtN 且 p>=ln N：actual scan 给 C>=N lnN/2。
* k<=sqrtN 且 p<ln N：D>=N/[128(lnN+1)]-1、M>=sqrtN/[128(lnN+1)]-2。
  因此对充分大的 N，k<=D 且 ln(2M+1)>=c0 lnN，PT9 给 c1 NlnN。
* sqrtN<k<=N：把 floor(N/k) 个长度 k 的 rank blocks 依次放在物理连续 blocks，
  每block 内任意 permutation，再补递增高key尾部；每条 k-chain 递增，合法输入数
  至少 (k!)^floor(N/k)。比较决策树 lower 至少
  ln(input count)/ln2 >=[N/(4ln2)]ln(k/2)=Omega(NlnN)。
* k>N：Fix(k) 为全部 inputs，直接用 N! 比较信息 lower。

第二分支的 sufficiently-large threshold 不依 k 或 word，故统一 c,N0 存在。
第三分支确实计 distinct ordinary permutations，与第五节的 infinite-code 计数不同。

固定 k 的 upper 用 b=k+1、descending powers b<N ending1。每条实际 q-chain 中
old k-sortedness 给 local stride k，previous bq-sortedness（top bq>=N 时 vacuous）
给 local stride k+1。§287 sharp bound 对每q-chain Inv<=length*(k^2-1)/6，故每pass
W<=N(k^2-1)/6、C<=N(k^2+5)/6。pass数 O(log_bN)，建立 PT2。
这是既有 consecutive-gap cubic theorem 的应用，不声称 growing k 有统一 O(NlogN) upper。

## 7. completed-barrier 的相容性后果：不限奇偶与 dyadic sizes

在一个 size n 的节点，先仅用 k 倍 gaps 真正 sort k 个 residue children，再固定
merger 全部 Fix(k)。取 2<=k<=n，递归的 leaves 为单元素；k>n 的空 children 可删去，
其 vacuous prefix 等价于 k=n 的 full-input merger。children 长度为 floor(n/k) 或
ceil(n/k)，可使用各自 fixed words。
§271 的 completed-gcd cost/output independence 给 exact same-source maximum

    B_node=sum_children B_child+b_node,
    b_node>=c n ln n for all large n, k>=2.            (PT10)

recursively relabel each child's rank set 可 lift 任意 parent target allocation，故全部
node fees 是同一个 original input 的 exact additive worst，而非 independent ceilings。
这里只允许这种 pure completed-barrier decomposition；先前 nonmultiple mixing 不满足前提。

令 Delta_N=max ln(2k_v) over tree nodes size n_v>=sqrtN。沿任意 root-to-leaf path，
childsize>=n_v/(2k_v)，每次 logsize drop<=ln(2k_v)<=Delta_N。降到 sqrtN 以下至少
需 lnN/(2Delta_N) 个 top nodes，每个 ln n_v>=lnN/2。
将 N 个 leaves 等权计数，一个 node 被 n_v 个 leaves 经过，故 sum_v n_v ln n_v
=sum_leaves sum_{v on path} ln n_v，无需实际算法随机化。这给

    B_root=Omega(N(lnN)^2/Delta_N).                    (PT11)

于是即使 odd arity，uniform k(n)<=(ln n)^a 仍有 Omega(Nln²N/lnlnN)，不能匹配
Poonen尺度；uniform ln k(n)=o((lnln n)^2) 也严格高于该尺度。
若在此 pure-barrier family 内匹配，top路径的 logsize 平均 drop 必须至少
Omega((lnlnN)^2)，至少出现相应 large arities。不能断言每层都大或大arity充分。
PT11 扩展 §318 even/dyadic 限制，不排 §277 那种在屏障前已有 nonmultiple mixing 的输入历史。

## 8. 独立核验与后续门槛

verify_root_periodic_merger_signed_transport.py 独立实现 charge output PT3、初始 q-pair
density、每 numerical-key representative 的 signed transport，另一实现为 finite ordinary
insertion，再独立实现 finite odd-even network。无需导入旧 frozen verifier。
1680 intrinsic passes、240 parallel/insertion outputs与swap数、1680 whole-history
finite interior checks、1464 core-density lower、240 same-source arbitrary words、
60 full code families/1940 distinct infinite windows 均通过，包括 k3/5/7/9/11。
另对 length1..12 的全部 16380 个 binary window/phase 核充分 comparator depth。
一般定理由 binary threshold locality、transport payment、signed code 建立；finite核验接口。

这关闭所有 fixed arity 的 comparison merger asymptotic，并进一步排纯 completed-barrier
的小arity架构。最终问题仍需要在非完整barrier历史里建立共同rank occupation预算，或
明确构造并支付大arity/no-barrier方案；未获任意 schedules 的 Poonen–Pratt matching。
