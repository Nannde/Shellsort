"""Fixed odd-window recursive sweep, with real parent and conductor checks.
Pure input-independent constructor. No fee upper is asserted.
"""
from importlib.util import spec_from_file_location,module_from_spec
S=spec_from_file_location('H','scratch-route-entropy-fee-continuation-firstband-hard.py')
H=module_from_spec(S);S.loader.exec_module(H)


def build(d,R,orientation='gray'):
    assert d>=1 and d&(d-1)==0 and (d==1 or R%d==1)
    if d==1:return dict(word=(),conductor=0,apery=(0,),phases=())
    child=build(d//2,R,orientation)
    word=[2*g for g in child['word']]
    w=[r*R for r in range(d)]
    def acquire(g):
        nonlocal w
        assert 2*g>=w[(2*g)%d] and 3*g>=w[(3*g)%d]
        w=[min(w[r],g+w[(r-g)%d]) for r in range(d)]
    for g in word:acquire(g)
    C=child['conductor'];K=max(C,R)
    odds=[g for g in range(K,K+d) if g%2]
    if orientation=='gray':
        priority={r:i for i,r in enumerate(H.gray(d))}
        odds.sort(key=lambda g:priority[g%d])
    elif orientation=='reverse':
        priority={r:i for i,r in enumerate(H.gray(d))}
        odds.sort(key=lambda g:priority[g%d],reverse=True)
    elif orientation=='asc':pass
    elif orientation=='desc':odds.reverse()
    else:raise ValueError(orientation)
    start=len(word)
    for g in odds:
        if g>=w[g%d]:continue
        acquire(g);word.append(g)
    c=max(w)-d+1
    assert c<=R+max(C,R)
    return dict(word=tuple(word),conductor=c,apery=tuple(w),
                phases=child['phases']+((d,start,len(word),K),))


def run(q):
    source=H.hard_source(q)
    out=[]
    for mode in ('gray','reverse','asc','desc'):
        B=build(q,q+1,mode);v=source;W=0;phase=[]
        for d,a,b,K in B['phases']:
            # Earlier phases have been lifted at every ancestor.
            factor=q//d;f=0
            for g in B['word'][a:b]:
                v,events=H.matching(v,g);f+=len(events)
            W+=f;phase.append(f/q)
        # phase indices are shared by all parent lifts, so word intervals
        # are exact even though K is in the local recursive coordinate.
        assert all(H.held(v,g) for g in range(B['conductor'],B['conductor']+q))
        out.append(dict(order=mode,passes=len(B['word']),conductor=B['conductor'],rho=W/q,phases=phase))
    print(dict(q=q,source='same genuine firstband-hard',results=out),flush=True)


if __name__=='__main__':
    import sys
    for q in map(int,sys.argv[1:] or ['16','32','64','128','256','512','1024']):run(q)
