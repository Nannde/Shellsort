"""Independent record-envelope proof interface audit and frozen agent reproduction."""
from pathlib import Path
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch
import hashlib,importlib,json,random

def sha(n):return hashlib.sha256(Path(n).read_bytes()).hexdigest()
def H(e):
    a=0
    while e:
        d=(e+1)%3-1;e=(e-d)//3;a+=abs(d)
    return a

def D(k):return 0 if k==1 else ((k+2)*3**(k-2)-k)//2
def J(k):return (3**(k-1)+1)//2
def delta(k):return D(k+1)-D(k)
def main():
    frozen=['scratch-agent-integer-fold-variational-61.md','verify_agent_integer_fold_variational_61.py','scratch-agent-integer-fold-variational-audit-61.json','scratch-agent-integer-fold-record-envelope-61.md']
    before={n:sha(n) for n in frozen};captured={}
    def capture(path,data,*args,**kwargs):
        assert path.name==frozen[2];captured[path.name]=json.loads(data);return len(data)
    with patch.object(Path,'write_text',capture),redirect_stdout(StringIO()):
        importlib.import_module('verify_agent_integer_fold_variational_61').main()
    assert captured[frozen[2]]==json.loads(Path(frozen[2]).read_text(encoding='utf-8'))
    counts=dict(balanced_fold_edges=0,first_hit_levels=0,intercept_prefix_checks=0,all_j_record_envelopes=0,arbitrary_record_identities=0,big_integer_envelopes=0)
    limit=J(11);weights=[H(e) for e in range(limit+1)];prefix=[0]
    for a in weights[1:]:prefix.append(prefix[-1]+a)
    for k in range(1,12):
        j=J(k);assert weights[j]==k and max(weights[:j])<k
        assert k*j-prefix[j]==D(k)
        if k>=2:assert delta(k)==((2*k+7)*3**(k-2)-1)//2
        counts['first_hit_levels']+=1;counts['intercept_prefix_checks']+=1
    rng=random.Random(20261011)
    for m in list(range(1,513))+[rng.randrange(513,limit+1) for _ in range(140)]:
        q=1;word=[]
        while q<2*m:word.append(q);q*=3
        for e in range(1,m+1):
            z=e;action=0
            for q in reversed(word):
                d=(z+(q-1)//2)//q;z=(-1 if d%2 else 1)*(z-q*d);action+=abs(d)
            assert z==0 and action==weights[e];counts['balanced_fold_edges']+=1
        actual=max(prefix[j]+(m-j)*weights[j] for j in range(1,m+1))
        candidates=[k*m-D(k) for k in range(1,12) if J(k)<=m]
        assert actual==max(candidates);counts['all_j_record_envelopes']+=1
    for _ in range(4000):
        m=rng.randrange(1,100);A=[rng.randrange(31) for _ in range(m)];s=[0]
        for a in A:s.append(s[-1]+a)
        j=rng.randrange(1,m+1);K=max(A[:j]);i=A.index(K)+1
        lhs=s[i]+(m-i)*K-s[j]-(m-j)*A[j-1]
        rhs=sum(K-a for a in A[i:j])+(m-j)*(K-A[j-1])
        assert lhs==rhs>=0;counts['arbitrary_record_identities']+=1
    for power in range(1,101):
        m=10**power;k=1
        while J(k+1)<=m:k+=1
        vals=[i*m-D(i) for i in range(1,k+1)];best=max(vals);chosen=vals.index(best)+1
        assert chosen==1 or delta(chosen-1)<=m
        assert chosen==k or m<=delta(chosen)
        assert D(chosen)<=2*m
        counts['big_integer_envelopes']+=1
    assert before=={n:sha(n) for n in frozen}
    names=['scratch-root-pure-three-record-envelope.md','verify_root_pure_three_record_envelope.py']
    out=dict(all_checks_passed=True,exact_agent_audit_reproduced=True,frozen_unchanged=True,checks=counts,hashes={**before,**{n:sha(n) for n in names}},universal_word_optimality_claimed=False,lean_verified=False)
    Path('scratch-root-pure-three-record-envelope-audit.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8');print(json.dumps(out))
if __name__=='__main__':main()
