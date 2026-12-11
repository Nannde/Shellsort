"""New small literal CRT band checker; no frozen module/audit import."""
import json, math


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


def F(p,L):
    a,b=divmod(L,p)
    return p*(p-1)//2*a*(a+1)//2+b*(b-1)//2*(a+1)


def verify(radices,stats):
    m=len(radices);q=math.prod(radices);N=q*m
    coords=[[r*pow(q//p,-1,p)%p for p in radices] for r in range(q)]
    order=sorted(range(q),key=lambda r:tuple(reversed(coords[r])))
    block=[0]*q
    for idx,r in enumerate(order):block[r]=idx
    x=[block[i%q]*m+i//q for i in range(N)]
    assert sorted(x)==list(range(N)) and held(x,q)
    displacement=sum(abs(v-i) for i,v in enumerate(x))
    assert displacement<=N*N
    entry=rawpass(x,q);assert entry[0]==0
    stats['paid_entry_total']+=sum(entry)
    rows=[]
    for j,p in enumerate(radices):
        g=q+q//p
        assert q<g<=3*q//2
        expected=U=0
        for r in range(min(g,N)):
            L=(N-1-r)//g+1
            phase=coords[r%q][j]
            seq=[(phase+a)%p for a in range(L)]
            expected+=sum(seq[a]>seq[b] for a in range(L) for b in range(a+1,L))
            U+=F(p,L)
        fee=rawpass(x,g)
        assert fee[0]==expected
        assert 2*fee[0]>=2*U-N*(p-1)
        # BC2's finite coefficient upper-error price, with integer clearing.
        assert 4*q*(p+1)*(U+N*(2*p+1))>=N*N*(p-1)
        assert held(x,q) and all(held(x,q+q//old) for old in radices[:j+1])
        stats['actual_passes']+=1
        for key,value in zip(('moves','comparisons','scans'),fee):stats[key]+=value
        rows.append(dict(p=p,g=g,actual_moves=fee[0],exact_phase_moves=expected,
                         conditional_cap=U))
    stats['histories']+=1
    return dict(radices=radices,q=q,m=m,N=N,entry_L1=displacement,
                total_moves=sum(r['actual_moves'] for r in rows),rows=rows)


def main():
    stats=dict(histories=0,actual_passes=0,moves=0,comparisons=0,scans=0,
               paid_entry_total=0)
    ps=[2,3,5,7,11,13]
    results=[]
    for m in range(2,7):
        results.append(verify(ps[:m],stats))
        if m<=4:results.append(verify(list(reversed(ps[:m])),stats))
    out=dict(stats=stats,results=results,status='all checks passed')
    with open('scratch-agent-oct27b-global-bounded-stock-crt-band-audit.json','w') as f:
        json.dump(out,f,indent=2)
    print(json.dumps(dict(stats=stats,last=results[-1],status=out['status']),indent=2))


if __name__=='__main__':main()
