"""Reflected-Gray half-conductor Apéry words: pure fixed-word construction."""
def reflected_indices(size):
    cap=1
    while cap<size:cap*=2
    bits=cap.bit_length()-1
    out=[]
    for i in range(cap):
        x=i^(i>>1);r=0
        for _ in range(bits):r=2*r+(x&1);x>>=1
        if r<size:out.append(r)
    return tuple(out)

def build(q,exponent=1.35):
    w=[r*(q+1) for r in range(q)];c=q*(q-1);word=[];batches=[]
    while c>q**exponent:
        H=(c+1)//2;basis=[g for g in range(H,H+q)if g<w[g%q]]
        batch=[basis[i]for i in reflected_indices(len(basis))]
        start=len(word)
        for g in batch:
            assert 2*g>=w[2*g%q] and 3*g>=w[3*g%q]
            w=[min(w[r],g+w[(r-g)%q])for r in range(q)];word.append(g)
        nc=max(w)-q+1;assert nc<=H
        batches.append((c,nc,start,len(word)));c=nc
    return dict(q=q,word=tuple(word),batches=tuple(batches),apery=tuple(w),conductor=c,
                scope='input-independent genuinely paid fundamental-hole word; no asymptotic cost theorem')

if __name__=='__main__':
    from importlib.util import spec_from_file_location,module_from_spec
    s=spec_from_file_location('D','scratch-route-word-selection-direct-quotient.py');D=module_from_spec(s);s.loader.exec_module(D)
    for q in range(3,12):
        d=build(q);G=D.direct_quotient((q,q+1),d['word'],q=q,max_states=100000,max_edges=2000000,max_work=None)
        assert G['status']=='exact'
        worst=max(G['edges'],key=lambda e:e[3]);u,v,r,f=worst
        print(dict(q=q,states=len(G['states']),passes=len(d['word']),maxmarker=f,witness_state=G['states'][u],witness_residue=r),flush=True)
