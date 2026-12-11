"""Independent exact key-comparison audit of guarded source extraction."""
import random,json

def run(source,word):
    x=list(source);w=c=boundary=0
    n=len(x)
    for h in word:
        for j in range(h,n):
            key=x[j];k=j;moving=False
            while k>=h:
                c+=1
                if x[k-h]<=key:break
                x[k]=x[k-h];k-=h;w+=1;moving=True
            x[k]=key
            if moving and k<h:boundary+=1
    B=sum(max(0,n-h) for h in word)
    assert c==B+w-boundary
    return x,w,c,boundary

def source(p,n,guard):
    m=len(p);K=(n-guard)//m
    out=list(range(guard))
    for block in range(K):out.extend(guard+block*m+v for v in p)
    out.extend(range(len(out),n))
    return out,K

rng=random.Random(19620261011);generic=atoms=0
for n in range(3,45):
    for m in range(2,(n+1)//2+1):
        for _ in range(4):
            p=rng.sample(range(m),m)
            word=[rng.randrange(1,n) for j in range(8)]
            word.insert(rng.randrange(9),1)
            x,K=source(p,n,m-1)
            _,lw,_,_=run(p,[h for h in word if h<m])
            final,w,c,boundary=run(x,word)
            assert boundary==0 and w==K*lw
            assert c==sum(n-h for h in word)+K*lw
            assert final==list(range(n))
            generic+=1
for n in range(6,125):
    H=n//3
    p=list(range(1,2*H,2))+list(range(0,2*H,2))
    for _ in range(8):
        word=[rng.randrange(1,n) for j in range(12)]+[1]
        x,K=source(p,n,H)
        _,lw,_,_=run(p,word)
        final,w,c,boundary=run(x,word)
        assert boundary==0 and w==K*lw
        assert c==sum(n-h for h in word)+K*lw
        assert final==list(range(n))
        atoms+=1
print(json.dumps(dict(all_checks_passed=True,generic_guarded_inputs=generic,half_guarded_atoms=atoms)))
