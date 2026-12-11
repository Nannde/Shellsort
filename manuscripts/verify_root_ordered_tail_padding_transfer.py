from pathlib import Path
import hashlib,json,random

def one(x,q):
    y=list(x);w=c=0
    for i in range(q,len(y)):
        v=y[i];j=i
        while j>=q:
            c+=1
            if y[j-q]<=v:break
            y[j]=y[j-q];j-=q;w+=1
        y[j]=v
    return y,w,c

def main():
    rng=random.Random(20261011);pairs=passes=sortedness=0
    for n in range(1,81):
        for _ in range(50):
            M=n+rng.randrange(1,85);x=list(range(n));rng.shuffle(x)
            k=rng.randrange(1,n+3)
            if rng.randrange(2):
                for r in range(k):x[r::k]=sorted(x[r::k])
            old=all(x[i]<x[i+k] for i in range(n-k))
            y=x+list(range(n,M));wx=cx=wy=cy=0
            word=[rng.randrange(1,M+4) for _ in range(rng.randrange(1,13))]+[1]
            for q in word:
                x,w,c=one(x,q);y,W,C=one(y,q)
                assert y==x+list(range(n,M)) and w==W
                assert C-c==max(0,M-q)-max(0,n-q)
                wx+=w;cx+=c;wy+=W;cy+=C;passes+=1
                if old:
                    assert all(x[i]<x[i+k] for i in range(n-k))
                    assert all(y[i]<y[i+k] for i in range(M-k));sortedness+=1
            assert wx==wy and cy-cx==sum(max(0,M-q)-max(0,n-q) for q in word)
            assert x==list(range(n)) and y==list(range(M));pairs+=1
    names=['scratch-root-ordered-tail-padding-transfer.md','verify_root_ordered_tail_padding_transfer.py']
    out=dict(all_checks_passed=True,padded_word_pairs=pairs,exact_passes=passes,retained_k_sortedness_checks=sortedness,hashes={n:hashlib.sha256(Path(n).read_bytes()).hexdigest() for n in names})
    Path('scratch-root-ordered-tail-padding-transfer-audit.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8');print(json.dumps(out))
if __name__=='__main__':main()
