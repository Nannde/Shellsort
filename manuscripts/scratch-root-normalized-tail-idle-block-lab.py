"""Mutable finite prefix-fixed family for the proposed T/m block gate."""
from pathlib import Path
from fractions import Fraction
import importlib.util
import json

spec=importlib.util.spec_from_file_location('balanced','scratch-root-balanced-burst-candidate.py')
balanced=importlib.util.module_from_spec(spec);spec.loader.exec_module(balanced)


def inv(values):
    def count(v):
        if len(v)<2:return v,0
        p=len(v)//2;l,L=count(v[:p]);r,R=count(v[p:]);i=j=0;w=L+R;out=[]
        while i<len(l) and j<len(r):
            if l[i]<r[j]:out.append(l[i]);i+=1
            else:out.append(r[j]);j+=1;w+=len(l)-i
        return out+l[i:]+r[j:],w
    return count(list(values))[1]


def tail(values):
    even=sorted(values[::2]);odd=sorted(values[1::2]);y=[z for pair in zip(even,odd) for z in pair]
    return inv(values[::2])+inv(values[1::2])+inv(y)


def main():
    rows=[]
    for H in [12,16,20,32,64,128,256,512,1024,2048]:
        n=1<<H;word,par=balanced.candidate(n);K=par['K']
        if K<3:continue
        d=1<<(K-3);m=n//(1<<K);A=2*m-2
        prefix=[g for g in word if g>=m]
        v=[A*(2*r-(d-1))//2 for r in range(d)]
        assert all(g+v[(r+g)%d]-v[r]>0 for g in prefix for r in range(d))
        block=[g for g in word if m<=g<2*m]
        assert block==[2*m-1,m]
        M=n//d
        I=sum((d-u)*(M*((((A+1)*u-1)//d))-
            (((A+1)*u-1)//d)*((((A+1)*u-1)//d)+1)//2) for u in range(1,d))
        exact=None
        if H<=20:
            x=[i+v[i%d] for i in range(n)]
            assert inv(x)==I
            T=tail(x);assert I<=3*T<=3*I
            exact=str(Fraction(T,4*n*m))
        row=dict(H=H,K=K,d=d,n=str(n),m=str(m),A=str(A),prefixPasses=len(prefix),
                 block= list(map(str,block)),ordinaryInversions=str(I),
                 lowerGateRatio=str(Fraction(I,12*n*m)),exactGateRatio=exact)
        rows.append(row);print(json.dumps(row),flush=True)
    Path('scratch-root-normalized-tail-idle-block-lab.json').write_text(json.dumps(rows,indent=2),encoding='utf-8')


if __name__=='__main__':main()
