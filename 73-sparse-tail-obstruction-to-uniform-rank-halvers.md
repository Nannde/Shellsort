# Sparse-tail obstruction：uniform rank halvers 的 cumulative-closure no-go

第 72 篇之后曾以
[未编号 scratch note](scratch-rank-window-arithmetic-halvers.md)
重新打开一条与 holes、crossing occupancy
不同的构造路线：用

$$D(x) = \max_v|\mathrm{pos}_x(v)-v|$$

跟踪最大 rank displacement，并寻找 constant-width multiscale gap blocks，使该
量在每层缩小固定比例。

本篇达到正式成篇门槛，因为它给出了覆盖整套构造蓝图的参数化 obstruction：

$$\boxed{ \text{constant-width、geometrically scaling、uniform rank-window halver flags 不存在。} }$$

核心不是 finite refusal table，也不是 Fourier mode。Shellsort gap-sort 的
preservation theorem 使每个 prefix composite 都是到共同固定点集的 retraction；
该共同像中的最大 displacement 又与 cumulative additive closure 的最大 hole 在
绝对常数内等价。若所有 prefix gaps 都至少为当前尺度的固定比例，则长度为
$$H$$ 的 closure tail 只能由 bounded-length sums 覆盖，而 $$k$$ 个 generators
至多提供

$$\binom{k+R}{R}$$

个这种 coefficient vectors。因此 $$O(\log N)$$ 个累计 gaps 只能把 uniform
image radius 压到 polylogarithmic scale，不可能在 $$N^\alpha$$ 的内部尺度维持
固定比例 contraction。

本篇否定的是最大 displacement 这一 $$L^\infty$$ 路线，不是否定一般
Shellsort 的 worst-case $$O(N\log N)$$ 可能性。允许少数远离最终 rank 的 elements
存在的 soft displacement tails 不在本篇结论内。

## 1. Prefix common image 与 cumulative closure

令 $$P\subseteq\{1,\ldots,N-1\}$$ 是已经执行过的 prefix gap set，令 $$T_P$$
表示任意 gap support 恰为 $$P$$ 的 prefix word 所定义的 composite。定义截断
正加法闭包

$$C_N(P) = \left\{ \sum_{j=1}^m p_j<N: m\ge1,\ p_j\in P \right\}.$$

位置集合 $$\{0,\ldots,N-1\}$$ 上的 prefix poset 由

$$i\prec i+p \qquad (p\in P,\ i+p<N)$$

生成。其可达性满足

$$i\prec j \quad\Longleftrightarrow\quad j-i\in C_N(P).$$

记共同 fixed-point set 为

$$\mathcal H_P = \bigcap_{p\in P}\mathrm{Fix}(F_p).$$

[第 1 篇](01-preservation-and-left-regular-band.md)已经独立证明
gap-order preservation：

$$F_g(\mathcal H_p)\subseteq\mathcal H_p \qquad \text{对任意 }g,p.$$

因此任意 prefix composite 都满足

$$\boxed{ \mathrm{Im}(T_P) = \mathrm{Fix}(T_P) = \mathcal H_P. }$$

这一步是本篇的真实轨道接口。它不是一般幂等 projections 自动具有的性质，而是
标准 gap-sort preservation theorem 的特殊结果。

定义 cumulative image radius

$$\boxed{ D_N^*(P) = \max_{x\in\mathcal H_P}D(x). }$$

由于 $$\mathcal H_P$$ 是有限非空集合，该 maximum 总是存在。

## 2. 新 block 对共同像的满射性质

再执行一个 gap block $$G$$。preservation theorem 给出

$$T_G(\mathcal H_P) \subseteq \mathcal H_{P\cup G}.$$

反过来，若 $$y\in\mathcal H_{P\cup G}$$，则

$$y\in\mathcal H_P, \qquad T_Gy=y.$$

所以直接以 $$y$$ 自身作为 block input，便得到它作为 output。于是

$$\boxed{ T_G:\mathcal H_P\longrightarrow\mathcal H_{P\cup G} \text{ 是满射。} }$$

特别地，若 previous prefix 已保证

$$D_N^*(P)\le H_{\mathrm in},$$

则以下两条严格等价：

$$\begin{aligned} &D(x)\le H_{\mathrm in} \Longrightarrow D(T_Gx)\le H_{\mathrm out} \quad \text{对全部 }x\in\mathcal H_P;\\ &D_N^*(P\cup G)\le H_{\mathrm out}. \end{aligned}$$

正向由满射得到；反向则因为 $$T_Gx\in\mathcal H_{P\cup G}$$。

因此 previous guards 可以缩小允许状态集合，但其全部帮助已经精确包含在新的共同
像中。执行次序、非线性 binary compaction 或某条特殊轨道不能把 worst-case
prefix output radius 压到共同像半径以下。

## 3. 最大 closure hole

定义最大截断 closure hole

$$\boxed{ L_N(P) = \max\left( \{d\in\{1,\ldots,N-1\}:d\notin C_N(P)\} \cup\{0\} \right). }$$

若 $$1\in C_N(P)$$，则 closure 已包含全部 $$1,\ldots,N-1$$，所以 $$L_N(P)=0$$。

下面证明 $$D_N^*(P)$$ 与 $$L_N(P)$$ 在绝对常数内等价。满 closure 的边界必须
单独写出：当 $$L_N(P)=0$$ 时，唯一共同 fixed point 是 identity permutation，
所以 $$D_N^*(P)=0$$；不能把
$$\lceil(L_N(P)+1)/2\rceil$$ 在 $$L=0$$ 时机械写成下界。

## 4. Hole-to-displacement lower bound

### 定理 4.1

若 $$L=L_N(P)>0$$，则

$$\boxed{ D_N^*(P) \ge \left\lfloor\frac L2\right\rfloor+1. }$$

当 $$L=0$$ 时，$$D_N^*(P)=0$$。

### 证明

更一般地，取任意 closure hole $$d>0$$。在 prefix position poset 中，位置
$$0$$ 无法到达 $$d$$，否则 $$d\in C_N(P)$$；由于所有生成边都向右，位置
$$d$$ 也无法到达 $$0$$。所以二者不可比。

有限 poset 的任意两个不可比元素都可以按任一相对顺序出现在某个线性扩张中。
选择一个把位置 $$d$$ 放在位置 $$0$$ 之前的线性扩张，并按扩张顺序把 values
$$0,\ldots,N-1$$ 赋给 positions。所得 permutation $$y$$ 满足全部 prefix
order constraints，即

$$y\in\mathcal H_P,$$

同时

$$y_0>y_d.$$

写

$$a=y_0, \qquad b=y_d, \qquad D=D(y).$$

由 value $$a$$ 位于位置 $$0$$，

$$a\le D.$$

由 value $$b$$ 位于位置 $$d$$，

$$b\ge d-D.$$

因为 $$a>b$$，

$$D\ge a>b\ge d-D,$$

所以

$$2D>d.$$

由于 $$D$$ 是整数，

$$D \ge \left\lfloor\frac d2\right\rfloor+1.$$

取 $$d=L$$ 得证。 $$\square$$

这个证明同时给出显式的 prefix-fixed refusal witness：给 poset 增加临时边
$$d\prec0$$，取任一拓扑序并按序赋 ranks 即可。

## 5. Displacement-to-hole upper bound

### 定理 5.1

对任意 prefix gap set $$P$$，

$$\boxed{ D_N^*(P)\le L_N(P). }$$

### 证明

取任意 $$y\in\mathcal H_P$$，令 $$D=D(y)$$。若 $$D=0$$，结论显然。否则存在
value $$v$$，其当前位置 $$q=\mathrm{pos}_y(v)$$ 满足以下两种情况之一。

### 向右 displacement

若

$$q=v+D,$$

则 $$v$$ 前面有 $$v+D$$ 个 positions，但全排列中只有 $$v$$ 个 values 小于
$$v$$。因此至少有 $$D$$ 个大于 $$v$$ 的 values 位于它前面。

这 $$D$$ 个 positions 若按递增顺序排列，最早一个至多位于 $$q-D$$。所以存在
一个 inversion，其物理距离至少为 $$D$$。

### 向左 displacement

若

$$q=v-D,$$

则 $$v$$ 后面至少有 $$D$$ 个小于 $$v$$ 的 values。它们中最远的一个至少位于
$$q+D$$，同样得到一个距离至少为 $$D$$ 的 inversion。

因此只要 $$D>0$$，$$y$$ 就含有一个物理距离 $$r\ge D$$ 的 inversion。若
$$r\in C_N(P)$$，prefix poset 会强迫该 pair 正序，与 inversion 矛盾。所以

$$r\notin C_N(P).$$

于是

$$D\le r\le L_N(P).$$

对所有 $$y\in\mathcal H_P$$ 取最大即得。 $$\square$$

## 6. Image radius 与 closure tail 的精确接口

合并定理 4.1 与 5.1：

$$\boxed{ \begin{cases} D_N^*(P)=0,&L_N(P)=0,\quad [2mm] \displaystyle \left\lfloor\frac{L_N(P)}2\right\rfloor+1 \le D_N^*(P) \le L_N(P), &L_N(P)>0. \end{cases} }$$

特别地，

$$\boxed{ D_N^*(P)=\Theta(L_N(P)) }$$

具有绝对常数。

这不是把问题重新化成 closure genus 或 weighted hole mass。这里唯一相关的是
closure 尾部的最远 hole。但是它已经说明：uniform worst-case rank-window
contraction 不是独立于 cumulative closure 的新自由度。

## 7. Sparse-tail counting theorem

### 定理 7.1

令 $$H\ge1$$ 为整数，$$A,c>0$$ 为固定实数。设 prefix set

$$P=\{p_1,\ldots,p_k\}$$

满足

$$p_j\ge cH \qquad (1\le j\le k),$$

以及

$$(2A+1)H<N.$$

若全部 prefix-fixed outputs 满足

$$D_N^*(P)\le AH,$$

令

$$R = \left\lfloor\frac{2A+1}{c}\right\rfloor.$$

则

$$\boxed{ H \le \binom{k+R}{R}. }$$

### 证明

定义整数 interval

$$I_H = \left\{ \lfloor2AH\rfloor+1, \ldots, \lfloor(2A+1)H\rfloor \right\}.$$

因为 $$H$$ 是整数，

$$\lfloor(2A+1)H\rfloor = \lfloor2AH+H\rfloor = \lfloor2AH\rfloor+H.$$

所以这里不只是 $$H-O(1)$$，而是精确地

$$\boxed{|I_H|=H.}$$

条件 $$(2A+1)H<N$$ 保证 $$I_H\subseteq\{1,\ldots,N-1\}$$。

任取 $$d\in I_H$$。若 $$d$$ 是 closure hole，定理 4.1 构造的 fixed point
满足

$$D_N^*(P) \ge \left\lfloor\frac d2\right\rfloor+1 > AH,$$

与假设矛盾。因此

$$\boxed{I_H\subseteq C_N(P).}$$

对每个 $$d\in I_H$$，取一个 representation

$$d = \sum_{j=1}^k u_jp_j, \qquad u_j\in\mathbb Z_{\ge0}.$$

由于 $$p_j\ge cH$$，

$$cH\sum_j u_j \le d \le (2A+1)H.$$

所以

$$\sum_j u_j \le \left\lfloor\frac{2A+1}{c}\right\rfloor = R.$$

非负整数 coefficient vectors

$$(u_1,\ldots,u_k), \qquad \sum_j u_j\le R,$$

的总数是 stars-and-bars 数量

$$\binom{k+R}{R}.$$

不同 vectors 可能产生相同整数，所以 bounded-length sums 能表示的不同整数只会
更少。另一方面，$$I_H$$ 含有 $$H$$ 个不同整数，故

$$H\le\binom{k+R}{R}.$$

得证。 $$\square$$

## 8. Polylogarithmic scale consequence

固定 $$A,c$$ 后，$$R$$ 是绝对常数，且

$$\binom{k+R}{R} = O_{A,c}(k^R).$$

因此定理 7.1 立即给出

$$\boxed{ D_N^*(P)\le AH \quad\Longrightarrow\quad H=O_{A,c}(k^R), }$$

只要所有 prefix gaps 至少为 $$cH$$，且 $$(2A+1)H<N$$。

若

$$k=O(\log N),$$

则

$$\boxed{ H\le(\log N)^{O_{A,c}(1)}. }$$

换言之，$$O(\log N)$$ 个全部为 $$\Omega(H)$$ 的 gaps，不能把全部共同 fixed
outputs 的 displacement 压到 $$O(H)$$，除非 $$H$$ 已经只有 polylogarithmic
大小。

## 9. Constant-width geometric halver flags 不存在

现在考虑未编号 scratch note 的 multiscale rank-window sufficient theorem。固定
常数

$$A,b,c,C,\rho_-,\rho_+>0, \qquad 1<\rho_-\le\rho_+,$$

并假设存在 scales

$$H_0>H_1>\cdots>H_K, \qquad H_K=O(1), \qquad K=O(\log N),$$

满足

$$\frac{H_{j-1}}{\rho_+} \le H_j \le \frac{H_{j-1}}{\rho_-}.$$

每层 block $$\mathcal G_j$$ 至多含 $$b$$ 个 gaps，且

$$cH_j\le g\le CH_j \qquad (g\in\mathcal G_j).$$

全部 blocks 连接成严格递减 schedule。甚至允许每层使用全部 previous guards，
只假设 guarded uniform contraction

$$D_N^*(P_{j-1})\le AH_{j-1} \quad\Longrightarrow\quad D_N^*(P_j)\le AH_j,$$

其中 $$P_j=\mathcal G_1\cup\cdots\cup\mathcal G_j$$。由第 2 节，这等价于要求

$$D(x)\le AH_{j-1} \Longrightarrow D(T_{\mathcal G_j}x)\le AH_j$$

对全部 $$x\in\mathcal H_{P_{j-1}}$$ 成立。未编号 scratch theorem 原本要求对
全部 permutations 成立，因而是这里假设的更强特例。

初始层覆盖全部 permutations，所以必有

$$AH_0\ge N-1.$$

令 $$j$$ 是满足

$$H_j\le N^{1/2}$$

的最小 index。因为 $$H_K=O(1)$$，充分大 $$N$$ 时该 index 存在。由双边 scale
ratio，

$$\frac{N^{1/2}}{\rho_+} < H_j \le N^{1/2}.$$

令 $$P_j$$ 是执行完第 $$j$$ 层后的累计 gap set。其大小满足

$$k_j=|P_j|\le bj=O(\log N).$$

schedule 严格递减，而第 $$j$$ 层最小 gap 仍至少为 $$cH_j$$，所以累计 prefix
中的每个 gap 都满足

$$p\ge cH_j.$$

由逐层 uniform contraction 和初始覆盖，

$$D_N^*(P_j)\le AH_j.$$

对充分大 $$N$$，

$$(2A+1)H_j<N.$$

定理 7.1 因而给出

$$H_j \le \binom{k_j+R}{R} = (\log N)^{O_{A,c}(1)}.$$

但另一方面

$$H_j>\frac{N^{1/2}}{\rho_+},$$

矛盾。

因此得到本篇主 no-go。

### 定理 9.1

$$\boxed{ \text{不存在 constant-width、双边几何缩放、严格递减、} }$$

$$\boxed{ \text{逐层对全部实际 prefix states 实现固定比例 maximum-rank-displacement contraction} }$$

$$\boxed{ \text{的 multiscale Shellsort gap flags。} }$$

指数 $$1/2$$ 没有特殊性；任意固定 $$\alpha\in(0,1)$$ 都可以替代它。

## 10. Previous guards 与 nonlinear binary blocks 都不能逃逸

设 $$y\in\mathcal H_{P\cup G}$$ 是由远 hole 构造的大-displacement fixed point。
自动有

$$y\in\mathcal H_P, \qquad T_Gy=y.$$

如果 previous layer 已保证

$$D_N^*(P)\le H_{\mathrm in},$$

那么 $$y$$ 本身就是满足 previous guards 与 input displacement bound 的合法
block input。真实轨道是

$$y\stackrel{G}{\longmapsto}y.$$

若 $$D(y)>H_{\mathrm out}$$，它就是直接的 halver refusal witness，不需要任何额外
reachability lemma。

进一步，由 rank-window/binary-threshold 等价，必存在 threshold $$t$$，使
$$\phi_t(y)$$ 不是 $$H_{\mathrm out}$$-clean。由于 thresholding 与每个 gap-sort
交换，且 $$y$$ 被所有新 gaps 固定，

$$T_G\phi_t(y) = \phi_t(T_Gy) = \phi_t(y).$$

所以同一个参数化 construction 也给出 binary fixed refusal witness。它覆盖：

- previous order guards；
- interior rank windows；
- cumulative gap information；
- 任意 block execution order；
- nonlinear binary chain sorting。

这些机制不能让 worst-case output radius 小于最终共同像半径。

## 11. Finite halvers 与 no-go 相容

第 72 篇之后的 finite checker 找到

$$(3,2), \qquad (4,3), \qquad (5,4,3)$$

等小尺度 halver blocks。本篇不否定这些 exact finite facts。

结构回归给出：

| $$N$$ | prefix gaps | $$H$$ | $$A$$ | $$c$$ | $$L_N(P)$$ | $$D_N^*(P)$$ | $$\binom{k+R}{R}$$ |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 12 | $$(3,2)$$ | 2 | 1 | 1 | 1 | 1 | 10 |
| 16 | $$(4,3)$$ | 3 | 1 | 1 | 5 | 3 | 10 |
| 16 | $$(5,4,3)$$ | 3 | 1 | 1 | 2 | 2 | 20 |

每例的 tail interval 大小分别只有 $$2,3,3$$，远小于 coefficient-vector
capacity。有限 resonance 完全可能存在。

矛盾只在

$$H\to\infty, \qquad k=O(\log N), \qquad H\gg(\log N)^R$$

时出现。因此此前

$$(g+2,g+1,g)$$

很快产生 refusal witness，不再只是某个 rounding choice 的偶然失败；它与一般
sparse-tail 容量不足一致。

## 12. Tool structural audit

继续扩展
[shell_sort_arithmetic_halver_search.py](../../tools/shell_sort_arithmetic_halver_search.py)。

没有扩大 block size、$$N$$ 搜索盒或 search depth。新增的
prefix-audit mode 接受

    N,H,A,C,G1,G2,...

其中 $$A,C$$ 可写成精确 rational strings。该 mode：

- 计算 $$C_N(P)$$ 与最大 closure hole；
- 用 position-poset subset DP 在 $$O(N2^N)$$ 时间精确计算 $$D_N^*(P)$$；
- 从最大 hole 增加临时 relation $$d\prec0$$，构造 prefix-fixed permutation；
- 检查该 witness 被每个 prefix gap 固定；
- 检查 composite 对 witness 为 no-op；
- 计算 exact tail interval；
- 计算每个 closure value 的最少 generator terms；
- 检查 bounded-length count 与 stars-and-bars capacity；
- 保留原 exact binary halver checker，但不再扩大搜索。

prefix audit 被明确限制在 $$N\le16$$，只用于结构回归，不充当一般证明。

工具 SHA-256：

    C7AA9C1BA7CB9067D07AAA8ADF3F20460188CC1EAFCFCC279844018AE40F9DFE

代表性 finite-block capacity audit：

    python -B tools\shell_sort_arithmetic_halver_search.py --prefix-audit 12,2,1,1,3,2 --prefix-audit 16,3,1,1,4,3 --prefix-audit 16,3,1,1,5,4,3

## 13. Exhaustive validation

完成三组相互独立的小规模核对。

### Radius–hole 与 witness

对全部 $$2\le N\le8$$ 和全部 prefix gap subsets，共 $$254$$ 个 sets：

- 用 subset DP 计算 exact $$D_N^*(P)$$；
- 独立枚举全部 prefix-fixed permutations 计算同一 maximum；
- 验证两者完全相等；
- 验证修正后的 lower bound 与 upper bound；
- 从每个正最大 hole 构造 fixed permutation；
- 验证该 witness 的 displacement 严格大于 $$L/2$$；
- 验证整个 prefix block 对它为 no-op。

### Composite common image

对全部 $$2\le N\le7$$ 的 permutations 与全部 prefix gap subsets，共检查

$$347{,}740$$

个 composite outputs；每个 output 都同时被全部 prefix gaps 固定。反向包含由
共同 fixed point 自身作为输入立即成立。

### Sparse-tail counting

对 $$N\le10$$ 的全部 prefix subsets、多个整数 scales 以及

$$A,c\in\left\{\frac12,1,\frac32,2\right\}$$

共检查 $$131{,}104$$ 个 parameter cases。其中 $$9{,}014$$ 个满足全部 counting
premises；每一例都验证：

$$|I_H|=H, \qquad I_H\subseteq C_N(P), \qquad \text{minimum representation length}\le R, \qquad H\le\binom{k+R}{R}.$$

这些穷举只验证实现和边界；一般结论来自第 4–9 节的解析证明。

## 14. 声明边界

本篇严格推出：

- cumulative image radius 与 maximum closure hole 的绝对常数等价；
- previous guards 的 worst-case 帮助完全由新共同像刻画；
- $$k$$ 个 $$\Omega(H)$$ generators 若把 image radius 压到 $$O(H)$$，必须满足
  $$H\le\binom{k+R}{R}$$；
- $$k=O(\log N)$$ 时，uniform $$O(H)$$ image radius 只能到 polylogarithmic
  scales；
- 原 scratch theorem 的 constant-width geometric uniform halver flags 不存在。

本篇没有推出：

- 所有 $$O(\log N)$$-pass Shellsort schedules 都有 superlinear lower bound；
- maximum displacement 大就自动意味着 moves 很大；
- closure genus、weighted hole mass 或 crossing occupancy 的新 lower bound；
- soft displacement tails 也不能收缩；
- 随机化或 adaptive gap models 失败。

特别地，一个 permutation 可以只有少数 elements displacement 很大，而总 moves
仍可能较小。本篇 obstruction 的力量与局限都来自 $$D(x)$$ 的 $$L^\infty$$
性质。

## 15. Rank-window stop point

未编号 scratch note 曾提出三个可能逃逸：

- interior-window expansion；
- cumulative expansion；
- previous-order guards。

本篇说明：只要目标仍是对全部 inputs 控制 maximum displacement，这三者都会被
共同像 retraction 压回 cumulative closure 的最大-hole tail，并受到同一个
bounded-length sum count 限制。

因此 uniform rank-window contraction 路线到此停止，不再扩大 arithmetic-halver
search。若以后继续，必须明确改变状态量，例如研究

$$\mathcal T_H(x) = \mathrm{card}\{v:|\mathrm{pos}_x(v)-v|>H\}$$

或

$$\mathcal F_H(x) = \sum_v \bigl(|\mathrm{pos}_x(v)-v|-H\bigr)_+.$$

这些 soft-window quantities 允许少数 stubborn elements 保持远 displacement，
不受本篇 maximum-image-radius argument 直接排除。但本篇不启动该新路线。

## 16. 结论

对任意 prefix $$P$$，共同像中的 worst-case rank displacement 满足

$$\boxed{ D_N^*(P) = \Theta(L_N(P)). }$$

若 $$P$$ 含 $$k$$ 个 gaps、每个至少为 $$cH$$，并且
$$(2A+1)H<N$$，则

$$\boxed{ D_N^*(P)\le AH \Longrightarrow H \le \binom{ k+\left\lfloor(2A+1)/c\right\rfloor }{ \left\lfloor(2A+1)/c\right\rfloor }. }$$

所以 $$k=O(\log N)$$ 时只能有

$$H\le(\log N)^{O(1)}.$$

这与 geometric flag 必须经过 $$H=\Theta(N^\alpha)$$ 的内部层矛盾。最终得到

$$\boxed{ \text{constant-width multiscale arithmetic rank halvers 不存在。} }$$

该结论是参数化 fixed-point obstruction，不依赖 finite checker 成败，也不允许
previous guards、interior expansion 或 nonlinear binary execution 逃逸。
