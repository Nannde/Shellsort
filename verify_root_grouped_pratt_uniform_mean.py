"""Independent literal all-N sorting and uniform-original expected cost audit."""
from itertools import combinations,permutations
from collections import Counter
from fractions import Fraction
from pathlib import Path
from math import log
import random,json
from scratch_root_grouped_pratt_uniform_mean import (
    pure_three_word,digit_weight,digit_at,binary_mean_moves,grouped_word,
    node_decomposition,full_mean_moves,binary_digit_decomposition)


def insert(x,word,check_two=False):
    a=list(x);W=C=R=0;N=len(x);stages=[]
    for g in word:
        root_records=min(g,N);previous=(W,C)
        for i in range(g,N):
            key=a[i];j=i
            while j>=g:
                C+=1
                if a[j-g]<key:break
                a[j]=a[j-g];j-=g;W+=1
            if j<g:root_records+=1
            a[j]=key
        wg=W-previous[0];cg=C-previous[1]
        assert cg==wg+N-root_records
        if check_two:
            assert root_records<=2*g
            assert all(a[i]<a[i+2] for i in range(N-2))
        R+=root_records;stages.append(dict(g=g,W=wg,C=cg,R=root_records))
    return tuple(a),W,C,R,stages


def uniform_binary(N):
    for E in combinations(range(N),(N+1)//2):
        s=set(E);O=[v for v in range(N) if v not in s]
        a=[0]*N;a[::2]=E;a[1::2]=O
        yield tuple(a)


def main():
    A=Counter();rng=random.Random(483);lab=[]
    for N in range(2,17):
        word=pure_three_word(N);total=0;count=0
        for x in uniform_binary(N):
            y,W,C,R,stages=insert(x,word,True)
            assert y==tuple(range(N))
            assert C==W+N*len(word)-R
            assert 0<=R<=2*sum(word)
            total+=W;count+=1
            A["all_small_uniform_binary_histories"]+=1
        assert Fraction(total,count)==binary_mean_moves(N)
        A["exact_literal_binary_mean_values"]+=1
    for e in range(0,20000):
        top=1;word=[]
        while top<2*e+1:
            word.append(top);top*=3
        s=e;fee=0
        for g in reversed(word):
            d=(s+(g-1)//2)//g
            s=(-1 if d%2 else 1)*(s-d*g);fee+=abs(d)
        assert s==0 and fee==digit_weight(e)
        assert sum(digit_at(e,j) for j in range(len(word)))==fee
        A["balanced_digit_actual_fold_calibrations"]+=1
    for j in range(0,9):
        p=3**(j+1);running=0
        assert sum(digit_at(e,j) for e in range(p))==2*p//3
        for e in range(1,p+1):
            running+=3*digit_at(e,j)-2
            assert abs(running)<=3*p
            A["exact_digit_prefix_discrepancies"]+=1
    for N in range(1,10):
        word=grouped_word(N)
        # Independent construction of the SAME smooth support.
        support=set()
        two=1
        while two<N:
            g=two
            while g<N:
                support.add(g);g*=3
            two*=2
        assert len(word)==len(set(word)) and set(word)==support
        totalW=totalC=totalR=0;count=0
        for x in permutations(range(N)):
            y,W,C,R,stages=insert(x,word)
            assert y==tuple(range(N))
            assert all(s["R"]<=2*s["g"] for s in stages)
            assert W<=N*len(word)/2
            assert C==W+N*len(word)-R
            totalW+=W;totalC+=C;totalR+=R;count+=1
            A["all_original_complete_grouped_histories"]+=1
        exactW=Fraction(totalW,count)
        assert exactW==full_mean_moves(N)
        assert Fraction(totalC,count)==exactW+N*len(word)-Fraction(totalR,count)
        A["exact_allN_original_mean_decompositions"]+=1
    for N in list(range(10,320))+[511,512,513,1024,2049,4096]:
        word=grouped_word(N)
        assert all(0<g<N for g in word)
        rows=node_decomposition(N)
        for row in rows:
            assert row["long_count"]*row["long"]+row["short_count"]*row["short"]==N
        for trial in range(3):
            x=list(range(N));rng.shuffle(x)
            y,W,C,R,stages=insert(x,word)
            assert y==tuple(range(N))
            assert all(s["W"]<=N/2 and s["R"]<=2*s["g"] for s in stages)
            A["larger_allN_literal_sorting_record_histories"]+=1
        decomposition=binary_digit_decomposition(N)
        assert decomposition["mean"]==binary_mean_moves(N)
        # Coarse finite constants calibrate the proved uniform O(N) error;
        # these checks alone do not prove the asymptotic.
        residual=float(binary_mean_moves(N))-N*log(N)/(6*log(3))
        assert abs(residual)<=20*N
        A["exact_weighted_digit_abel_decompositions"]+=1
        if N in (511,512,513,1024,2049,4096):
            mu=full_mean_moves(N)
            mainW=N*log(N)**2/(12*log(2)*log(3))
            assert abs(float(mu)-mainW)<=20*N*log(N)
            lab.append(dict(N=N,word=word,meanW=str(mu),meanW_float=float(mu),
                            W_leading=mainW,W_remainder_over_NlogN=(float(mu)-mainW)/(N*log(N)),
                            merger_meanW=str(binary_mean_moves(N))))
            A["larger_fullword_mean_calibrations"]+=1
    out=dict(scope="all-N fixed grouped Pratt sorting, uniform INPUT moves and actual record transfer",
             leanVerified=False,**dict(A))
    Path("scratch-root-grouped-pratt-uniform-mean-audit.json").write_text(
        json.dumps(out,indent=2),encoding="utf-8")
    Path("scratch-root-grouped-pratt-uniform-mean-lab.json").write_text(
        json.dumps(lab,indent=2),encoding="utf-8")
    print(json.dumps(out),flush=True)


if __name__=="__main__":main()
