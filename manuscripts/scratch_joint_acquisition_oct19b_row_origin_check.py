"""Fresh literal row-order Pratt check with true parent precedence."""
from math import log
from random import Random
from scratch_joint_acquisition_oct19b_pair_population import smooth

rng=Random(61019101)
histories=intervals=rows=moves=external=0
for n in (16,32,64,128,256):
    hs=smooth(6*n)
    def factors(h):
        a=b=0
        while h%2==0:a+=1;h//=2
        while h%3==0:b+=1;h//=3
        assert h==1
        return b,a
    hs.sort(key=factors,reverse=True)
    for trial in range(12):
        initial=list(range(n));rng.shuffle(initial)
        for lo,hi in ((0,n),(n//3,n//3+2),(n//4,3*n//4),(0,n//2)):
            a=initial[:];current=None;supports={};row_moves=0;k=hi-lo
            for h in hs:
                if h>=n:continue
                b,_=factors(h)
                if b!=current:
                    if current is not None:
                        assert 2*log(2)*row_moves<=k*log(k)+1e-8
                    current=b;row_moves=0;rows+=1
                    supports={p:{v} for p,v in enumerate(a) if lo<=v<hi}
                touched=set()
                for i in range(h,n):
                    j=i
                    while j>=h and a[j-h]>a[j]:
                        p,q=j-h,j
                        assert p not in touched and q not in touched
                        touched.update((p,q))
                        sp,sq=supports.pop(p,None),supports.pop(q,None)
                        if sp is not None and sq is not None:
                            assert sp.isdisjoint(sq)
                            supports[p]=supports[q]=sp|sq
                            moves+=1;row_moves+=1
                        elif sp is not None:supports[q]=sp;external+=1
                        elif sq is not None:supports[p]=sq;external+=1
                        a[p],a[q]=a[q],a[p];j-=h
                assert set(supports)=={p for p,v in enumerate(a) if lo<=v<hi}
                phi=sum(log(len(s)) for s in supports.values())
                assert 2*log(2)*row_moves<=phi+1e-8
                assert phi<=k*log(k)+1e-8
            assert a==list(range(n))
            intervals+=1
        histories+=1
print(dict(actual_histories=histories,original_subsets=intervals,
           actual_rows=rows,internal_moves=moves,external_transports=external))
