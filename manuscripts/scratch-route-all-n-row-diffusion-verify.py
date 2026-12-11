"""Literal binary/marker checks of the new row diffusion theorem."""
from itertools import combinations
import json
from pathlib import Path
from random import Random

HERE=Path(__file__).resolve().parent


def states(q):
    for bars in combinations(range(2*q),q-1):
        prev=-1;z=[]
        for b in bars+(2*q,):z.append(b-prev-1);prev=b
        assert len(z)==q and sum(z)==q+1
        a=[0]*q
        for r in range(1,q):a[r]=a[r-1]+1-z[r]
        lo=min(a);yield tuple(x-lo for x in a)


def held(a,g):
    q=len(a)
    return all(a[r]-a[(r-g)%q] <= (g+((r-g)%q)-r)//q for r in range(q))


def flow(a,g):
    q=len(a);t,s=divmod(g,q)
    e=tuple(a[r]-a[(r-s)%q]-t-(r<s) for r in range(q))
    u=tuple(max(0,x) for x in e)
    for r in range(q):assert not(u[r] and u[(r-s)%q])
    out=tuple(a[r]-u[r]+u[(r+s)%q] for r in range(q))
    return out,e,u


def binary(a):
    q=len(a)
    return {r+q*j for r,c in enumerate(a) for j in range(c)}


def sort_binary(B,g):
    counts={}
    for x in B:counts[x%g]=counts.get(x%g,0)+1
    return {r+g*j for r,c in counts.items() for j in range(c)}


def marker(B,z,g):
    before=sum(x<z and (z-x)%g==0 for x in B)
    left=z//g-before
    destination=z%g+g*sum((x-z)%g==0 for x in B)
    return left,destination


def smooth_prefix(q):
    c=q*(q-1);word=[];p2=1
    while p2<c:
        g=p2
        while g<c:
            if g>=q and g//q<g%q:word.append(g)
            g*=3
        p2*=2
    return tuple(sorted(word,reverse=True))


def check_pass(a,g,audit):
    q=len(a);assert held(a,2*g) and held(a,3*g)
    out,e,u=flow(a,g);B=binary(a);actual=sort_binary(B,g)
    assert binary(out)==actual
    assert sum(out)==sum(a) and min(out)>=min(a) and max(out)<=max(a)
    for p in (1,2,3,4):assert sum(x**p for x in out)<=sum(x**p for x in a)
    t,s=divmod(g,q)
    expected=2*sum((t+(r<s))*u[r] for r in range(q))
    assert sum(x*x for x in a)-sum(x*x for x in out)==expected
    zchips=(2+a[-1]-a[0],)+tuple(1+a[r-1]-a[r] for r in range(1,q))
    for r,zr in enumerate(zchips):
        if not zr:continue
        augmented=tuple(x+(v==r) for v,x in enumerate(a))
        if not(held(augmented,2*g) and held(augmented,3*g)):continue
        z=r+q*a[r];w,dest=marker(B,z,g)
        left=int(e[r]>=0);right=int(e[(r+s)%q]>0)
        assert left+right<=1 and w==left
        assert dest==z-g*left+g*right
        assert dest%q+q*out[dest%q]==dest
        audit['literal_markers']+=1
    audit['literal_passes']+=1
    return out


def run():
    audit=dict(initial_states=0,literal_passes=0,literal_markers=0,
               whole_prefixes=0,whole_checkpoints=0,static_backgrounds=0,
               static_marker_tails=0)
    for q in range(2,8):
        for a in states(q):
            audit['initial_states']+=1
            for g in range(1,q*(q-1)+q+1):
                if held(a,2*g) and held(a,3*g):check_pass(a,g,audit)
    rng=Random(20261017)
    for q in (4,8,16,32,64):
        word=smooth_prefix(q)
        for trial in range(120):
            z=[0]*q
            for _ in range(q+1):z[rng.randrange(q)]+=1
            a=[0]*q
            for r in range(1,q):a[r]=a[r-1]+1-z[r]
            lo=min(a);a=tuple(x-lo for x in a)
            oldmin,oldmax=min(a),max(a)
            for g in word:
                a=check_pass(a,g,audit)
                assert oldmin<=min(a)<=max(a)<=oldmax
                oldmin,oldmax=min(a),max(a)
                audit['whole_checkpoints']+=1
            assert all(held(a,g) for g in word)
            B=binary(a);beta=[r+q*a[r] for r in range(q)]
            c=2*sum(g for g in smooth_below(q))
            chips=(2+a[-1]-a[0],)+tuple(1+a[r-1]-a[r] for r in range(1,q))
            for r,v in enumerate(chips):
                if not v:continue
                pos=beta[r];fee=0
                for g in word:
                    w,dest=marker(B,pos,g)
                    assert dest<=pos and sort_binary(B,g)==B
                    fee+=w;pos=dest
                assert fee<=(c+q-1)//q+1
                audit['static_marker_tails']+=1
            audit['static_backgrounds']+=1;audit['whole_prefixes']+=1
    audit['status']='PASS'
    audit['scope']='Actual row majorization and paid genuinely static tails; active whole-prefix ordinary fee remains open.'
    (HERE/'scratch-route-all-n-row-diffusion-audit.json').write_text(json.dumps(audit,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(audit,indent=2))


def smooth_below(q):
    p2=1
    while p2<q:
        g=p2
        while g<q:yield g;g*=3
        p2*=2


if __name__=='__main__':run()
