# Scratch: rank--residue Haar--Carleson lifting

状态：full-permutation multilevel congestion laboratory，不是上界定理，不是 Report 83。
本文的目标是把 binary actual-orbit Carleson potential 提升到 permutation，同时避免对
$n-1$ 个 rank thresholds 机械求和。

## 1. Why all thresholds overpay

把 ranks 写成 $0,\ldots,n-1$。对 threshold $t$ 定义

\[
b_t(x)=\mathbf 1_{\{x>t\}}.
\tag{1.1}
\]

一次 elementary gap swap 交换 inversion $x>y$时，它在恰好 $x-y$ 个 thresholds
$t\in\{y,ldots,x-1\}$ 上是 successful binary swap。因此

\[
\sum_{t=0}^{n-2}C^{01}_t
=
\sum_{\text{actual swaps }(x,y)}(x-y).
\tag{1.2}
\]

左边控制的是 rank-distance weighted swaps，而不是 actual move count。即使每个
threshold 都有一个很好的 binary bound，直接求和仍可能多付一个 rank-scale 因子。

## 2. Exact orthogonal rank decomposition of every swap

令

\[
\mathcal H_{\rm rank}=\ell^2(\{0,\ldots,n-1\})
\tag{2.1}
\]

采用 counting inner product，并取任意一组实标准正交基

\[
\phi_0,\phi_1,ldots,phi_{n-1},
\qquad
\phi_0\equiv n^{-1/2}.
\tag{2.2}
\]

其余 $n-1$ 个基向量可取为任意 binary interval tree 上的不等长度 discrete Haar
functions；下面的恒等式完全不依赖 $n$ 是 2 的幂。

对两个 ranks $x\ne y$，Parseval 给出

\[
\sum_{I=0}^{n-1}
\bigl(\phi_I(x)-\phi_I(y)\bigr)^2
=
\|\delta_x-\delta_y\|_2^2
=2.
\tag{2.3}
\]

常数坐标 $\phi_0$ 的差为零，所以每一次 actual elementary gap swap都有 exact
rank-Haar charge

\[
\boxed{
1
=
\frac12
\sum_{I\ne0}
\bigl(\phi_I(x)-\phi_I(y)\bigr)^2.
}
\tag{2.4}
\]

对一趟或整条实际轨道中的 swaps 求和，得到

\[
\boxed{
C_{\rm move}(\pi;\omega)
=
\frac12
\sum_{I\ne0}
\mathcal A_I(\pi;\omega),
}
\tag{2.5}
\]

其中 rank-coordinate action 定义为

\[
\mathcal A_I(\pi;\omega)
:=
\sum_{\text{actual swaps }(x,y)}
\bigl(\phi_I(x)-\phi_I(y)\bigr)^2.
\tag{2.6}
\]

(2.5) 没有 logarithmic loss、threshold multiplicity 或不同 inputs 的 maxima。它是同一
permutation actual orbit 上的 exact nonnegative decomposition。

## 3. Relation to thresholds

若 $I=[a,b)$ 是偶长 dyadic rank interval，$m=(a+b)/2$，取

\[
\phi_I
=
|I|^{-1/2}
\bigl(\mathbf 1_{[a,m)}-\mathbf 1_{[m,b)}\bigr).
\tag{3.1}
\]

则它可以写成三个 cumulative thresholds 的二阶差分：

\[
\boxed{
\phi_I(x)
=
|I|^{-1/2}
\bigl(
b_{a-1}(x)-2b_{m-1}(x)+b_{b-1}(x)
\bigr),
}
\tag{3.2}
\]

其中 $b_{-1}\equiv1$，$b_{n-1}\equiv0$，端点常数在差分中不影响 (2.4)。

(3.2) 说明 rank-Haar coordinate 仍由 zero--one lower-set observables 生成，但不能对
三个 thresholds 分别取绝对值再用三角不等式；那会丢掉二阶差分的
cancellation，并重新引入 multilevel overcount。

## 4. Tensor rank--residue coordinates

对每个 checkpoint $j$ 与 rank Haar coordinate $I$，需要定义一个 centered
residue-height vector

\[
U_{j,I}\in
\mathcal H_{\rm pos}
\otimes
\operatorname{span}\{\phi_I\},
\qquad
\mathcal H_{\rm pos}=\ell^2(\mathbb Z/D\mathbb Z),
\tag{4.1}
\]

使得 binary threshold vectors是 $I$ 方向的 cumulative sums，而 permutation swap action由
$\|U_{j,I}\|_2^2$ 的 Abel-weighted square function支付。位置侧仍有 divisor-atom 正交分解

\[
U_{j,I}
=
\sum_{r\mid D}
P_{\mathcal A_r}^{\rm pos}U_{j,I}.
\tag{4.2}
\]

因此候选全局量的形式必须是二参数 occupation

\[
\boxed{
\mathfrak C(\pi;\omega)
=
\sum_{I\ne0}
\sum_{r<D}
\sum_{[a,b]}
\tau_{a,r}
\mathsf B_{a,r,I},
}
\tag{4.3}
\]

而不是先对每个 threshold 独立证明 scalar Carleson bound 后再求和。

## 5. Exact theorem interface still missing

(2.5) 已经解决“rank levels 如何不重复计数 actual moves”，但 (4.3) 还不是
定理，因为 Haar functions 对 rank 不单调。一次 $h$-sort 后，binary threshold
profile在每条 $h$-chain 上只有一个 jump；Haar profile则是

\[
0,\quad +|I|^{-1/2},\quad -|I|^{-1/2},\quad0
\tag{5.1}
\]

的至多三跳 profile。现有 binary zero-height Abel identity不能直接套用。

下一个合格引理必须二选一：

### Vector-valued positive route

构造一个对至多三跳 chain profiles 成立的 exact pass identity，并证明

\[
\sum_{I\ne0}\mathcal A_I
\lesssim
\mathfrak C(\pi;\omega)+O(n\,\#\omega).
\tag{5.2}
\]

所有 rank coordinates 必须在同一 inequality 中使用 Parseval，不得逐 $I$ 取 supremum。

### Counterexample route

证明不存在只依赖 three-jump height energy 的 uniform vector-valued Bellman/
Carleson inequality；反例必须在同一 permutation orbit 上使 (2.5) 与任何候选
(4.3) 分离，不能只证某个 Haar coordinate 非单调。

## 6. Immediate exact checks

任何后续 checker 至少应对小 $n$ 核对：

1. 每个 elementary inversion swap 的 (2.4)；
2. 整条 Shellsort orbit 的 (2.5)；
3. 不等长度 Haar tree 在任意 $n$ 上的 completeness；
4. (3.2) 与相同 orbit 上的 three-threshold cancellation；
5. 不得把 rank-distance weighted identity (1.2) 误当 actual moves。

## 7. Exact rank-LCA ledger

Orthogonal identity (2.5) 精确解决了计数，但 signed Haar coordinate 不是自治的
sorting observable。存在另一个同样 zero-overpayment、且与 stable gap-sort 严格兼容的
rank-tree decomposition。

取任意 ordered binary interval tree $T_n$，其 leaves 按 rank $0,\ldots,n-1$ 排列。
每个 internal node $v$ 对应

\[
I_v=[\ell_v,u_v),
\qquad
L_v=[\ell_v,m_v),
\qquad
R_v=[m_v,u_v).
\tag{7.1}
\]

对一趟开始时的 permutation $x$，定义

\[
\kappa_{h,v}(x)
=
\#\left\{
i<k:
i\equiv k\pmod h,
x_i\in R_v,
x_k\in L_v
\right\}.
\tag{7.2}
\]

任意 same-$h$-chain inversion $a>b$ 在 rank tree中有唯一 lowest common ancestor
$v$，并且 $a\in R_v,b\in L_v$。因此

\[
\boxed{
\kappa_h(x)
=
\sum_{v\in T_n^\circ}\kappa_{h,v}(x).
}
\tag{7.3}
\]

对 actual orbit $x^{(j)}=F_{h_j}x^{(j-1)}$ 再求和，得

\[
\boxed{
C_{\rm move}(x;\omega)
=
\sum_j
\sum_{v\in T_n^\circ}
\kappa_{h_j,v}(x^{(j-1)}).
}
\tag{7.4}
\]

每个 successful move 恰好被一个 rank node 收费一次。

## 8. Four ordered regions are minimal for monotone pointwise rank quotients

对 node $v$ 定义单调 four-color quotient

\[
q_v(r)
=
\begin{cases}
0,&r<\ell_v,\\
1,&r\in L_v,\\
2,&r\in R_v,\\
3,&r\ge u_v.
\end{cases}
\tag{8.1}
\]

因为 $q_v$ 非降，stable sorting 与它严格交换：

\[
\boxed{
q_v(F_hx)=F_h(q_v(x)).
}
\tag{8.2}
\]

$\kappa_{h,v}(x)$ 正是 four-color word $q_v(x)$ 的 same-$h$-chain `2-before-1`
pairs 数。所以 (7.4) 是 actual-orbit quotient，不是虚构的 filtered subsequence。

不能把 colors $0$ 与 $3$ 合并为一个 neutral state。最小显式反例取

\[
n=8,
\quad
I_v=[2,4),
\quad
L_v=\{2\},
\quad
R_v=\{3\},
\quad
h=4,
\tag{8.3}
\]

\[
x=(2,1,0,5,4,3,6,7),
\qquad
y=(2,4,0,5,1,3,6,7).
\tag{8.4}
\]

两者在 `left/right/outside-neutral` 三符号下有相同 word

\[
(L,N,N,N,N,R,N,N).
\tag{8.5}
\]

但 $F_4x=x$，而

\[
F_4y=(1,3,0,5,2,4,6,7),
\tag{8.6}
\]

后者的投影变成 $(N,R,N,N,L,N,N,N)$。因此 signed-Haar/neutral 状态不自治；
below 与 above 对 active interval 的 transport 方向不同。

严格的 minimality 声明限定在以下 class：quotient 逐位置地只依赖 rank 属于哪个连续
region，必须精确保留 left/right membership，并且与 stable sorting 通过单调 rank
map 交换。在该 class 中，left/right 不能合并，below 不能与 left 合并，above
不能与 right 合并，而上述反例又否定 below/above 合并；因此四个 ordered
regions 最小。

这不排除带额外 memory 的三状态机、非逐位置 encoding，或其他不属于上述 class
的压缩。对一般动力学，准确结论只是：不能在无其他信息时把 below 与 above
折成同一 neutral symbol。

## 9. Rank-tree Carleson target

对 frozen schedule $\omega_L$ 与它的 actual orbit，定义

\[
\mu_x(v)
:=
\sum_j\kappa_{h_j,v}(x^{(j-1)}).
\tag{9.1}
\]

一个可直接被 finite actual-orbit computation 证伪的 full-permutation target 是

\[
\boxed{
\exists C<\infty
\quad
\forall L,x,v,
\qquad
\sum_{\substack{u\in T_n^\circ\\I_u\subseteq I_v}}
\mu_x(u)
\le
C|I_v|L.
}
\tag{RC}
\]

左边恰好是整条 schedule 中两个 endpoint ranks 都属于 $I_v$ 的全部 successful
moves。对 root $I_v=[0,n)$，(RC) 立即给出

\[
C_{\rm move}(x;\omega_L)
\le
CnL.
\tag{9.2}
\]

(RC) 比最终 root bound 强，所以若它失败，仍需判断反例是否同时否定 root
bound。但优先检查全部 nodes 能直接定位哪一个 rank scale 破坏 packing。

若为 four-color node 构造 residue/episode energy $\mathcal E_{j,v}$，真正需要的是

\[
\sum_{u\subseteq v}
\sum_j w_j\mathcal E_{j,u}
\le
C|I_v|L,
\tag{9.3}
\]

而不是对每个 node 分别证明 $O(nL)$。Node boundary allowance 最多应为
$O(|I_v|)$；因为 balanced tree 上

\[
\sum_v|I_v|=\Theta(n\log n)=\Theta(nL),
\tag{9.4}
\]

而每 node 支付 $O(n)$ 会再次退化为 quadratic bound。

## 10. Current route decision

因此 M4 的最小严格路线现为

\[
\boxed{
\text{four-color rank-LCA orbit}
\longrightarrow
\text{local residue episode energy}
\longrightarrow
\text{rank-tree Carleson packing}.
}
\tag{10.1}
\]

Orthogonal Haar identity (2.5) 仍是 zero-overpayment 的全局 square-function 坐标；但若需要
一个逐 node 自治的实际轨道，必须用 (8.1) 的 four-color quotient。两者不可
混同：Haar 给 Parseval accounting，four colors 给 sorting dynamics。

## 11. Exact four-color Bellman birth--death law

固定 node $v$，将 four colors记为

\[
0=\text{below},
\quad
1=\text{left},
\quad
2=\text{right},
\quad
3=\text{above}.
\tag{11.1}
\]

对 four-color word $z$ 定义全局 node inversion potential

\[
J_v(z)
=
\#\{i<k:z_i=2, z_k=1\}.
\tag{11.2}
\]

考虑一次 elementary gap swap：物理位置 $i<j$ 上的 colors $a>b$ 交换。令

\[
L_{ij}=\#\{i<k<j:z_k=1\},
\qquad
R_{ij}=\#\{i<k<j:z_k=2\},
\tag{11.3}
\]

并记 $r(c)=\mathbf1_{\{c=2\}}$、$\ell(c)=\mathbf1_{\{c=1\}}$。只有端点对及
它们与 open interval $(i,j)$ 中位置的 pairs 会变化，直接展开得 exact law

\[
\boxed{
\begin{aligned}
J_v(z)-J_v(z^{\rm swap})
={}&r(a)\ell(b)-r(b)\ell(a)
\\
&+[r(a)-r(b)]L_{ij}
+[\ell(b)-\ell(a)]R_{ij}.
\end{aligned}
}
\tag{11.4}
\]

对六种可能的 descending color pairs，(11.4) 化为

\[
\begin{array}{c|c}
(a,b)&J_v(z)-J_v(z^{\rm swap})\\
\hline
(3,2)&-L_{ij}\\
(3,1)&+R_{ij}\\
(3,0)&0\\
(2,1)&1+L_{ij}+R_{ij}\\
(2,0)&+L_{ij}\\
(1,0)&-R_{ij}.
\end{array}
\tag{11.5}
\]

其中 $(2,1)$ 恰好是 LCA ledger 向 node $v$ 收费的 swaps。唯一会增加
$J_v$ 的是

- $(3,2)$ swap跨过中间的 left colors；
- $(1,0)$ swap跨过中间的 right colors。

定义整条 actual orbit 对 node $v$ 的 boundary birth

\[
\mathcal B_v
=
\sum_{(3,2)\text{ swaps}}L_{ij}
+
\sum_{(1,0)\text{ swaps}}R_{ij}.
\tag{11.6}
\]

把 (11.5) 对整条轨道求和，其他正号项全部丢掉，得

\[
\boxed{
\mu_x(v)
\le
J_v(q_v(x^{(0)}))
+
\mathcal B_v.
}
\tag{11.7}
\]

(11.7) 不是目标上界：对 reverse input，初始 $J_v$ 仍可很大。它的作用是
精确识别 multilevel congestion 的来源：一个 ancestor-boundary swap 可以向若干 descendant
nodes 注入新的 left--right inversions。因此 (RC) 的核心不是再为每个 node证明
pointwise potential bound，而是证明

\[
\sum_{u\subseteq v}\mathcal B_u
\tag{11.8}
\]

能由 ancestor moves 的 long-jump progress、rank-interval capacity 或 residue-time dissipation 在整棵子树上
一次性支付。这是 rank-tree Carleson theorem 真正需要控制的 birth term。

## 12. Exact subtree-boundary birth of one actual swap

第 11 节把 boundary birth 定义成逐 node 的量。本节先固定一次 actual elementary
gap swap，并把它对**全部** rank-tree nodes 的 birth 精确求和。结果表明没有隐藏的
tree-depth multiplicity；但它也给出一个尖锐反例：birth 不能由被交换 ranks 的距离或
LCA depth 支付。

设物理位置 $i<j$ 上的 ranks

\[
A=x_i>B=x_j
\tag{12.1}
\]

发生交换，并令

\[
w=\operatorname{LCA}_T(A,B),
\qquad
I_w=[\ell_w,u_w),
\qquad
L_w=[\ell_w,m_w),
\qquad
R_w=[m_w,u_w).
\tag{12.2}
\]

于是 $B\in L_w$、$A\in R_w$。记 open physical interval 中 rank 为 $C=x_k$ 的
positions集合为 $i<k<j$。这次 swap 对 node $u$ 的 boundary birth contribution记为

\[
b_u(A,B;i,j)
=
\mathbf1_{(q_u(A),q_u(B))=(3,2)}L_{ij}^{(u)}
+
\mathbf1_{(q_u(A),q_u(B))=(1,0)}R_{ij}^{(u)}.
\tag{12.3}
\]

这里 $L_{ij}^{(u)},R_{ij}^{(u)}$ 是 (11.3) 在 node $u$ 的计数。

### 12.1 Exact outer-tail formula

有逐 swap 恒等式

\[
\boxed{
\sum_{u\in T_n^\circ} b_u(A,B;i,j)
=
\#\left\{
i<k<j:
x_k\in[\ell_w,B)\cup(A,u_w)
\right\}.
}
\tag{12.4}
\]

证明只需交换求和次序。若某个中间 rank $C$ 贡献 $(3,2)$ birth，则
$C<B$，并且相应 node 必为唯一的

\[
u=\operatorname{LCA}_T(B,C).
\tag{12.5}
\]

条件 $A$ 在 $u$ 的 above 区恰好说 $u$ 严格位于 $w$ 的 $B$-side subtree；这等价于
$C\in[\ell_w,B)$。反过来，每个这样的 $C$ 在 (12.5) 的唯一 node贡献一次。
同理，$(1,0)$ birth 与

\[
C\in(A,u_w),
\qquad
u=\operatorname{LCA}_T(A,C)
\tag{12.6}
\]

一一对应。两类 rank tails不交，所以得到 (12.4)。特别地，每个 open-interval
position至多向一个 descendant node注入一单位 birth，而不是沿整条 ancestor chain重复注入。

式 (12.4) 立即给出两个同时 sharp 的上界：

\[
\boxed{
\sum_u b_u(A,B;i,j)
\le
\min\left\{
j-i-1,
\ |I_w|-(A-B+1)
\right\}.
}
\tag{12.7}
\]

第二项正是 $I_w$ 中 rank interval $[B,A]$ 之外的两个 tail capacities。

### 12.2 The birth is already present in the LCA-node death

在 node $w$，当前 swap的 colors恰为 $(2,1)$。由 (11.5)，它使 $J_w$ 减少

\[
d_w(A,B;i,j)
=
1+
\#\{i<k<j:x_k\in I_w\}.
\tag{12.8}
\]

把 $I_w$ 中的中间 ranks分成 outer tails 与 $B<x_k<A$ 两部分，(12.4) 给出更精确的
hierarchical flux identity

\[
\boxed{
d_w
=
1+
\sum_u b_u(A,B;i,j)
+
\#\{i<k<j:B<x_k<A\}.
}
\tag{12.9}
\]

所以一次 swap 的全部 descendant births 可以由同一次 swap 在 rank-LCA node 的 Bellman
death支付，且至少还剩 endpoint unit。这个结论是局部的 tree-flux conservation；它本身
不是 (RC)，因为 $J_w$ 可以在更早的 boundary swaps 中重新出生，而初始 subtree inversion
capacity也可为 $\Theta(|I_w|^2)$。

### 12.3 Sharp obstruction to rank-distance or depth charging

取 balanced rank tree on $\{0,1,2,3\}$，并在 gap-$3$ pass开始时令

\[
x=(2,0,3,1).
\tag{12.10}
\]

唯一 gap-$3$ chain交换 positions $0,3$ 上的 $A=2>B=1$。其 rank distance只有
$A-B=1$，rank LCA却是 root $w=[0,4)$。两个中间 ranks分别为 $0$ 与 $3$：

- $C=0$ 在 node $[0,2)$ 产生一次 $(3,2)$ birth；
- $C=3$ 在 node $[2,4)$ 产生一次 $(1,0)$ birth。

故

\[
\sum_u b_u=2=j-i-1=|I_w|-(A-B+1),
\tag{12.11}
\]

两个 (12.7) bounds同时取等。

该例可任意放大。对偶数 $n$，取 root split at $n/2$，令

\[
A=n/2,
\qquad
B=n/2-1,
\tag{12.12}
\]

把它们放在 positions $0,n-1$，并把其余 $n-2$ 个 ranks全部放在 open interval；gap
$n-1$ pass执行这一次 actual swap。所有中间 ranks都落在 (12.4) 的两个 outer tails，故

\[
A-B=1,
\qquad
\operatorname{depth}(w)=0,
\qquad
\sum_u b_u=n-2.
\tag{12.13}
\]

因此不存在只依赖 rank distance $A-B$ 或 LCA depth 的 uniform boundary-birth upper。
即使使用 remaining tree height，也只能给出与 $|I_w|$ 同阶、对 depth 指数级的 bound。
物理位置跨度确实逐 swap支付 birth，因为 (12.7) 给

\[
\sum_u b_u\le j-i-1=h-1
\tag{12.14}
\]

for an elementary gap-$h$ swap；但沿 orbit机械求和会得到
$\sum_j(h_j-1)\kappa_{h_j}$，这正是尚未受 actual move budget控制的 distance-weighted
quantity，不能作为 $O(nL)$ Carleson theorem 的闭合证明。

### 12.4 Route consequence

(12.9) 把 M4 的 boundary问题从“一个 swap是否沿很多 rank levels重复制造 birth”中解放
出来：答案是否定的，每个中间 position只命中一个 descendant node。真正剩余的是跨时间的
hierarchical recycling：ancestor $J_w$ 的 death可以下放成 descendant birth，后续 boundary
swaps又可把这些 node potentials重新注入其他子树。

因此下一步若走正向，应该寻找一个同时对 rank-tree flux 与 residue-time dissipation加权的
stopping-time/Carleson inequality；不能按单次 swap再乘 rank distance、tree depth或 gap
长度。当前 (RC) 尚未被 (12.10)--(12.13) 否定，因为它约束的是 frozen schedule上整条
subtree move occupation，而不是未加权的单次 boundary birth。
