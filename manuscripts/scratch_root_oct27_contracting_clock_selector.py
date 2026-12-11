"""Variable bases with a common integer clock contracted every row.

Uses the single-far OP identity. All trial states are independent copies;
only the selected real matching word supplies the next entry semigroup.
"""
from pathlib import Path
from fractions import Fraction as F
import json


def ceildiv(a,b):return -((-a)//b)


def adjoin_ready(w,x,H):
    assert x>0 and 2*x>=w[2*x%H] and 3*x>=w[3*x%H]
    return [min(w[r],x+w[(r-x)%H]) for r in range(H)]


def replacement(w,r,H,depth):
    out=w[:];word=[];last=None
    for k in reversed(range(depth)):
        s=pow(3,k,H)*r%H
        bound=max(1,ceildiv(out[2*s%H],2),ceildiv(out[3*s%H],3))
        x=s+H*max(0,ceildiv(bound-s,H));last=x
        if x<out[s]:out=adjoin_ready(out,x,H);word.append(x)
    return out,word,last


def row(h,w,c,M,t):
    H=1<<h;B=1<<t;ell=B+3;p=B-3;cn=c*pow(-p,-1,H)%H
    U=M//B;depthmax=0
    while 3**depthmax<ell:depthmax+=1
    current=w[:];word=[];nodes=[]
    for v in reversed(range(h)):
        r=cn*(1<<v)%H
        candidates=[]
        for d in range(1,depthmax+1):
            after,extra,last=replacement(current,r,H,d)
            if last//H<=U+1:candidates.append((len(extra),last,d,after,extra))
        assert candidates,(h,M,t,v)
        count,last,d,current,extra=min(candidates,key=lambda z:z[:3])
        assert current[(H*(U+1)+r)%H]<=H*(U+1)+r
        word+=extra;nodes.append({'v':v,'last':last,'depth':d,'passes':count})
    return {'t':t,'B':B,'p':p,'c':cn,'M':U,'apery':current,'word':word,'nodes':nodes}


def construct(h,menu=None):
    H=1<<h
    if menu is None:menu=tuple(range(3,min(h,8)+1))
    assert menu and all(3<=t<=h for t in menu)
    w=[r*(H+1) for r in range(H)];M=H//2-1;c=1;word=[];rows=[]
    while M:
        candidates=[row(h,w,c,M,t) for t in menu]
        # Current target is M=0, so do not buy fictitious progress beyond
        # the number of remaining binary digits of this integer clock.
        chosen=min(candidates,key=lambda z:(F(len(z['word']),min(z['t'],M.bit_length())),len(z['word']),max(z['apery']),z['t']))
        old=M;M=chosen['M'];c=chosen['c'];w=chosen.pop('apery')
        word+=chosen['word'];chosen['old_M']=old;chosen['cumulative_passes']=len(word)
        rows.append(chosen)
    gs=[H+c*(1<<v)%H for v in range(h)]
    assert all(g>=w[g%H] for g in gs)
    return {'h':h,'menu':menu,'rows':rows,'word':word,'passes':len(word),
            'bases':[r['t'] for r in rows],'coefficient':c,
            'conductor':max(w)-H+1,'near_table':gs,
            'four_gaussian_proxy':sum(g*g-4**v for v,g in enumerate(gs)),
            'scope':'All-size genuine near-H table and paid matching words; no asymptotic pass saving proved.'}


def main():
    results=[]
    for h in (4,6,8,10,12,14):
        result=construct(h);results.append(result)
        print(json.dumps({k:v for k,v in result.items() if k not in ('rows','word','near_table')}),flush=True)
    Path(__file__).with_suffix('.json').write_text(json.dumps({'results':results},indent=2),encoding='utf8')


if __name__=='__main__':main()
