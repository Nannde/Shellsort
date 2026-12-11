# §475 生成元 (2q-1) 的同源实际净节省

本节研究 §424 的同一 q-major 输入，但把新生成元从 (q+1) 改为

\[
g=2q-1.
\tag{475.0a}
\]

设 (t\ge1, q\ge2t, L=2t, N=Lq, H=tq)，输入为

\[
x_{kq+r}=L(q-1-r)+k,
\qquad 0\le k<L,\ 0\le r<q.
\tag{475.aux2}
\]

它是一个排列并且 q-held。令 (B_q=\{H+r:1\le r<q\}) 为 q 的通用
首窗口基，令 (B_{q,g}) 为保留 (q,g) 后的首窗口孔洞。

### 精确实际费用

对 gap (g=2q-1)，任意有效 lag 写成 (ag)。因为 (q\ge2t)，
在一条 g-chain 中至多发生一次 residue wrap。对 (1\le a\le t)，
一个起点 (i=kq+r) 产生逆序，当且仅当 (r<a)，此时

\[
0\le k\le 2t-2a,
\tag{475.0c}
\]

所以第 (a) 个 lag 的逆序数为 (a(2t-2a+1))。不存在更大的有效 lag，
从而实际移动数为

\[
W_g=\sum_{a=1}^{t}a(2t-2a+1)
    =\frac{t(t+1)(2t+1)}6.
\tag{475.1}
\]

所有 (g)-chain 都非空；其中恰有 (2t-1) 条出现一次新最低点，
其余 chain 没有新最低点。于是记录恒等式给出比较数

\[
C_g=W_g+N-g-(2t-1)
    =W_g+2tq-2q-2t+2.
\tag{475.2}
\]

### 精确 Apéry 删除量

在 residue (r\in\{1,\ldots,q-1\}) 上，(H+r=tq+r) 被
\(\langle q,2q-1\rangle\) 表示，当且仅当存在
\(u=q-r\) 满足

\[
u(2q-1)\le tq+r
\iff 2u\le t+1.
\tag{475.0d}
\]

令 (h=\lfloor(t+1)/2\rfloor)。被新生成元表示、因而从 q-only
孔洞基中删除的代表恰为

\[
r=q-u,\qquad 1\le u\le h,
\tag{475.aux1}
\]

故语义首窗口扫描节省为

\[
D_{2q-1}
 =\sum_{u=1}^{h}\bigl(N-(H+q-u)\bigr)
 =h(t-1)q+\frac{h(h+1)}2.
\tag{475.3}
\]

### 结论：实际净费可为负

在同一输入、同一首窗口下，新增 (g) 后的局部比较差为

\[
\Delta_{2q-1}=C_g-D_{2q-1}
 =\frac{t(t+1)(2t+1)}6+2tq-2q-2t+2
   -h(t-1)q-\frac{h(h+1)}2.
\tag{475.4}
\]

取 (q=2t) 时，(h=\lfloor(t+1)/2\rfloor)，有

\[
\Delta_{2q-1}=-\frac23t^3+O(t^2)<0
\tag{475.0f}
\]

对充分大的 (t)。因此“每个新生成元都必须支付一个正的实际净费”
不能作为 unrestricted schedule 的下界接口。§424 的 (q+1) 正净费
结论仍然成立，但它不能外推到 (2q-1)；§423 的 Apéry 边际恒等式
本身没有错误，错误在于把语义扫描节省当作所有生成元的同号实际代价。

该结论只是一族同源输入上的局部实际比较结论，尚未给出完整排序的
全局上界或下界；后续必须把 (g)-pass 的输出与后续 block stitching
一起耦合。

未 Lean 验证。

| verifier/source | SHA-256 |
|---|---|
| verify_root_long_generator_net_saving.py | f042d025ac7cd2d902be5dc8a4a5c66f6c0a234e39ce21db09f6fae41d6f8459 |
| scratch-root-long-generator-net-saving-audit.json | 174dee0b649d5c91b77b716e8e6a701a18d2a658d9a7cd9b9a89b3083f0676a6 |
