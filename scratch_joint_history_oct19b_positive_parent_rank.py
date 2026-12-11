"""Fresh short positive-parent incidence rank, not an asymptotic proof."""
import random,math,json,argparse
def rank_masks(rows):
    piv={}
    for x in rows:
        while x:
            k=x.bit_length()-1
            if k in piv:x^=piv[k]
            else:piv[k]=x;break
    return len(piv)
def trial(D,B,rng):
    mod=2*B;a=[rng.randrange(1,mod,2) for _ in range(D)]
    pairs={};rows2=[];rows4=[]
    for i in range(D):
        for j in range(i+1,D):
            s=(a[i]+a[j])%mod;mask=(1<<i)|(1<<j)
            pairs.setdefault(s,[]).append((mask,i,j))
            if s==B:rows2.append(mask)
    for s,pp in pairs.items():
        tar=(B-s)%mod
        if s>tar:continue
        for x,i,j in pp:
            for y,k,l in pairs.get(tar,[]):
                if x&y:continue
                rows4.append(x|y)
    z=sum(((v//2)&1)<<i for i,v in enumerate(a))
    assert all((r.bit_count()%2)==0 and ((r&z).bit_count()%2)==0 for r in rows4)
    assert all((r&z).bit_count()%2 for r in rows2)
    return dict(D=D,B=B,pairs=len(rows2),quadruples=len(rows4),
                rank4=rank_masks(rows4),rankall=rank_masks(rows4+rows2))
def covered_matrix(a,B):
    """Explicit full rank from all odd classes; parents may repeat."""
    mod=2*B;reps={}
    for i,x in enumerate(a):reps.setdefault(x%mod,i)
    if len(reps)!=B:return None
    seen={1};queue=[1];rows=[]
    for x in queue:
        for y,n in (((B-x)%mod,1),((B-3*x)%mod,3)):
            if y not in seen:
                seen.add(y);queue.append(y)
                rows.append({reps[x]:n,reps[y]:1})
    assert len(seen)==B
    for i,x in enumerate(a):
        x%=mod
        if i!=reps[x]:rows.append({reps[x]:2,i:1,reps[(B-3*x)%mod]:1})
    assert len(rows)==len(a)-1
    masks=[]
    for row in rows:
        assert sum(row.values()) in (2,4)
        assert sum(a[i]*n for i,n in row.items())%mod==B
        masks.append(sum((n%2)<<i for i,n in row.items()))
    assert rank_masks(masks)==len(a)-1
    return rows
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--max-d',type=int,default=256);ap.add_argument('--constant',type=float,default=4);ap.add_argument('--trials',type=int,default=10);args=ap.parse_args();rng=random.Random(191910)
    D=16
    while D<=args.max_d:
        B=2**max(2,int(math.log2(D*D/(args.constant*math.log(D)))))
        out=[trial(D,B,rng) for _ in range(args.trials)]
        print(json.dumps(dict(D=D,B=B,minrank4=min(x['rank4'] for x in out),minrank=min(x['rankall'] for x in out),bad=sum(x['rankall']<D-1 for x in out),pairrange=[min(x['pairs'] for x in out),max(x['pairs'] for x in out)],quadrange=[min(x['quadruples'] for x in out),max(x['quadruples'] for x in out)])),flush=True);D*=2
