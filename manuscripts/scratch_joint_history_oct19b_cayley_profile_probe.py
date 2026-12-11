"""Finite Cayley-price probe for weighted full-pass objective."""
import importlib.util, math
from functools import lru_cache
import numpy as np
spec=importlib.util.spec_from_file_location('p','scratch_joint_history_oct19b_full_weighted_profile.py')
p=importlib.util.module_from_spec(spec); spec.loader.exec_module(p)
def alpha_graph(n,edges):
    adj=[0]*n
    for d in edges:
        d%=n
        if d:
            for i in range(n): adj[i]|=1<<((i+d)%n)
    @lru_cache(None)
    def f(mask):
        if not mask:return 0
        i=(mask&-mask).bit_length()-1
        return max(f(mask&~(1<<i)),1+f(mask&~(1<<i)&~adj[i]))
    return f((1<<n)-1)
def cayley_rho(w,L):
    q=len(w); edges=[]
    for d in range(1,q):
        if L-d>=w[(L-d)%q] and L-q+d>=w[(L-q+d)%q]:edges.append(d)
    return (alpha_graph(q,edges)/q if edges else 1.,len(edges))
def compare(q):
    w=np.arange(q,dtype=np.int64)*(q+1); c=int(w.max())-q+1; a=[]
    for L in range(1,c):
        if L>=w[L%q]:continue
        r,e=cayley_rho(w,L); a.append((r,L,e))
    a.sort(); return dict(q=q,holes=len(a),best=a[:10],mean=float(np.mean([x[0] for x in a])))
def pass_prices(q):
    w=np.arange(q,dtype=np.int64)*(q+1); c=int(w.max())-q+1; out=[]
    for g in range(1,c):
        if g>=w[g%q]: continue
        z=0.; n=0
        for k in range(1,c//g+1):
            L=k*g
            if L>=w[L%q]: continue
            r,_=cayley_rho(w,L); z+=r; n+=1
        out.append((z+1,g,n))
    return sorted(out)[:12]
def dynamic(q, expo=1.35):
    w=np.arange(q,dtype=np.int64)*(q+1); total=0.; word=[]; target=q**expo
    while int(w.max())-q+1>target and len(word)<80:
        c=int(w.max())-q+1; best=None
        for g in range(1,c):
            if g>=w[g%q]:continue
            fee=1.;
            for k in range(1,c//g+1):
                L=k*g
                if L>=w[L%q]:continue
                fee+=cayley_rho(w,L)[0]
            wp=p.add_gap(w,g); cp=int(wp.max())-q+1
            score=((c-cp)/(fee),-fee,-g)
            if best is None or score>best[0]:best=(score,g,wp,cp,fee)
        if best is None:break
        _,g,w,cp,fee=best;word.append(g);total+=fee
    return dict(q=q,conductor=int(w.max())-q+1,passes=len(word),price=total,ratio=total/(math.log(q)**2),word=word)
if __name__=='__main__':
    for q in (4,8,16,24):
        print(compare(q),flush=True)
        print('passes',q,pass_prices(q),flush=True)
        print('dynamic',dynamic(q),flush=True)
