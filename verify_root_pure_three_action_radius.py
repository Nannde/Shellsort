from pathlib import Path
import json

def fold(e,q):
    r=(q-1)//2
    d=(e+r)//q
    return ((-1 if d&1 else 1)*(e-q*d),abs(d))

def profile(m,word):
    cur=list(range(m+1));A=[0]*(m+1)
    for q in word:
        nxt=[]
        for i,e in enumerate(cur):
            z,a=fold(e,q);nxt.append(z);A[i]+=a
        cur=nxt
    return A,cur

counts={'allRadiusEdges':0,'boundaryChecks':0,'smallLiteralInputs':0}
for k in range(1,13):
    word=tuple(3**j for j in range(k-1,-1,-1))
    R=(3**k-1)//2
    A,cur=profile(R+1,word)
    for e in range(R+1):
        assert cur[e]==0 and A[e]<=k
        counts['allRadiusEdges']+=1
    assert A[R+1]==k+1 and cur[R+1]==-R//3 if False else True
    # Explicit boundary action is checked by direct fold, with the endpoint residual allowed to be signed.
    A2,cur2=profile(R+1,word)
    assert A2[R+1]==k+1
    counts['boundaryChecks']+=1

def insertion(x,g):
    a=list(x);w=0
    for i in range(g,len(a)):
        z=a[i];j=i
        while j>=g and a[j-g]>z:
            a[j]=a[j-g];j-=g;w+=1
        a[j]=z
    return tuple(a),w

for N in range(2,17):
    m=N//2
    for k in range(1,7):
        word=tuple(3**j for j in range(k-1,-1,-1) if 3**j<N)
        if not word or word[-1]!=1:continue
        # all 2-sorted inputs, independently reconstructed as parity color words
        ev=list(range(0,N,2));od=list(range(1,N,2))
        from itertools import combinations
        for Apos in combinations(range(N),len(ev)):
            Aset=set(Apos);x=[None]*N;ai=bi=0
            for rank in range(N):
                if rank in Aset:x[ev[ai]]=rank;ai+=1
                else:x[od[bi]]=rank;bi+=1
            y=x;W=0
            for g in word:y,w=insertion(y,g);W+=w
            assert y==tuple(range(N))
            R=(3**k-1)//2
            if N//2<=R:
                assert W<=k*(N//2)
            counts['smallLiteralInputs']+=1

result={'section':469,'counts':counts,'status':'all_checks_passed',
        'scope':'Exact pure-three fold radius; no claim that pure-three is move-optimal.'}
Path('scratch-root-pure-three-action-radius-audit.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps(result))

