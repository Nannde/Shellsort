"""Targeted retained-fine rank cost versus unweighted I_d drop diagnostic."""
import json
import random
from pathlib import Path


def inv(a,g):
    total=0
    for r in range(min(g,len(a))):
        seq=a[r::g]
        def rec(s):
            if len(s)<2:return s,0
            k=len(s)//2;left,li=rec(s[:k]);right,ri=rec(s[k:])
            i=j=0;out=[];z=li+ri
            while i<len(left) and j<len(right):
                if left[i]<=right[j]:out.append(left[i]);i+=1
                else:out.append(right[j]);j+=1;z+=len(left)-i
            out.extend(left[i:]);out.extend(right[j:]);return out,z
        total+=rec(seq)[1]
    return total


def gap_sort(a,g):
    b=a[:]
    for r in range(min(g,len(a))):b[r::g]=sorted(a[r::g])
    return b


def extension(n,p,h,rng,mode):
    inc=[int(i>=p)+int(i>=h) for i in range(n)]
    available=[i for i,x in enumerate(inc) if x==0]
    a=[None]*n
    if mode=='random':priority=[rng.random() for _ in range(n)]
    elif mode=='reverse':priority=[-i for i in range(n)]
    elif mode=='colour':priority=[(i%3)*n+rng.random()*n for i in range(n)]
    elif mode=='checker':priority=[(i%2)*n-i for i in range(n)]
    else:priority=[(i%p)*n-i for i in range(n)]
    for rank in range(n):
        if mode=='random':j=rng.randrange(len(available))
        else:j=min(range(len(available)),key=lambda t:priority[available[t]])
        i=available.pop(j);a[i]=rank
        for g in (p,h):
            if i+g<n:
                inc[i+g]-=1
                if inc[i+g]==0:available.append(i+g)
    assert all(a[i]<a[i+g] for g in (p,h) for i in range(n-g))
    return a


def evaluate(a,d,p,h,q,label):
    before=inv(a,d);w=inv(a,q);b=gap_sort(a,q);after=inv(b,d)
    aa=3*q-h
    residual=(aa*w-3*d*(before-after))/(aa*len(a))
    return dict(d=d,p=p,h=h,q=q,n=len(a),N_over_q=len(a)/q,mode=label,
        W=w,Id_before=before,Id_after=after,drop=before-after,
        residual_per_N=residual,input=a if residual>3 else None)


def main():
    rng=random.Random(6110251)
    rows=[];best=None
    configs=[(4,5,9,7),(4,13,17,15),(8,25,33,27),(8,49,57,51),(8,97,105,99),
             (8,137,169,139),(8,281,345,283)]
    for d,q,p,h in configs:
        assert p%d==q%d==1 and h%d==3 and 3*q-h>=2*(p-q)
        for ratio in (4,16,64):
            n=ratio*q
            for mode in ('reverse','colour','checker','phase','random'):
                for repeat in range(3 if mode=='random' else 1):
                    a=extension(n,p,h,rng,mode)
                    rec=evaluate(a,d,p,h,q,mode)
                    rows.append({k:v for k,v in rec.items() if k!='input'})
                    if best is None or rec['residual_per_N']>best['residual_per_N']:best=rec
    out=dict(best=best,rows=rows,scope='Targeted finite rank-poset extensions only; no asymptotic or full-prefix theorem.')
    Path('scratch-agent-unweighted-fine-drop-diagnostic-61.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({k:v for k,v in best.items() if k!='input'},indent=2))


if __name__=='__main__':main()
