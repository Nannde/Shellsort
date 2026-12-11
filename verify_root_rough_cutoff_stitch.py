"""Finite ordinary original-input audit of the smooth-cutoff guarded lift.

No old source or insertion checker is imported. The all-size smooth-only
lower is the existing AW theorem, not inferred from these experiments.
"""
from pathlib import Path
import json
import random


def smooth(n):
    out=set();a=1
    while a<n:
        b=a
        while b<n:out.add(b);b*=3
        a*=2
    return out


def source(k):
    q=1<<k;length=100*3**k;digits={}
    for bits in range(q):
        w=sum((1<<a)*3**(k-a) for a in range(k) if bits>>a&1)
        assert w%q not in digits
        digits[w%q]=(w,bits)
    raw=[]
    for i in range(length):
        w,bits=digits[i%q];t=(i-w)//q
        raw.append(t*q+q-1-bits)
    assert len(set(raw))==length
    ranks={v:i for i,v in enumerate(sorted(raw))}
    return [ranks[v] for v in raw]


def execute(a,word,rough=frozenset(),require_sorted=True):
    a=list(a);n=len(a);W=C=B=R=0;rough_passes=0
    for g in word:
        before=W
        for i in range(g,n):
            key,j=a[i],i;shifts=0;B+=1
            while j>=g:
                C+=1
                if a[j-g]<key:break
                a[j]=a[j-g];j-=g;W+=1;shifts+=1
            a[j]=key
            R+=int(shifts>0 and j<g)
        if g in rough:
            assert W==before
            rough_passes+=1
    assert C==B+W-R
    if require_sorted:assert a==sorted(a)
    return dict(W=W,C=C,B=B,R=R,TOTAL=W+C+B,rough_passes=rough_passes,
                output=None if require_sorted else a)


def closure(n,word):
    s={0}
    for g in word:
        for i in range(g,n):
            if i-g in s:s.add(i)
    return s


def temporal_audit():
    rng=random.Random(103103);rows=[]
    for k in range(1,5):
        z=source(k);m=len(z);n=4*m+1
        base=sorted(smooth(m)-{1},reverse=True)
        prefixes=[base,[g for g in base if g>=max(2,3**k)],rng.sample(base,min(5,len(base)))]
        for prefix in prefixes:
            # A globally legal rough prefix pass is locally vacuous. The
            # temporal theorem assumes only local smoothness below m.
            prefix=[m+1]+prefix
            assert m+1 not in smooth(n)
            s=closure(m,prefix)
            missing=sorted(smooth(m)-s,reverse=True)
            H=len(missing)
            entry=execute(z,prefix,require_sorted=False)
            # The real diagnostic comparison run uses OLD conditional Pratt completion.
            y=entry['output'];completion=execute(y,missing)
            # Verify actual parent orders and the matching bound pass by pass,
            # without relying just on the summed numerical inequality.
            diagnostic=list(y);matching_moves=0;held=set(s)
            for h in missing:
                for parent in (2*h,3*h):
                    assert parent>=m or parent in held
                    assert all(diagnostic[i-parent]<diagnostic[i]
                               for i in range(parent,m))
                step=execute(diagnostic,[h],require_sorted=False)
                capacity=(m//(2*h))*h+max(0,m%(2*h)-h)
                assert step['W']<=capacity<=m//2
                matching_moves+=step['W'];diagnostic=step['output']
                for i in range(h,m):
                    if i-h in held:held.add(i)
            assert diagnostic==sorted(z) and matching_moves==completion['W']
            local_lower_num=m*(k*(k+3)-4*H)
            assert 8*entry['W']>=local_lower_num
            assert 2*completion['W']<=m*H
            assert 8*(entry['W']+completion['W'])>=m*k*(k+3)
            guard=m-1;copies=(n-guard)//m;original=list(range(guard))
            for _ in range(copies):
                offset=len(original);original.extend(offset+v for v in z)
            original.extend(range(len(original),n))
            p=execute(original,prefix,require_sorted=False)
            assert p['W']==copies*entry['W'] and p['R']==0
            word=prefix+[5,7,11,5,1]
            full=execute(original,word)
            assert full['W']>=p['W'] and full['R']==0
            assert full['C']==full['B']+full['W']
            if k*(k+3)>=4*H:
                assert 16*full['W']>=n*(k*(k+3)-4*H)
            conductor=1+max(set(range(m))-s,default=-1)
            if k>=4 and conductor**4<=3**k:
                assert 32*entry['W']>=m*k*k
                assert 64*full['W']>=n*k*k
            rows.append(dict(k=k,m=m,n=n,prefix=prefix,missing_smooth_count=H,
                             conductor=conductor,prefix_moves=p['W'],
                             completion_moves=completion['W'],whole_cost=full))
    return rows


def record_minimum_audit():
    """Literal paid-prefix witnesses for arbitrary strict minimum drops."""
    cases=0;largest=0
    for n in range(4,65):
        for a in sorted({2,3,n//3,n//2,n-1,n}):
            if not 2<=a<=n:continue
            for g in sorted({1,max(1,a//3),a-1}):
                x=[]
                for start in range(0,n,a):
                    end=min(start+a,n)
                    if end-start==a:x.extend(range(end-1,start-1,-1))
                    else:x.extend(range(start,end))
                prefix=[a,min(n,a+1),n,a]
                entered=execute(x,prefix,require_sorted=False)
                assert entered['W']==0 and entered['output']==x
                fee=execute(x,[g],require_sorted=False)
                local=sum((a-1-r)//g*((a-1-r)//g+1)//2 for r in range(min(g,a)))
                assert fee['W']==(n//a)*local
                assert 4*g*fee['W']>=n*a-2*n*g
                whole=execute(x,prefix+[g,1])
                assert whole['W']>=fee['W'] and whole['C']>=fee['W']
                cases+=1;largest=max(largest,n)
    return dict(status='PASS',actual_drop_cases=cases,largest_n=largest,
                scope='Real inert prefixes and exact reverse-block drop costs; S11 asymptotic conclusion also uses OLD S4--S9.')


def main():
    rng=random.Random(103102);rows=[]
    for k in range(1,5):
        local=source(k);m=len(local)
        for excess in (0,1,m//3):
            n=4*m+excess;guard=m-1;copies=(n-guard)//m
            original=list(range(guard))
            for _ in range(copies):
                offset=len(original);original.extend(offset+v for v in local)
            original.extend(range(len(original),n))
            core=smooth(n)
            rough=set()
            for lo in (m,2*m,3*m,n-3):
                g=next(g for g in range(lo,n) if g not in core)
                rough.add(g)
            word=sorted(core|rough,reverse=True)
            if excess:
                word.remove(1);rng.shuffle(word);word.extend([next(iter(rough)),2,1,2])
            local_word=[g for g in word if g<m]
            assert all(g in smooth(m) for g in local_word)
            small=execute(local,local_word)
            paid=execute(original,word,rough)
            assert 8*small['W']>=m*k*(k+3)
            assert paid['W']==copies*small['W']
            assert paid['R']==0 and paid['C']==paid['B']+paid['W']
            assert 16*paid['W']>=n*k*(k+3)
            assert paid['TOTAL']==2*paid['B']+2*paid['W']
            rows.append(dict(k=k,n=n,m=m,guard=guard,copies=copies,
                             word=word,rough=sorted(rough),local_cost=small,global_cost=paid))
    temporal=temporal_audit()
    epochs=[]
    for q in (1,5,11):
        k=1;z=source(k);ell=len(z);m=q*ell;n=4*m+1
        block=[q*z[t]+r for t in range(ell) for r in range(q)]
        guard=m-1;copies=(n-guard)//m;x=list(range(guard))
        for _ in range(copies):
            offset=len(x);x.extend(offset+v for v in block)
        x.extend(range(len(x),n))
        for shuffled in (False,True):
            local=sorted(smooth(n)-{1},reverse=True)
            if shuffled:rng.shuffle(local)
            stage=[q*s for s in local if q*s<n]+[q,q]
            # The prior acquisition's minimum gap is the real block length.
            prior=[m*s for s in sorted(smooth(n),reverse=True) if m*s<n]
            before=execute(x,prior,require_sorted=False)
            assert before['output']==x and before['W']==0
            entry=execute(x,prior+stage,require_sorted=False)
            assert all(entry['output'][i]<entry['output'][i+q] for i in range(n-q))
            assert 16*entry['W']>=n*k*(k+3)
            full=execute(x,prior+stage+[7,5,1])
            assert full['W']>=entry['W'] and full['R']==0
            assert full['C']==full['B']+full['W']
            epochs.append(dict(q=q,n=n,m=m,level=k,shuffled=shuffled,
                               prefix_moves=before['W'],stage_moves=entry['W'],whole=full))
    partial=[]
    for q in (1,5,11):
        k=3;z=source(k);ell=len(z);m=q*ell;n=4*m+1
        block=[q*z[t]+r for t in range(ell) for r in range(q)]
        guard=m-1;copies=(n-guard)//m;x=list(range(guard))
        for _ in range(copies):
            offset=len(x);x.extend(offset+v for v in block)
        x.extend(range(len(x),n))
        for omit in ({1},{1,2,3},{1,2,3,4}):
            local=list(smooth(ell)-omit);rng.shuffle(local)
            s=closure(ell,local);missing=sorted(smooth(ell)-s,reverse=True)
            H=len(missing);assert 1 not in s
            small=execute(z,local,require_sorted=False)
            proof_tail=execute(small['output'],missing)
            assert 2*proof_tail['W']<=ell*H
            lower=k*(k+3)-4*H
            assert lower>0 and 8*small['W']>=ell*lower
            prefix=[m+1,m]+[q*g for g in local]
            entry=execute(x,prefix,require_sorted=False)
            assert entry['W']==copies*q*small['W'] and entry['R']==0
            assert 16*entry['W']>=n*lower
            full=execute(x,prefix+[7,5,1])
            assert full['W']>=entry['W'] and full['R']==0
            assert full['C']==full['B']+full['W']
            partial.append(dict(q=q,k=k,n=n,block_length=m,missing=missing,
                                actual_prefix_moves=entry['W'],whole=full))
    record_drop=record_minimum_audit()
    out=dict(status='PASS',cases=len(rows),rows=rows,temporal_cases=temporal,epoch_cases=epochs,
             record_minimum_drops=record_drop,
             incomplete_scaled_prefix_cases=partial,
             scope='Actual same-input stitching and comparisons; smooth-only asymptotic premise reused from AW.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(dict(status='PASS',cases=len(rows),temporal_cases=len(temporal),epoch_cases=len(epochs),
                         incomplete_scaled_prefix_cases=len(partial),
                         largest_n=max(r['n'] for r in rows+epochs+partial),
                         total_moves=sum(r['global_cost']['W'] for r in rows),
                         rough_passes=sum(r['global_cost']['rough_passes'] for r in rows))))


if __name__=='__main__':main()
