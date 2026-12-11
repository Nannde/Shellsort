"""Independent exact standard-vs-guarded insertion equivalence audit."""
from itertools import permutations
from pathlib import Path
import json


def execute(original, word, guarded):
    a=list(original);W=C=B=Z=F=R=I=transfers=0
    for g in word:
        for i in range(g,len(a)):
            B+=1
            if guarded:
                C+=1
                if a[i]>=a[i-g]:
                    Z+=1
                    continue
            key=a[i];transfers+=1;j=i;w=0;failed=False
            if guarded:
                a[j]=a[j-g];j-=g;W+=1;w+=1;transfers+=1
            while j>=g:
                C+=1
                if key>=a[j-g]:failed=True;break
                a[j]=a[j-g];j-=g;W+=1;w+=1;transfers+=1
            a[j]=key;transfers+=1
            if w:I+=1
            else:Z+=1
            if w and failed:F+=1
            if not failed:R+=1
    assert C-W==Z+F and B==Z+I and I==F+R
    assert transfers==W+2*(I if guarded else B)
    return a,dict(W=W,C=C,B=B,Z=Z,F=F,R=R,I=I,transfers=transfers)


def main():
    histories=0;strict=0
    for n in range(2,8):
        words=[[1],[n-1,1],list(range(n-1,0,-1)),[g for g in (7,5,3,1) if g<n]]
        for word in words:
            for x in permutations(range(n)):
                a,c=execute(x,word,False);b,d=execute(x,word,True)
                assert a==b==sorted(x)
                assert all(c[key]==d[key] for key in ('W','C','B','Z','F','R','I'))
                assert c['transfers']-d['transfers']==2*c['Z']
                strict+=c['transfers']>d['transfers']
                histories+=1
    out=dict(status='PASS',histories=histories,strict_transfer_savings=strict,
             scope='exact source-level transfer and W/C/B equivalence; not hardware traffic')
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out))


if __name__=='__main__':main()
