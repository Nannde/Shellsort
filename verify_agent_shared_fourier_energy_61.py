"""Small exact audit of shared energy and its scalar-information ceiling."""
import itertools,json,cmath,math
from pathlib import Path
from verify_agent_prefix_rankcap_multimode_61 import cap,support


def square(x):return sum((v-i)**2 for i,v in enumerate(x))


def fullpass(values,h,r):
    x=list(values);w=dtotal=0
    for end in range(h,len(x)):
        j=end
        while j>=h and x[j-h]>x[j]:
            i=j-h;a,b=x[i],x[j];d=a-b
            assert 1<=d<=r
            old=(a-i)**2+(b-j)**2
            x[i],x[j]=b,a
            assert old-(b-i)**2-(a-j)**2==2*h*d
            w+=1;dtotal+=d;j-=h
    return x,w,dtotal


def main():
    ninputs=events=scaled=0
    for n in range(2,8):
        word=tuple(range(n-1,0,-1));reverse=list(range(n-1,-1,-1))
        x=reverse[:];pref=[];rr=[]
        for h in word:
            r=cap(n,pref,h);x,w,d=fullpass(x,h,r)
            rr.append((square(x),w,d));pref.append(h)
        assert x==list(range(n)) and sum(v[1] for v in rr)==n//2
        qmax=n*(n*n-1)//3
        for values in itertools.permutations(range(n)):
            q0=square(values)
            rankinv=sum(values[i]-values[j] for i in range(n) for j in range(i+1,n) if values[i]>values[j])
            spaninv=sum(j-i for i in range(n) for j in range(i+1,n) if values[i]>values[j])
            assert q0==2*rankinv==2*spaninv
            if n<=5:
                energy=sum(abs(sum((v-i)*cmath.exp(2j*math.pi*q*i/n) for i,v in enumerate(values)))**2 for q in range(n))
                assert abs(energy-n*q0)<1e-7
            x=list(values);pref=[];oldq=q0
            for j,h in enumerate(word):
                r=cap(n,pref,h);x,w,d=fullpass(x,h,r)
                assert oldq-square(x)==2*h*d and w<=d<=r*w
                events+=w;pref.append(h);s=support(n,pref)
                ceiling=min(qmax,2*sum(l*(n-l) for l in range(1,n) if not s[l]))
                assert square(x)<=ceiling
                rq,rw,rd=rr[j]
                assert rq<=ceiling
                # scaled reversal is feasible in exact rational arithmetic.
                assert q0*rq<=qmax*ceiling
                assert rw<=rd<=r*rw
                oldq=square(x);scaled+=1
            assert x==list(range(n));ninputs+=1
    x=[2,3,0,1];y,w,d=fullpass(x,3,3)
    p=lambda v:sum((a-i)*((-1)**i) for i,a in enumerate(v))
    assert p(x)==0 and p(y)==-2 and w==1
    result=dict(inputs=ninputs,actual_successful_swaps=events,
                scaled_prefix_feasibility_checks=scaled,
                completepass_energy_regeneration=dict(input=x,output=y,gap=3,cost=w,energy_before=0,energy_after=4),
                all_checks_passed=True)
    Path('scratch-agent-shared-fourier-energy-ceiling-audit-61.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result))


if __name__=='__main__':main()
