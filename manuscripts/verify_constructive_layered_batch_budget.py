"""Exact symbolic and ordinary audit of descending active residue batches."""
from pathlib import Path
import json


def smooth(n):
    result=set();x=1
    while x<n:
        y=x
        while y<n:result.add(y);y*=3
        x*=2
    return result


def family(T,s=None):
    certified=s is None
    if s is None:
        s=5
        while 2**(s-5)<8*(s*T+2)**2:s+=1
    D=2**s;L=D//32;n=2*D**T;b=0
    while 3**(b+1)<=D:b+=1
    ternary=3**b;P=smooth(n);selected=set();word=[];rows=[];oldB=0
    for i in range(1,T+1):
        previous=n//D**(i-1);q=previous//D;h=ternary*q//2
        assert previous<6*h and 2*h<=previous
        assert h+(L-1)*q<previous and h+(L-1)*q<2*h
        assert h%q==q//2 and q>=2
        prefixB=sum(n-g for g in word);new=[]
        for target in(q,h):
            candidates=sorted((target*z for z in smooth((n-1)//target+1) if target*z<n),reverse=True)
            for g in candidates:
                if any(g%a==0 for a in selected):continue
                assert all(p>=n or any(p%a==0 for a in selected) for p in(2*g,3*g))
                selected.add(g);word.append(g);new.append(g)
        BQ=sum(n-g for g in new)
        BG=L*(n-h)-q*L*(L-1)//2
        assert 3*BG>=n*L
        assert prefixB+BQ<=sum(n-g for g in P)
        if certified:
            assert L>=8*len(P)
            assert 2*BG>4*BQ+prefixB
        # Prior compressed gaps cannot already hold any original batch gap.
        prior=word[:-len(new)] if new else word
        assert not prior or min(prior)==previous
        assert min(word)==q
        rows.append(dict(i=i,q=q,h=h,count=L,step=q,last=h+(L-1)*q,
                         current_prefix_scans=prefixB,original_batch_scans=BG,
                         replacement=new,replacement_scans=BQ,
                         twice_certified_margin=2*BG-4*BQ-prefixB))
        oldB+=BG
    suffix=[3**j for j in range(b-1,-1,-1)]
    for g in suffix:
        assert g not in selected
        assert all(p>=n or any(p%a==0 for a in selected) for p in(2*g,3*g))
        selected.add(g);word.append(g)
    assert selected==P and len(selected)==len(word)
    result=dict(T=T,s=s,D=D,L=L,n=n,certified=certified,rows=rows,suffix=suffix,
                new_word=word,new_scans=sum(n-g for g in word),
                original_scans=oldB+sum(n-g for g in suffix),pratt_count=len(P))
    return result


def literal(x,word):
    a=list(x);n=len(a);W=C=B=R=0
    for g in word:
        for i in range(g,n):
            v=a[i];j=i;z=0;B+=1
            while j>=g:
                C+=1
                if a[j-g]<=v:break
                a[j]=a[j-g];j-=g;W+=1;z+=1
            a[j]=v;R+=int(z>0 and j<g)
    assert a==sorted(x) and C==B+W-R
    return dict(W=W,C=C,B=B,R=R)


def main():
    certified=[family(T) for T in(1,2,3,4)]
    toy=family(2,5);n=toy['n'];old=[r['h']+j*r['q'] for r in toy['rows'] for j in range(toy['L'])]+toy['suffix']
    S={0};checked=0
    def add_to(state,g):
        for x in range(g,n):
            if x-g in state:state.add(x)
    for row in toy['rows']:
        original=set(S)
        for j in range(toy['L']):
            h=row['h']+j*row['q'];assert h not in original
            add_to(original,h);checked+=1
        for h in row['replacement']:
            assert h not in S and all(p>=n or p in S for p in(2*h,3*h))
            add_to(S,h)
        assert original<=S
    for h in toy['suffix']:
        assert h not in S and all(p>=n or p in S for p in(2*h,3*h))
        add_to(S,h)
    assert S==set(range(n))
    actual=[]
    for x in(list(range(n-1,-1,-1)),list(range(n//2,n))+list(range(n//2))):
        actual.append(dict(original=literal(x,old),replacement=literal(x,toy['new_word'])))
    result=dict(status='PASS',certified_families=certified,independent_active_batch_checks=checked,
                toy_structure=dict(family=toy,actual=actual,scope='Small structural audit; budget condition is NOT asserted.'),
                scope='All-size active-batch replacement family; large certified cases use exact arithmetic, not array execution.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(dict(status='PASS',certified=[dict(T=r['T'],s=r['s'],n_bits=r['n'].bit_length(),
          original_requests=r['T']*r['L'],replacement_requests=len(r['new_word']),
          every_margin_positive=all(x['twice_certified_margin']>0 for x in r['rows'])) for r in certified],
          toy_n=n,actual_complete_histories=4)))


if __name__=='__main__':main()
