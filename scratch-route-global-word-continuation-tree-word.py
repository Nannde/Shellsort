"""Eligibility-aware global gap-tree constructor. Pure mutable research API.

The resulting fixed word is independent of the ordinary input. Each chosen
gap is a current fundamental hole, so every actual pass is genuinely paid
matching; the q/q+1 entry acquisition is a separate obligation.
"""
def tree_key(g,cap,breadth_first=False):
    lo,hi,key,depth=0,cap,0,0
    while True:
        mid=(lo+hi)//2
        if g==mid:break
        if g<mid: key+=1;hi=mid
        else:key+=mid-lo;lo=mid
        depth+=1
    return depth*cap+g if breadth_first else key

def build(q,exponent=1.35,breadth_first=False):
    if q<2:raise ValueError('q>=2')
    w=[r*(q+1) for r in range(q)];c=q*(q-1)
    cap=1
    while cap<=c:cap*=2
    priority=sorted(range(1,c),key=lambda g:tree_key(g,cap,breadth_first))
    word=[];trace=[]
    while c>q**exponent:
        g=next(g for g in priority if g<c and g<w[g%q]
               and 2*g>=w[2*g%q] and 3*g>=w[3*g%q])
        before=c
        w=[min(w[r],g+w[(r-g)%q]) for r in range(q)]
        c=max(w)-q+1;word.append(g)
        trace.append((g,before,c))
    return dict(q=q,word=tuple(word),apery=tuple(w),conductor=c,trace=tuple(trace),
                scope='actual fixed fundamental-hole prefix, no asymptotic move certificate')

if __name__=='__main__':
    for q in (8,16,32,64,128):
        d=build(q)
        print(dict(q=q,passes=len(d['word']),conductor=d['conductor'],word=d['word']),flush=True)
