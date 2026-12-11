"""Small audit of chronological rank caps and same-input spectral constraints."""
import cmath,itertools,math,json
from pathlib import Path


def support(n,word):
    a=[False]*n;a[0]=True
    for h in word:
        for i in range(h,n):
            if a[i-h]:a[i]=True
    return a


def cap(n,word,h):
    s=support(n,word)
    if h>=n or s[h]:return 0
    counts=[0]*n
    for t in range(1,n):counts[t]=counts[t-1]+s[t]
    return max(0,max(n-1-counts[i+h]-counts[n-1-i] for i in range(n-h)))


def passrun(values,h,r):
    x=list(values);ev=[]
    pairs=[(x[i],x[j]) for i in range(len(x)) for j in range(i+h,len(x),h) if x[i]>x[j]]
    assert all(a-b<=r for a,b in pairs)
    for end in range(h,len(x)):
        j=end
        while j>=h and x[j-h]>x[j]:
            a,b=x[j-h],x[j];assert a-b<=r
            ev.append((a,b));x[j-h],x[j]=b,a;j-=h
    assert sorted(pairs)==sorted(ev)
    return x,len(ev),sum(a-b for a,b in ev)


def potential(x,z):return sum(v*z**i for i,v in enumerate(x))


def scalar(d,b,h):
    if d<=0:return 0
    if h==0:return d/b if b else 0
    if b==0 or d<=2*h/b:return d*d/(4*h)
    return d/b-h/(b*b)


def main():
    trajectories=passes=spectral=duals=parseval=0
    for n in range(2,7):
        identity=list(range(1,n+1))
        words={(1,),tuple(range(n-1,0,-1))}
        for prefix in itertools.product(range(2,n),repeat=2):words.add(prefix+(1,))
        for values in itertools.permutations(identity):
            ps=[]
            for q in range(n):
                z=cmath.exp(2j*math.pi*q/n)
                ps.append(abs(potential(values,z)-potential(identity,z))**2)
            actual=sum((v-(i+1))**2 for i,v in enumerate(values))
            assert abs(sum(ps)-n*actual)<=1e-7
            assert 3*actual<=n*(n*n-1)
            parseval+=1
            for word in words:
                state=list(values);prefix=[];rows=[]
                for h in word:
                    r=cap(n,prefix,h);before=state[:]
                    state,w,rankweighted=passrun(state,h,r)
                    assert rankweighted<=r*w
                    rows.append((h,r,before,state[:],w));prefix.append(h);passes+=1
                assert state==identity
                total=sum(row[4] for row in rows)
                constraints=[]
                for q in (1,max(1,n//2)):
                    z=cmath.exp(2j*math.pi*q/n)
                    p=abs(potential(values,z)-potential(identity,z))
                    rates=[r*abs(1-z**h) for h,r,_,_,_ in rows]
                    for j,(h,r,before,after,w) in enumerate(rows):
                        change=abs(potential(before,z)-potential(after,z))
                        hj=n*h*r
                        assert change<=2*math.sqrt(hj*w)+1e-8
                        delta=abs(1-z**h)
                        if delta<=1e-10:continue
                        cj=4*n*h/delta
                        assert p<=sum(rates[l]*rows[l][4] for l in range(j))+2*math.sqrt(hj*w)+cj+1e-8
                        bj=max(rates[:j],default=0)
                        assert total+1e-8>=scalar(max(0,p-cj),bj,hj)
                        aj=max(0.5,math.sqrt(hj/(w+1)))
                        b=p-cj-hj/aj
                        co=rates[:j]+[aj]+[0]*(len(rows)-j-1)
                        assert sum(v*rr[4] for v,rr in zip(co,rows))+1e-8>=b
                        constraints.append((co,b));spectral+=1
                if constraints:
                    # All constraints use this one input and its one cost vector.
                    co=[sum(v[i] for v,b in constraints) for i in range(len(rows))]
                    lower=max(0,sum(b for v,b in constraints))/max(co)
                    assert total+1e-8>=lower;duals+=1
                trajectories+=1
    for n in range(2,65):
        k=n//2
        edges=[[j for j in range(n) if abs(i-j)>=k] for i in range(n)]
        for source in range(n):
            distance={source:0};front=[source]
            for i in front:
                for j in edges[i]:
                    if j not in distance:distance[j]=distance[i]+1;front.append(j)
            assert len(distance)==n and max(distance.values())<=3
        prefix=[]
        for h in range(n-1,0,-1):
            assert cap(n,prefix,h)==h;prefix.append(h)
    result=dict(trajectories=trajectories,passes=passes,
                pass_mode_constraints=spectral,same_input_duals=duals,
                parseval_inputs=parseval,large_graph_sizes=63,all_checks_passed=True)
    Path('scratch-agent-prefix-rankcap-multimode-audit-61.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result))


if __name__=='__main__':main()
