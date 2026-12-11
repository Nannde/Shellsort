"""Standalone actual ordinary source for SS1--SS9."""
import json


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


def main():
    rows=[];stats=dict(histories=0,entry_passes=0,moves=0,comparisons=0,
                       scans=0,paid_entry_total=0,inversion_pairs_checked=0)
    for k in list(range(3,25))+[28,32,40]:
        s=k+1;H=k*s-1;g=H+s;n=(4*(k-1)*g//H+8)*H
        mu=(k+1)*(H-1)//2
        X=[(i//H)*H-k*(i%H)+mu for i in range(n)]
        assert len(set(X))==n
        rank={a:r for r,a in enumerate(sorted(X))}
        x=[rank[a] for a in X]
        assert held(x,H) and held(x,H+1)
        for gap in (H,H+1):
            fee=rawpass(x,gap);assert fee[0]==0
            stats['paid_entry_total']+=sum(fee);stats['entry_passes']+=1
        expected=span=rawspan=0
        for a in range(1,k):
            for i in range(n-a*g):
                inverted=x[i]>x[i+a*g]
                assert inverted == (i%H < H-a*s)
                if inverted:
                    assert X[i]-X[i+a*g]==a
                    expected+=1;rawspan+=a;span+=x[i]-x[i+a*g]
                    stats['inversion_pairs_checked']+=1
        # No larger runner distance can invert; check to the finite end.
        for a in range(k,n//g+1):
            assert all(x[i]<x[i+a*g] for i in range(n-a*g))
        Wper=sum(H-a*s for a in range(1,k))
        Dper=sum(a*(H-a*s) for a in range(1,k))
        assert Wper==(k-1)*(k+2)*(k-1)//2
        assert Dper==k*(k-1)*((k+1)**2-3)//6
        assert expected >= ((n-(k-1)*g)//H)*Wper
        assert span<=rawspan<=((n+H-1)//H)*Dper
        before=sum((v-i)**2 for i,v in enumerate(x))
        w,c,scans=rawpass(x,g)
        after=sum((v-i)**2 for i,v in enumerate(x))
        assert held(x,g) and w==expected and before-after==2*g*span
        stats['histories']+=1
        for name,val in zip(('moves','comparisons','scans'),(w,c,scans)):
            stats[name]+=val
        rows.append(dict(k=k,H=H,g=g,n=n,moves=w,moves_per_key=w/n,
                         energy_drop=before-after,
                         energy_drop_over_nH2=(before-after)/(n*H*H),
                         rank_span_sum=span,raw_span_sum=rawspan))
    out=dict(stats=stats,rows=rows,status='all checks passed')
    with open('scratch-agent-oct27b-global-short-span-fold-source-audit.json','w') as f:
        json.dump(out,f,indent=2)
    print(json.dumps(dict(stats=stats,last=rows[-1],status=out['status']),indent=2))


if __name__=='__main__':main()
