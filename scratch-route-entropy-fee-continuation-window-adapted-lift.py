"""Aligned-block adapted Gray hard ranks at the FULL actual odd entry.
Uses transport's public true periodic numeric completion, no frozen verifier.
"""
from importlib.util import spec_from_file_location,module_from_spec


def module(name,file):
    s=spec_from_file_location(name,file);m=module_from_spec(s);s.loader.exec_module(m);return m
W=module('W','scratch-route-entropy-fee-continuation-window-sweep.py')
A=module('A','scratch-route-entropy-fee-continuation-adapted-hard.py')
P=module('P','scratch-route-transport-fee-continuation-window-hard-periodic.py')


def run(d):
    R=d+1;child=W.build(d//2,R);C=child['conductor'];K=max(C,R)
    gens=[d,R]+[2*g for g in child['word']];w=[r*R for r in range(d)]
    for g in gens[2:]:w=[min(w[r],g+w[(r-g)%d]) for r in range(d)]
    oddword=[g for g in W.build(d,R)['word'] if g%2]
    first=K+(K%2==0);odds=list(range(first,K+d,2));holes=set(g for g in odds if g<w[g%d])
    chosen=None
    for n in (1<<j for j in range(1,(d//2).bit_length())):
        for g0 in odds:
            if ((g0-1)//2)%n:continue
            block=[g0+2*j for j in range(n)]
            if set(block)<=holes:chosen=n,g0
    if chosen is None:return dict(d=d,status='no_block')
    n,g0=chosen;m=n//2;S=[2*i for i in range(m)];T=[g0+2*(m-1+j) for j in range(m)]
    priority={r:i for i,r in enumerate(W.H.gray(d))}
    colors=sorted((g0+2*j for j in range(n)),key=lambda g:priority[g%d])
    p=A.hard_order(S,T,colors);abstract=A.literal(S,T,colors,p)
    actual=P.complete(d,gens,w,S+T,p,oddword)
    return dict(d=d,K=K,n=n,g0=g0,abstract=abstract,abstract_per_d=abstract/d,
                expected=n*n.bit_length()//4,status=actual['status'],
                actual_phase_rho=actual.get('rho'),source=actual.get('source'))


if __name__=='__main__':
    import sys,json
    rows=[]
    for d in map(int,sys.argv[1:] or ['32','64','128','256','512','1024','2048']):
        row=run(d);rows.append(row);print({k:v for k,v in row.items() if k!='source'},flush=True)
    from pathlib import Path
    Path(__file__).with_suffix('.json').write_text(json.dumps(rows),encoding='utf8')
