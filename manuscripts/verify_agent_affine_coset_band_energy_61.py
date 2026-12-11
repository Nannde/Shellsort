"""Exact periodic energies plus actual finite numerical chain sorting; no cost monotonicity."""
import json, math, subprocess
from pathlib import Path
from fractions import Fraction

def source(m,d):
    h=[min(a,d-1-a) for a in range(d)]
    order=sorted(range(d),key=lambda a:(-h[a],a))
    pi=[0]*d
    for k,a in enumerate(order):pi[a]=k
    return [m*h[a]+pi[a]-a-(m//d)*sum(h) for a in range(d)]

def step(v,q):
    d=len(v);s=q%d;A=[0]*d;B=[0]*d;S=0;K=(max(v)-min(v))//q
    for a in range(d):
        for k in range(1,K+1):
            span=v[a]-v[(a+k*s)%d]-k*q
            if span>0:A[a]+=1;B[(a+k*s)%d]+=1;S+=span
    t=[a-b for a,b in zip(A,B)];out=[None]*d
    for a in range(d):
        dest=(a+s*t[a])%d
        assert out[dest] is None
        out[dest]=v[a]-q*t[a]
    assert sum(out)==sum(v)==0
    assert max(map(abs,out))<=max(map(abs,v))
    assert sum(x*x for x in v)-sum(x*x for x in out)==2*q*S
    assert all(out[a]-out[(a+s)%d]<=q for a in range(d))
    return out,sum(A),S,K

def phase(m,r,d):
    qs=[]
    for j in range(r):
        lo=m//2+j*(m//2)//r;hi=m//2+(j+1)*(m//2)//r;w=hi-lo
        left=lo+(w+3)//4;right=lo+3*w//4
        first=left+(1-left)%d;count=(right-first)//d+1
        assert count>0
        qs.append(first+d*(count//2))
    return sorted(qs,reverse=True)

def registered_r(m):
    return math.ceil(max(128,16*math.log(m)/math.log(math.log(m))))

def periodic(m,r,d,require_theorem=True):
    qs=phase(m,r,d);v=source(m,d);E0=sum(x*x for x in v);Ltotal=0;rows=[];p=m+1
    assert all(v[a]-v[(a+1)%d]<=p for a in range(d))
    for q in qs:
        delta=p-q
        assert delta<=Fraction(2*m,r)
        before=v
        v,L,S,K=step(v,q)
        # Preservation of the previously attained m-1 gap, opposite residue slope.
        assert all(v[a]-v[(a-1)%d]<=m-1 for a in range(d))
        if require_theorem:
            assert K<d or all(before[a]-before[(a+k)%d]<=k*q for a in range(d) for k in range(d,K+1))
            assert S<=(d-1)*delta*L
            assert E0>=Fraction(m*m*d**3,64)
        Ltotal+=L;rows.append(dict(q=q,L=L,S=S,E=sum(x*x for x in v),v=v[:]))
        p=q
    Efinal=sum(x*x for x in v)
    if require_theorem:
        assert Efinal<=Fraction(m*m*d**3,96)
        assert Ltotal>=Fraction(r*d*d,768)
    return dict(m=m,r=r,d=d,registered_r=registered_r(m),E0=E0,Efinal=Efinal,Ltotal=Ltotal,rows=rows)

def actual(exe,n,m,r,d,certified):
    orbit=periodic(m,r,d,require_theorem=d>=16 and r>=128)
    V=max(map(abs,source(m,d)))
    if certified:assert n>=64*(r+1)*V
    qs=[z['q'] for z in orbit['rows']]
    payload=f'{n} {m} {d} {r} 1\n'+ ' '.join(map(str,qs))+'\n'
    payload+='\n'.join(' '.join(map(str,z['v'])) for z in orbit['rows'])+'\n'
    result=subprocess.run([str(exe)],input=payload,text=True,capture_output=True,check=True)
    passes=[];total=None
    for line in result.stdout.splitlines():
        data=line.split()
        if data[0]=='SOURCE':
            F,hashval,maxerror,maxrange=map(int,data[1:])
            assert maxerror<=2*V and maxrange<=Fraction(4*V,m)+2
        elif data[0]=='PASS':
            q,w=map(int,data[1:3]);central=list(map(int,data[3:3+d]));row=orbit['rows'][len(passes)]
            deepest,mismatches=map(int,data[3+d:])
            assert row['q']==q and central==row['v']
            assert deepest<4*(len(passes)+1)*V
            passes.append(dict(q=q,W=w,periodic_L=row['L'],deepest_boundary_mismatch=deepest,
                               raw_boundary_mismatches=mismatches))
        elif data[0]=='TOTAL':total=int(data[1])
    assert total==sum(z['W'] for z in passes)
    assert F<=2*n*V
    if certified:
        assert all(z['W']>=Fraction(n*z['periodic_L'],4*d) for z in passes)
    if d>=16 and r>=128:assert total>=Fraction(n*r*d,3072)
    return dict(n=n,m=m,r=r,d=d,registered_r=registered_r(m),certified_margin=certified,V=V,F=F,
                source_fnv64=hashval,max_numerical_home_error=maxerror,
                max_threshold_residue_height_range=maxrange,W=total,
                lower=Fraction(n*r*d,3072).__str__(),passes=passes)

def main():
    cpp=Path('scratch_agent_affine_coset_band_energy_61.cpp');exe=cpp.with_suffix('.exe').resolve()
    subprocess.run([r'C:\msys64\mingw64\bin\g++.exe','-O2','-std=c++17',str(cpp),'-o',str(exe)],check=True,capture_output=True)
    periodic_rows=[]
    for m,r,d in [(8192,128,16),(65536,128,16),(65536,256,32),(262144,512,64),
                  (1<<128,registered_r(1<<128),32),(1<<256,registered_r(1<<256),64)]:
        row=periodic(m,r,d)
        periodic_rows.append({k:v for k,v in row.items() if k!='rows'})
    actual_rows=[actual(exe,262144,512,8,4,True),actual(exe,524288,8192,128,16,False),
                 actual(exe,1048576,8192,128,16,False)]
    # Finite exact-r_m mesh is independently audited for AL3, not granted by asymptotic existence.
    qs=phase(8192,registered_r(8192),16)
    assert all(sum(min(q%u,u-q%u) for q in qs)>Fraction(u,4) for u in range(2,4097))
    audit=dict(periodic=periodic_rows,actual=actual_rows,finite_exact_registered_AL3_moduli=4095,
               rational_variance_bound=str(Fraction(65,193)**2/12+Fraction(1,1536)))
    Path('scratch-agent-affine-coset-band-energy-audit-61.json').write_text(json.dumps(audit,indent=2))
    print(json.dumps(dict(periodic=periodic_rows,actual=[{k:v for k,v in z.items() if k!='passes'} for z in actual_rows],
                         finite_exact_registered_AL3_moduli=4095),indent=2))

if __name__=='__main__':main()
