"""Explicit periodic rank-height source, prefix fixedness and complete orbits."""
from fractions import Fraction
import json
from pathlib import Path
import subprocess
from verify_agent_budget_guarded_extraction_61 import sortpass


def profile(n,q,d):
    c=(q-1)//d+1
    order=sorted(range(n),key=lambda i:(i//d+c*min(i%d,d-1-i%d),i))
    rank=[0]*n
    for a,i in enumerate(order):rank[i]=a
    return rank


def small_cases():
    cases=prefix_passes=ties=quarter_chains=0
    for d in (4,8,16):
        for q in range(d+1,66,d):
            K=d//2-1;n=(K+1)*q+d+1;x=profile(n,q,d)
            assert all(x[i]<x[i+d] for i in range(n-d))
            for g in range(n-1,q,-1):
                if g%d not in (0,1,d-1):continue
                c=(q-1)//d+1
                for i in range(n-g):
                    a=i//d+c*min(i%d,d-1-i%d)
                    j=i+g;b=j//d+c*min(j%d,d-1-j%d)
                    assert b>=a
                    if b==a:assert x[j]>x[i];ties+=1
                y,_,w,_=sortpass(x,g);assert y==x and w==0;prefix_passes+=1
            ell=d//4;selected=[r for r in range(q) if d//2<=r%d<3*d//4]
            assert len(selected)==(q-1)//4
            for r in selected:
                assert r+(ell-1)*q<n
                assert all(x[r+k*q]>x[r+(k+1)*q] for k in range(ell-1))
            _,_,target_w,_=sortpass(x,q)
            assert target_w>=len(selected)*ell*(ell-1)//2
            quarter_chains+=len(selected)
            start=d//2
            assert all(x[start+k*q]>x[start+(k+1)*q] for k in range(K))
            endpoint=start+K*q
            _,_,with_key,_=sortpass(x[:endpoint+1],q)
            _,_,without_key,_=sortpass(x[:endpoint],q)
            assert with_key-without_key==K
            cases+=1
    return dict(explicit_rank_profiles=cases,actual_inert_prefix_passes=prefix_passes,
                old_score_ties_checked=ties,simultaneously_reversed_quarter_chains=quarter_chains)


def main():
    summary=small_cases()
    base=Path('scratch_agent_coset_full_birth_orbit_61.cpp').read_text()
    first=base.index('    vector<int> indegree(n),rank(n,-1);')
    last=base.index('    assert(next==n);',first)+len('    assert(next==n);')
    replacement='''    int c=(q-1)/d+1;
    vector<pair<long long,int>> ordered(n);
    for(int i=0;i<n;i++)ordered[i]={1LL*(i/d)+1LL*c*min(i%d,d-1-i%d),i};
    sort(ordered.begin(),ordered.end());
    vector<int> rank(n);
    for(int a=0;a<n;a++)rank[ordered[a].second]=a;
    for(int i=0;i+d<n;i++)assert(rank[i]<rank[i+d]);'''
    generated=base[:first]+replacement+base[last:]
    generated=generated.replace('end==K*q','end==K*q+d/2')
    cpp=Path('scratch_agent_triangular_coset_full_orbit_61.cpp');cpp.write_text(generated)
    exe=cpp.with_suffix('.exe').resolve()
    subprocess.run([r'C:\msys64\mingw64\bin\g++.exe','-O2','-std=c++17',str(cpp),'-o',str(exe)],check=True,capture_output=True,text=True)
    rows=[];expected_hash=None;stage_inversions=None
    for name,file in (('unconstrained_lower','scratch-agent-coset-far-birth-diagnostic-audit-61.json'),
                      ('nested_lower','scratch-agent-nested-coset-full-birth-audit-61.json')):
        saved=json.loads(Path(file).read_text());n=saved['N'];q=saved['q'];d=16;K=d//2-1;word=saved['word']
        assert all(g%d in (0,1,d-1) for g in word if g>q)
        if stage_inversions is None:
            initial=profile(n,q,d);stage_inversions=0
            for r in range(q):
                values=initial[r:n:q]
                stage_inversions+=sum(a>b for k,a in enumerate(values) for b in values[k+1:])
        payload=f'{n} {q} {K} 3 {d} {len(word)}\n'+' '.join(map(str,word))+'\n'
        output=subprocess.run([str(exe)],input=payload,text=True,capture_output=True,check=True).stdout
        bands=[];passes=[];total=None
        for line in output.splitlines():
            p=line.split()
            if p[0]=='BAND':
                row=dict(zip(['M','passes','paid_passes','moves','Fdrop','birth','near_birth','far_birth','turning_credit'],map(int,p[1:10])))
                for k,v in zip(['normalized_depletion','normalized_birth','normalized_near','normalized_far'],p[10:14]):row[k]=float(v)
                row['F_after']=int(p[14]);bands.append(row)
            elif p[0]=='PASS':
                row=dict(zip(['q','moves','Fdrop','birth','near_birth','far_birth','turning_credit','F_after'],map(int,p[1:])))
                assert Fraction(row['Fdrop']+2*row['birth'],row['q'])-row['turning_credit']==row['moves'];passes.append(row)
            else:
                assert p[0]=='TOTAL'
                total=dict(zip(['mode','source_fnv64','initialF','moves','turning_credit'],map(int,p[1:6])))
                for k,v in zip(['normalized_depletion','normalized_birth','normalized_near','normalized_far'],p[6:]):total[k]=float(v)
        if expected_hash is None:expected_hash=total['source_fnv64']
        else:assert expected_hash==total['source_fnv64']
        target=next(p for p in passes if p['q']==q)
        assert target['moves']==stage_inversions
        exact_lower=(q-1)//4*(d//4)*(d//4-1)//2
        assert target['moves']>=exact_lower
        dep=sum((Fraction(p['Fdrop'],p['q']) for p in passes),Fraction())
        birth=sum((Fraction(p['birth'],p['q']) for p in passes),Fraction())
        far=sum((Fraction(p['far_birth'],p['q']) for p in passes),Fraction())
        assert dep+2*birth-total['turning_credit']==total['moves']
        budget=sum(n-g for g in word);total['W_over_B']=total['moves']/budget;total['far_over_B']=float(far/budget)
        rows.append(dict(name=name,N=n,q=q,d=d,K=K,budget=budget,total=total,bands=bands,paid_passes=passes,
                         exact_target_input_chain_inversions=stage_inversions,quarter_chain_target_lower=exact_lower,
                         exact_normalized_far=str(far)))
        print(json.dumps(dict(name=name,total=total)),flush=True)
    result=dict(all_checks_passed=True,summary=summary,rows=rows,
                scope='explicit d-sorted coset source and finite same-input comparisons; no arbitrary-input upper')
    Path('scratch-agent-triangular-coset-rank-profile-audit-61.json').write_text(json.dumps(result,indent=2))
    print(json.dumps(summary))


if __name__=='__main__':main()
