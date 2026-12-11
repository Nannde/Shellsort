"""Actual complete-pass audit of the quantitative lane router."""
import json,math
from pathlib import Path
from verify_agent_adjacent_rank_regeneration_61 import edges


def state(m,t,h):
    if h==0:return list(range(m))
    b=m-t
    if h>=b:
        r=m-1-h
        return [t-r+2*i if i<=r else t+i if i<b else i-b if i<h
                else t-r-1+2*(i-h) for i in range(m)]
    p=b-h
    if h>=t:
        return [i if i<p else p+1+2*(i-p) if i<p+t else t+i if i<b
                else p+2*(i-b) for i in range(m)]
    return [i if i<p or i>=b+h else p+1+2*(i-p) if i<b
            else p+2*(i-b) for i in range(m)]


def tracepass(values,h,guardians=frozenset()):
    x=list(values);n=len(x)
    pairs=[(i,j,x[i],x[j]) for i in range(n) for j in range(i+h,n,h) if x[i]>x[j]]
    rho=max((a-b for i,j,a,b in pairs),default=0)
    w=births=deaths=rankone=0;born=set();events=[]
    for end in range(h,n):
        j=end
        while j>=h and x[j-h]>x[j]:
            old=edges(x);a,b=x[j-h],x[j]
            x[j-h],x[j]=b,a;new=edges(x)
            birth=new-old;death=old-new
            assert guardians<=new
            if rho<=1:
                assert death=={b}
                assert not born&death
            if h==1:
                assert not birth
                assert death==({b} if a-b==1 else set())
            born|=birth
            births+=len(birth);deaths+=len(death);rankone+=int(a-b==1)
            events.append((j-h,j,a,b));w+=1;j-=h
    assert w==len(pairs)
    return x,dict(w=w,births=births,deaths=deaths,rankone=rankone,rho=rho,pairs=pairs,events=events)


def local_audit():
    states=events=0
    for m in range(2,41):
        for t in range(1,m//2+1):
            x=list(range(t,m))+list(range(t));total=totalbirths=0;b=m-t
            multiplicity=[0]*(m-1);central_gaps=[]
            for h in range(m-1,0,-1):
                assert x==state(m,t,h)
                assert sorted(x)==list(range(m))
                c=min(h,m-h,t,b)
                positions=range(max(0,b-h),min(b-1,m-h-1)+1)
                expected={(i,i+h,2*i+h-b+1,2*i+h-b) for i in positions}
                x,z=tracepass(x,h)
                assert set(z['pairs'])==expected
                assert z['w']==z['deaths']==z['rankone']==c and z['rho']==1
                nextc=min(h-1,m-h+1,t,b)
                assert z['births']==nextc
                for u,v,a,lower in z['events']:
                    multiplicity[lower]+=1
                    if lower==t-1:central_gaps.append(h)
                assert x==state(m,t,h-1)
                assert len(edges(x))==nextc
                pos={a:i for i,a in enumerate(x)}
                assert all(pos[a]-pos[a+1]==h-1 for a in edges(x))
                total+=z['w'];totalbirths+=z['births'];states+=1;events+=z['w']
            assert x==list(range(m))
            assert total==t*(m-t) and totalbirths==total-1
            assert multiplicity==[min(a+1,m-a-1,t,b) for a in range(m-1)]
            assert central_gaps==list(range(m-1,m-2*t,-2))
    return dict(rotation_complete_states=states,rotation_successful_events=events)


def local_input(m,t,r):
    return list(range(t,m))+list(range(t)) if r%2==0 else list(range(m))


def global_audit():
    closed=guarded=windowevents=finalevents=0
    for d in range(2,6):
        for m in range(4,15):
            for t in sorted({2,m//2}):
                n=d*m;k=(d+1)//2;f=t*(m-t)
                lanes=[local_input(m,t,r) for r in range(d)]
                # Interleaved global ranks: local neighbors differ by global d.
                x=[d*lanes[r][i]+r for i in range(m) for r in range(d)]
                cost=componentbirths=0
                for h in range(m-1,0,-1):
                    before=x[:];x,z=tracepass(x,d*h)
                    assert z['w']==k*min(h,m-h,t,m-t) and z['rho']==d
                    assert all(a-b==d and u%d==v%d==a%d==b%d for u,v,a,b in z['events'])
                    for r in range(d):
                        localbefore=[(before[d*i+r]-r)//d for i in range(m)]
                        localafter=[(x[d*i+r]-r)//d for i in range(m)]
                        expected=state(m,t,h-1) if r%2==0 else list(range(m))
                        assert localafter==expected
                        if r%2==0:
                            _,lz=tracepass(localbefore,h)
                            componentbirths+=lz['births']
                    cost+=z['w'];windowevents+=z['w']
                assert x==list(range(n))
                x,z=tracepass(x,1);assert z['w']==0
                assert cost==k*f and componentbirths==k*(f-1)
                if t==m//2:assert 8*componentbirths>=n*(m-1)
                closed+=1
                # Consecutive interval global ranks: rho=1 and global guardians.
                x=[r*m+lanes[r][i] for i in range(m) for r in range(d)]
                guardians={r*m-1 for r in range(1,d)}
                assert guardians<=edges(x)
                assert len(edges(x))==k+d-1
                cost=births=0
                for h in range(m-1,0,-1):
                    x,z=tracepass(x,d*h,guardians)
                    assert z['rho']==1 and z['rankone']==z['w']
                    assert z['w']==k*min(h,m-h,t,m-t)
                    cost+=z['w'];births+=z['births']
                assert edges(x)==guardians
                assert births==k*(f-1)
                x,z=tracepass(x,1)
                tail=math.comb(d,2)*math.comb(m,2)
                assert z['w']==tail and z['births']==0
                assert z['deaths']==z['rankone']==d-1
                assert cost+z['w']==k*f+tail and x==list(range(n))
                guarded+=1;finalevents+=z['w']
    return dict(closed_interleaved_inputs=closed,global_guardian_inputs=guarded,
                interleaved_window_events=windowevents,guardian_variant_final_events=finalevents)


def main():
    result=local_audit();result.update(global_audit());result['all_checks_passed']=True
    Path('scratch-agent-multigeneration-lane-router-audit-61.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result))

if __name__=='__main__':main()
