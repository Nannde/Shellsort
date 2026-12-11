"""Complete low-height certificates, independent signed orbit checks, and exact bounds."""
from pathlib import Path
from itertools import combinations
import hashlib,json,random,subprocess

ROOT=Path(__file__).resolve().parent
CPP=[
 'scratch_root_fold_capacity_feasibility.cpp',
 'scratch_root_fold_suffix_gate_search.cpp',
 'scratch_root_fold_critical_area_search.cpp',
 'scratch_root_fold_first_record_deficit.cpp',
 'scratch_root_fold_capacity_domination.cpp',
]

def run(name,*args):
    out=subprocess.check_output([str(ROOT/(name+'.exe')),*map(str,args)],cwd=ROOT,text=True)
    return [json.loads(line) for line in out.splitlines() if line.strip()]

def step(e,q):
    d=(e+q//2)//q
    return (-1 if d%2 else 1)*(e-q*d),abs(d)

def profile(M,word):
    out=[]
    for e in range(M+1):
        c=0
        for q in word:e,d=step(e,q);c+=d
        out.append(c)
    return out

def weight(e):
    s=0
    while e:
        d=(e+1)%3-1;e=(e-d)//3;s+=abs(d)
    return s

def value(A):
    m=len(A)-1;total=best=0;where=0
    for j,a in enumerate(A[1:],1):
        total+=a;v=total+(m-j)*a
        if v>best:best,where=v,j
    return best,where

def fields(A):
    L=len(A)-1;H=max(A);T=max(i for i,a in enumerate(A) if a==H);cap=(3**H-1)//2
    if 2*L-T>cap or 2*L+3**(H-A[L])>3**H:return False
    for j in range(1,L+1):
        k=max(A[j:])
        if k>=H:continue
        if k==H-1:
            V=next(v for v in range(j,L+1) if A[v]==H-1)
            if 2*L+1-2*j+V>cap:return False
        elif 4*L+2-2*j-T>cap:return False
    return True

def envelope_check(M,word,counts):
    edges=list(range(M+1));paid=[0]*(M+1);H=[0]*(M+1)
    for q in word:
        R=len(H)-1;J=[-1]*(min(R,q//2)+1)
        for s,h in enumerate(H):
            u,d=step(s,q);J[abs(u)]=max(J[abs(u)],h+d)
        for e in range(M+1):
            edges[e],d=step(edges[e],q);paid[e]+=d
        direct=[-1]*(max(map(abs,edges))+1)
        for e,c in zip(edges,paid):direct[abs(e)]=max(direct[abs(e)],c)
        assert J==direct
        H=J;counts['exact_envelope_steps']+=1
    assert max(H)==max(paid)

def literal(x,word):
    y=list(x);moves=0
    for q in word:
        for i in range(q,len(y)):
            v=y[i];j=i
            while j>=q and y[j-q]>v:y[j]=y[j-q];j-=q;moves+=1
            y[j]=v
    return y,moves

def template(m,j,odd):
    colors=[1]*j+[0,1]*(m-j)+[0]*(j+odd)
    n=2*m+odd;x=[None]*n;used=[0,0]
    for rank,c in enumerate(colors):
        x[c+2*used[c]]=rank;used[c]+=1
    assert None not in x
    return x

def main():
    for source in CPP:
        subprocess.run(['g++','-O3','-std=c++17',source,'-o',str(Path(source).with_suffix('.exe'))],
                       cwd=ROOT,check=True,capture_output=True,text=True)
    counts=dict(small_full_words=0,exact_envelope_steps=0,small_solver_comparisons=0,
                fee_one_checks=0,reflection_checks=0,terminal_domination_checks=0,
                optimum_formula_sizes=0,literal_optimal_attainers=0)
    rng=random.Random(20261011)
    for M in range(1,10):
        minpeak=100000
        gaps=list(range(3,2*M,2))
        for mask in range(1<<len(gaps)):
            word=tuple(q for i,q in reversed(list(enumerate(gaps))) if mask>>i&1)+(1,)
            A=profile(M,word);minpeak=min(minpeak,max(A));counts['small_full_words']+=1
            assert all(abs(A[e]-A[e-1])==1 for e in range(1,M+1))
            envelope_check(M,word,counts)
            ones=[e for e in range(1,M+1) if A[e]==1]
            assert len(ones)<=(M+1).bit_length()-1
            assert all(b>=2*a+1 for a,b in zip(ones,ones[1:]))
            for e in range(1,M+1):
                expected=e in word and all(q>=2*e+1 for q in word[:word.index(e)])
                assert (A[e]==1)==expected;counts['fee_one_checks']+=1
                if A[e]==1:
                    for s in range((e-1)//2+1):
                        assert A[e-s]==1+A[s];counts['reflection_checks']+=1
            if M>=2:
                q=2*M-1
                for e in range(M+1):
                    u,d=step(e,q)
                    assert A[e]<=d+A[abs(u)];counts['terminal_domination_checks']+=1
            for L in range(1,M+1):
                if max(A[:L+1])<=4:assert fields(A[:L+1])
        for K in range(6):
            for name in ('scratch_root_fold_capacity_feasibility','scratch_root_fold_capacity_domination'):
                result=run(name,M,K)[0]
                assert result['complete'] and result['feasible']==(minpeak<=K)
                if result['feasible']:assert max(profile(M,result['word']))<=K
                counts['small_solver_comparisons']+=1
    for _ in range(300):
        M=rng.randrange(1,50)
        word=tuple(rng.randrange(1,2*M+20,2) for _ in range(rng.randrange(1,15)))+(1,)
        envelope_check(M,word,counts)
    capacity=[];rigidity=[]
    for a in range(5):
        C=(3**a-1)//2
        bad=run('scratch_root_fold_capacity_feasibility',C+1,a)[0]
        assert bad['complete'] and not bad['feasible'];capacity.append(bad)
        if a:
            rigid=run('scratch_root_fold_critical_area_search',C,a)[0]
            assert rigid['complete'] and rigid['unique_profiles']==1
            A=profile(C,rigid['area_word'])
            assert A==[weight(e) for e in range(C+1)]
            assert rigid['min_area']==a*3**(a-1)
            rigidity.append(rigid)
    field_rows=run('scratch_root_fold_suffix_gate_search',40,4)
    assert len(field_rows)==40 and all(r['complete'] and not r['counterexample'] for r in field_rows)
    first_records=[];D=[0,0,1,6,25,92]
    for k in range(1,6):
        J=(3**(k-1)+1)//2
        rows=run('scratch_root_fold_first_record_deficit',k,J)
        assert all(r['complete'] for r in rows)
        assert max(r['max_deficit'] for r in rows)==D[k]
        for r in rows:
            if r['max_deficit']>=0:
                A=profile(r['j'],r['word'])
                assert A==r['profile'] and A[-1]==k and max(A[:-1])<k
                assert k*r['j']-sum(A)==r['max_deficit']
        first_records+=rows
    for m in range(1,230):
        A=[weight(e) for e in range(m+1)]
        upper,j=value(A)
        lower=max(k*m-D[k] for k in range(1,6) if (3**(k-1)+1)//2<=m)
        assert upper==lower;counts['optimum_formula_sizes']+=1
    for m in (1,2,3,5,6,19,20,40,67,68,100,121,122,229):
        q=1;gaps=[]
        while q<2*m:gaps.append(q);q*=3
        word=tuple(reversed(gaps));cost,j=value([weight(e) for e in range(m+1)])
        for odd in (0,1):
            x=template(m,j,odd);y,w=literal(x,word)
            assert y==list(range(len(x))) and w==cost;counts['literal_optimal_attainers']+=1
    core=[0,1,2,1,2,3,2,1,2,3,2,3,4,3,2,3,2,1,2,3,2,3,2,3,2,3,4,3,2,3,2,3,2,3,4,3,2,3,4,3,4]
    relaxed=[(e+40)//81+core[abs(e-81*((e+40)//81))] for e in range(101)]
    assert max(core)==4 and sum(core)==102
    assert all(fields(relaxed[:L+1]) for L in range(1,101))
    assert all(relaxed[e-s]==1+relaxed[s] for e in range(1,101,2)
               if relaxed[e]==1 for s in range((e-1)//2+1))
    assert value(relaxed)[0]==402 and value([weight(e) for e in range(101)])[0]==408
    limited=run('scratch_root_fold_capacity_domination',122,5,20000)[0]
    assert not limited['complete'];limited['interpretation']='unknown, not an infeasibility certificate'
    names=[
      'scratch-root-max-plus-edge-capacity.md',
      'scratch-root-capacity-valley-rigidity-and-optimum.md',
      'verify_root_edge_capacity_and_record_optimum.py',*CPP,
    ]
    report=dict(all_checks_passed=True,checks=counts,capacity=capacity,
                rigidity=rigidity,field_rows=field_rows,first_records=first_records,
                fifth_level_limited_search=limited,
                relaxation_obstruction=dict(core=core,curve=relaxed,cost=402,actual_optimum=408,realizable=False),
                exact_move_optimum_through_N=459,
                universal_all_height_capacity_proved=False,lean_verified=False,
                hashes={n:hashlib.sha256((ROOT/n).read_bytes()).hexdigest() for n in names})
    target=ROOT/'scratch-root-edge-capacity-record-optimum-audit.json'
    target.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:v for k,v in report.items() if k in
                     ('all_checks_passed','checks','exact_move_optimum_through_N',
                      'universal_all_height_capacity_proved','lean_verified','hashes')}))

if __name__=='__main__':main()
