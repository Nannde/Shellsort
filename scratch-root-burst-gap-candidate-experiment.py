"""Whole-word tests of a specified Poonen-scan-order burst candidate.

Exploration, not a worst-case upper proof. Inputs are initialized once and
all gaps execute. No frozen verifier or audit is imported or rewritten.
"""
from pathlib import Path
import hashlib
import json
import random
import subprocess

ROOT=Path(__file__).resolve().parent


def candidate(n, seed=332061):
    H=(n-1).bit_length()
    K=(H+1).bit_length()  # ceil(log2(H+2))
    R=(H+K-1)//K
    rng=random.Random(seed+n*1000003)
    gaps={1}
    dense=set()
    for j in range(H):
        m=1<<(H-j)
        if m<n:
            gaps.add(m)
        if 0<m-1<n:
            gaps.add(m-1)
        if j%K==0:
            low, high=m//2,m
            count=min(R, high-low)
            for t in range(count):
                left=low+t*(high-low)//count
                right=low+(t+1)*(high-low)//count
                q=rng.randrange(left,right)
                if 0<q<n:
                    gaps.add(q)
                    dense.add(q)
    Q=sorted(gaps,reverse=True)
    assert Q[-1]==1 and len(Q)==len(set(Q))
    assert len(Q)<=2*H+((H+K-1)//K)*R+1
    return Q,dict(H=H,K=K,R=R,denseGaps=sorted(dense,reverse=True))


def inputs(n, Q):
    out=[]
    def add(name, values):
        assert len(values)==n
        out.append((name,values))
    add('identity',list(range(n)))
    add('reverse',list(range(n-1,-1,-1)))
    add('halfrotation',list(range(n//2,n))+list(range(n//2)))
    H=(n-1).bit_length()
    add('bitreverse',[int(f'{i:0{H}b}'[::-1],2) for i in range(n)])
    for seed in range(5):
        x=list(range(n));random.Random(seed+332).shuffle(x)
        add(f'random-{seed}',x)
    for d in [4,8,16,32,64,128]:
        if d>=n//4:
            continue
        add(f'lex-period-{d}',[(i%d)*n+i for i in range(n)])
        # Distinct integer affine keys. Each has the same residue as i mod d.
        for m in [1<<(H-2),1<<max(1,H-(H+1).bit_length()),
                  1<<max(1,H-2*(H+1).bit_length())]:
            if m<d:
                continue
            add(f'tent-period-{d}-scale-{m}',
                [i+(m-d)*min(i%d,d-1-i%d) for i in range(n)])
    for fraction in [3,5,7]:
        cut=n//fraction
        add(f'reversed-tail-{cut}',list(range(cut))+list(range(n-1,cut-1,-1)))
    for scale in [16,64,256,1024]:
        if scale>=n:
            continue
        add(f'reverse-blocks-{scale}',
            [i//scale*scale+scale-1-i%scale for i in range(n)])
    return out


def literal(x,Q):
    # Rank-compress exactly as the runner, then count literal comparisons.
    order=sorted(range(len(x)),key=lambda i:(x[i],i))
    a=[0]*len(x)
    for r,i in enumerate(order):a[i]=r
    W=C=0;rows=[]
    for q in Q:
        w=c=0
        for i in range(q,len(a)):
            v,j=a[i],i
            while j>=q:
                c+=1
                if a[j-q]<=v:break
                a[j]=a[j-q];j-=q;w+=1
            a[j]=v
        W+=w;C+=c;rows.append(w)
    assert a==list(range(len(a)))
    return W,C,rows


def run_batch(exe,n,Q,cases):
    payload=f'{n} {len(Q)} {len(cases)}\n'+' '.join(map(str,Q))+'\n'
    payload+='\n'.join(' '.join(map(str,x)) for _,x in cases)+'\n'
    p=subprocess.run([str(exe)],input=payload,text=True,capture_output=True,check=True)
    rows=[json.loads(line) for line in p.stdout.splitlines()]
    assert len(rows)==len(cases)
    for row,(name,x) in zip(rows,cases):
        row['input']=name
        if n<=256:
            W,C,moves=literal(x,Q)
            assert (row['W'],row['C'],row['passMoves'])==(W,C,moves)
        assert row['B']==sum(n-q for q in Q)
    return rows


def main():
    cpp=ROOT/'scratch_root_burst_gap_candidate_runner.cpp'
    exe=cpp.with_suffix('.exe')
    subprocess.run([r'C:\msys64\mingw64\bin\g++.exe','-O2','-std=c++17',
                    str(cpp),'-o',str(exe)],check=True,capture_output=True)
    # Literal verification includes all input families at each small N.
    small=0
    for n in [32,64,128,256]:
        Q,_=candidate(n)
        small+=len(run_batch(exe,n,Q,inputs(n,Q)))
    sweep=[]
    for n in [2048,8192,32768,131072]:
        Q,params=candidate(n)
        rows=run_batch(exe,n,Q,inputs(n,Q))
        worst=max(rows,key=lambda row:row['C'])
        sweep.append(dict(n=n,parameters=params,gaps=Q,
                          gapSHA256=hashlib.sha256(','.join(map(str,Q)).encode()).hexdigest(),
                          inputCount=len(rows),worstInput=worst['input'],
                          worstMoves=worst['W'],worstComparisons=worst['C'],
                          mandatoryScans=worst['B'],rows=rows))
        print(json.dumps({k:v for k,v in sweep[-1].items()
                          if k not in ('parameters','gaps','rows')}),flush=True)
    audit=dict(candidate='bursts R=ceil(H/K), period K=ceil(log2(H+2)), dyadic/-1 fillers',
               smallLiteralOrbits=small,sweep=sweep,
               scope='Finite whole-orbit evidence only; all-input complexity unproved.')
    (ROOT/'scratch-root-burst-gap-candidate-experiment.json').write_text(
        json.dumps(audit,indent=2),encoding='utf-8')


if __name__=='__main__':main()
