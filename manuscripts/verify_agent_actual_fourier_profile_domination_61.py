"""Small audit of actual full-word profile domination; no growth fitting."""
import cmath,math,json
from pathlib import Path
from verify_agent_prefix_rankcap_multimode_61 import cap


def fourier(x,z):return sum((v-i)*z**i for i,v in enumerate(x))


def run(x):
    x=list(x);n=len(x);rows=[];prefix=[]
    for h in range(n-1,0,-1):
        r=cap(n,prefix,h);w=0;spans=[]
        for end in range(h,n):
            j=end
            while j>=h and x[j-h]>x[j]:
                spans.append(x[j-h]-x[j]);x[j-h],x[j]=x[j],x[j-h];w+=1;j-=h
        rows.append((h,r,w,spans));prefix.append(h)
    assert x==list(range(n))
    return rows


def main():
    formulas=constraints=states=0
    for n in range(2,33):
        reverse=list(range(n-1,-1,-1));rr=run(reverse)
        assert sum(row[2] for row in rr)==n//2
        assert all(w==(1 if h%2==(n-1)%2 else 0) for h,r,w,sp in rr)
        for t in range(1,n):
            shift=[(i+t)%n for i in range(n)]
            for q in range(1,n):
                z=cmath.exp(2j*math.pi*q/n)
                fr=fourier(reverse,z);fc=fourier(shift,z)
                assert abs(fr-2*n/(1-z))<1e-6
                assert abs(fc-n*(1-z**(n-t))/(1-z))<1e-6
                assert abs(fc)<=abs(fr)+1e-6
                formulas+=1
        if n%2:continue
        k=n//2;shift=[(i+k)%n for i in range(n)];cr=run(shift)
        assert sum(row[2] for row in cr)==k*k
        assert all(w==min(h,n-h) and all(span==1 for span in sp) for h,r,w,sp in cr)
        for q in range(1,n):
            z=cmath.exp(2j*math.pi*q/n)
            fc=fourier(shift,z);fr=fourier(reverse,z)
            assert abs(fc-(fr if q%2 else 0))<1e-6
            p=abs(fc);prefixpay=0.0
            for h,r,w,sp in rr:
                delta=abs(1-z**h)
                if delta>1e-9:
                    rhs=prefixpay+2*math.sqrt(n*h*r*w)+4*n*h/delta
                    assert p<=rhs+1e-6;constraints+=1
                prefixpay+=r*delta*w
        states+=1
    result=dict(character_formula_checks=formulas,fullword_even_sizes=states,
                same_source_PF4_constraints_with_reverse_cost=constraints,
                all_checks_passed=True)
    Path('scratch-agent-actual-fourier-profile-domination-audit-61.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result))


if __name__=='__main__':main()
