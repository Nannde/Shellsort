# 下一正向候选：增长基数完整网格加全 odd-router ladder

2026-10-11。Root 构造性接§327。**当前状态：此候选已由完整前缀实际反例排除。**
详见 scratch-root-radix-router-prefix-counter.md。本文保留明确fixedlegalword、
matching-target mandatorybudget和原惰性入口类被cheaply消解的正确源类证明，
这些局部事实不能升级为全输入smallcost theorem。新增未Lean验证。

## 1. 同一个固定word，全部N

令H_N=ceil(log2N)，d_N=max(1,min(floor((log2(max(2,H_N)))²),floor(H_N/2)))，
b_N=2^d_N+1。定义descending DISTINCT union word

    Q_N=sortdescending({2^a b_N^j<N} union {2^a-1<N:a>=1})。

所有gaps预先固定、包含1，因此标准insertion排序全部inputs。每个gridgap一次，
每个oddrouter一次，交错按numericdescending，不能在actualinput上改Q。
不是§327覆盖的word：routers< b_N不在<2,b_N>，真正打破旧惰性源。

由于logb_N=(lnlnN)²/ln2+O(lnlnN)，§327的uniformtrianglebudget给

    B_N(Q_N)=(1/2+o(1)) N(lnN/lnlnN)²。

Addedrouters最多H_N个，每个scan<=N，所以extra<=NH_N为低阶。
这是mandatory budget，不是worstcomparisons upper；全输入moves仍未bound。

## 2. Uniform解决整个旧Fix2/Fixb入口类，而不只是一个witness

TakeANY x in Fix(2) intersect Fix(b_N)。全部passes保2/bsortedness。
Gridnonunitgap要么even要么>=b的odd，因此属于<2,b>，全程moves0。
Routerq=2^a-1>=b同样inert。只有a<=d_N的routers可能active，总数d_N。

首个active q=2^d-1，oldb=2^d+1满足3q>=b、3q-b even>=0；因此2q/3q都
已sorted（q>=N时vacuous可删除）。以后activeoddrouters相邻p=2q+1，
3q-p=q-1 even>=0，oldp与2sortedness同样强迫3qsorted。
Virtualtopvacuous/b>=N边界也含：任何实际首activeq之前大的q若>=N则vacuous，
3q>=N或能由oldb+2生成。

每个active q-chain局部2/3sorted，actual inversions只有不相交adjacentmatching，
故W_q<=floor(N/2)。同一个x整个Q的uniform费用为

    W_Q(x)<=d_N floor(N/2)=O(N(lnlnN)²)，
    C_Q(x)<=B_N(Q_N)+d_N floor(N/2)
            =(1/2+o(1)) N(lnN/lnlnN)²。

这些只是入口class Fix2∩Fixb 的结论，不能把首gap2免费执行来制造它；
从arbitraryinputs建立该class会至少有quadratic firstgap2费用。
Q_N是fullword但arbitraryinput不在此class时，grid本身可多move、routers可多move，
上述matchingproof的2sortedness不适用。

## 3. 原globalgate及现在的否定结论

Q_N的mandatorybudget已经是Poonenmatching阶，old§327inertsourceclass全部被
uniformcheaplyrouter消解，所以不能再拿原Fix2/Fixb source原样排此candidate。
必须沿ONEarbitrary initializedinput与全部grid/routerinterleavings估计实际W/E_Q。
Goalrequiredgate是max_xE_(Q_N)(x)=O(B_N)，或构造sameinput使W/B发散的analytic族。
用§325jointendpointenergy/§326admissionclocks/§323signedstars均可，但不得各stage
freshsource或忽略已付prefix。数字实验只能找structure，不作asymptoticupper。
该gate现已由同一个prefixfixedaffineblocksource否定：每block同时Fix2q/2q-1，
blocksize2q²<b，所有earliergrid/routerpasses真正inert，targetq≈sqrtb的实际
移动数Omega(Nsqrtb)压过上述mandatorybudget。原源类upper正确，但不同source
利用lower-scalegap缺口；不能继续把这个Q_N当未排除的matchingcandidate。
