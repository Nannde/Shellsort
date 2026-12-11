"""Fresh mixed-radix active masks and exact finite future-history audit."""
import itertools,json,math


def heldV(V,g):
    H=len(V)
    return all(g+V[(r+g)%H]-V[r]>0 for r in range(H))


def fullperiod(V,g):
    H=len(V);D=max(abs(v) for v in V);out=[0]*H;inside=[0]*H
    for r in range(H):
        for a in range(1,2*D//g+1):
            s=(r+a*g)%H
            if V[r]-V[s]>a*g:out[r]+=1;inside[s]+=1
    nxt=[None]*H
    for r in range(H):
        motion=g*(out[r]-inside[r]);s=(r+motion)%H
        assert nxt[s] is None
        nxt[s]=V[r]-motion
    assert heldV(nxt,g) and max(abs(v) for v in nxt)<=D
    assert len({(r+v)%H for r,v in enumerate(nxt)})==H
    return nxt,sum(out)


def digits(r,bs):
    result=[]
    for b in bs:result.append(r%b);r//=b
    return result


def maskcase(bs,mask,stats):
    H=math.prod(bs);ds=[1]
    for b in bs[:-1]:ds.append(ds[-1]*b)
    gamma=[2*H if mask>>j&1 else 2*d for j,d in enumerate(ds)]
    def field():
        C=sum(a*(b-1) for a,b in zip(gamma,bs))//2
        return [C-sum(a*u for a,u in zip(gamma,digits(r,bs))) for r in range(H)]
    V=field()
    assert sum(V)==0 and len({(r+v)%H for r,v in enumerate(V)})==H
    assert all(heldV(V,K*H+d) for K in (2,3,7) for d in ds)
    count=0
    for j in range(len(bs)-1,-1,-1):
        before=gamma[j];V,w=fullperiod(V,H+ds[j]);gamma[j]=2*ds[j]
        expected=H*(bs[j]-1)//2 if before==2*H else 0
        assert w==expected and V==field()
        count+=w;stats['exact_periodic_passes']+=1
        stats['periodic_moves']+=w
    assert V==[H-1-2*r for r in range(H)]
    assert count==sum(H*(b-1)//2 for j,b in enumerate(bs) if mask>>j&1)
    stats['active_masks']+=1


def held(x,g):return all(x[i]<x[i+g] for i in range(max(0,len(x)-g)))


def rawpass(x,g):
    w=c=0
    for i in range(g,len(x)):
        val=x[i];z=i
        while z>=g:
            c+=1
            if x[z-g]<val:break
            x[z]=x[z-g];z-=g;w+=1
        x[z]=val
    return w,c,max(0,len(x)-g)


def future(chain,copies,stats):
    H=chain[0];N=H*copies
    x=[(i//H)*H+H-1-i%H for i in range(N)]
    total=0
    for previous,current in zip(chain,chain[1:]):
        assert previous%current==0
        fee=rawpass(x,current);ratio=previous//current
        assert fee[0]==N*(ratio-1)//2
        assert x==[(i//current)*current+current-1-i%current for i in range(N)]
        for key,value in zip(('finite_moves','finite_comparisons','finite_scans'),fee):stats[key]+=value
        stats['finite_passes']+=1;total+=fee[0]
        for gap in range(current,min(2*current,N)):
            fee=rawpass(x,gap);assert fee[0]==0 and held(x,gap)
            for key,value in zip(('finite_moves','finite_comparisons','finite_scans'),fee):stats[key]+=value
            stats['finite_passes']+=1
    assert chain[-1]==1 and x==list(range(N))
    assert total==N*sum(a//b-1 for a,b in zip(chain,chain[1:]))//2
    stats['complete_finite_histories']+=1


def main():
    stats=dict(active_masks=0,exact_periodic_passes=0,periodic_moves=0,
               complete_finite_histories=0,finite_passes=0,finite_moves=0,
               finite_comparisons=0,finite_scans=0)
    for bs in ([2,2,2,2,2],[4,4],[4,4,2],[8,2],[2,4,2],[8,4,2]):
        for mask in range(1<<len(bs)):maskcase(bs,mask,stats)
    for chain in ([256,64,8,2,1],[120,30,6,3,1],[81,27,9,3,1],
                  [64,32,16,8,4,2,1],[100,20,10,5,1]):
        for copies in (1,3,7):future(chain,copies,stats)
    result=dict(stats=stats,status='all checks passed')
    with open('scratch-agent-oct27b-global-active-digit-future-audit.json','w') as f:
        json.dump(result,f,indent=2)
    print(json.dumps(result,indent=2))


if __name__=='__main__':main()
