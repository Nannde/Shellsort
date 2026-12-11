"""Correct same-orbit coset/mandatory-anchor search. Finite diagnostics only.

Does not edit/import-mutably the frozen single-band source or verifier.
"""
import argparse,cmath,hashlib,json,math,random,time
from pathlib import Path
from verify_agent_affine_coset_band_energy_61 import source,step,registered_r

def reflection_source(m,d):
    h=[min(a,d-1-a) for a in range(d)]
    pi=[d//2-1-a if a<d//2 else a for a in range(d)]
    v=[m*h[a]+pi[a]-a-(m//d)*sum(h) for a in range(d)]
    assert sum(v)==0 and sorted(pi)==list(range(d))
    assert all(v[a]+v[(d//2-1-a)%d]==0 for a in range(d))
    assert all(v[a]-v[(a-1)%d]<m-1 for a in range(d))
    return v

def allowed(m,r,d,j):
    lo=m//2+j*(m//2)//r;hi=m//2+(j+1)*(m//2)//r;w=hi-lo
    left=lo+(w+3)//4;right=lo+3*w//4
    first=left+(1-left)%d;count=(right-first)//d+1
    assert count>0
    return first,count

def character(v,q,s,freq=1):
    d=len(v)
    return sum(cmath.exp(2j*math.pi*freq*(a+s*(x/q))/d) for a,x in enumerate(v))/d

def unimodal(v):
    signs=[]
    for a in range(len(v)):
        diff=v[(a+1)%len(v)]-v[a]
        if diff:signs.append(1 if diff>0 else -1)
    return not signs or sum(signs[a]!=signs[(a+1)%len(signs)] for a in range(len(signs)))<=2

def run(k,d,mode,seed,reflect=True,maxbands=None):
    m0=1<<k;v=reflection_source(m0,d) if reflect else source(m0,d)
    rng=random.Random(seed);bands=[];chosen=[];unimodal_fail=None
    C=d//2-1;total=0;anchors=0;minreflection=0
    min_positive=d;min_negative=d;min_range=1
    for exponent in range(k,7,-1):
        m=1<<exponent;r=registered_r(m)
        if 8*d>r or m<4*r*d:break
        if maxbands is not None and len(bands)>=maxbands:break
        Eenter=sum(x*x for x in v)
        v,La,Sa,_=step(v,m-1);Ea=sum(x*x for x in v);anchors+=La
        diffs=[v[(a+1)%d]-v[a] for a in range(d)]
        min_positive=min(min_positive,sum(x>0 for x in diffs))
        min_negative=min(min_negative,sum(x<0 for x in diffs))
        min_range=min(min_range,(max(v)-min(v))/((m-1)*d))
        row=dict(exponent=exponent,r=r,anchorL=La,Eenter_scaled=Eenter/(m*m*d**3),
                 Eanchor_scaled=Ea/(m*m*d**3),anchor_minus_char=abs(character(v,m-1,-1)))
        Lband=0;qs=[];minimum_char=1;minimum_energy=1
        for j in range(r-1,-1,-1):
            first,count=allowed(m,r,d,j)
            if mode=='midpoint':index=count//2
            elif mode=='random':index=rng.randrange(count)
            elif mode=='low':index=0
            elif mode=='high':index=count-1
            elif mode=='alternating':index=0 if j%2 else count-1
            elif mode in ('greedy_energy','greedy_L'):
                indices={0,count-1,count//2}
                indices.update(rng.randrange(count) for _ in range(4))
                candidates=[]
                for index in sorted(indices):
                    q=first+d*index;out,L,S,_=step(v,q)
                    objective=sum(x*x for x in out) if mode=='greedy_energy' else L
                    candidates.append((objective,L,q,out))
                _,L,q,out=min(candidates,key=lambda z:z[:3])
                v=out;Lband+=L;qs.append(q)
                minimum_char=min(minimum_char,abs(character(v,q,1)))
                minimum_energy=min(minimum_energy,sum(x*x for x in v)/(q*q*d**3))
                diffs=[v[(a+1)%d]-v[a] for a in range(d)]
                min_positive=min(min_positive,sum(x>0 for x in diffs))
                min_negative=min(min_negative,sum(x<0 for x in diffs))
                min_range=min(min_range,(max(v)-min(v))/(q*d))
                if reflect:assert all(v[a]+v[(C-a)%d]==0 for a in range(d))
                if unimodal_fail is None and not unimodal(v):unimodal_fail=[exponent,j]
                continue
            else:raise ValueError(mode)
            q=first+d*index;v,L,S,_=step(v,q);Lband+=L;qs.append(q)
            minimum_char=min(minimum_char,abs(character(v,q,1)))
            minimum_energy=min(minimum_energy,sum(x*x for x in v)/(q*q*d**3))
            diffs=[v[(a+1)%d]-v[a] for a in range(d)]
            min_positive=min(min_positive,sum(x>0 for x in diffs))
            min_negative=min(min_negative,sum(x<0 for x in diffs))
            min_range=min(min_range,(max(v)-min(v))/(q*d))
            if reflect:assert all(v[a]+v[(C-a)%d]==0 for a in range(d))
            if unimodal_fail is None and not unimodal(v):unimodal_fail=[exponent,j]
        # Remaining two anchors are divisible by d and therefore inert.
        assert all(step(v,q)[1]==0 for q in (3*m//4,m//2))
        Eend=sum(x*x for x in v);total+=Lband
        row.update(L=Lband,L_over_rd2=Lband/(r*d*d),Eend_scaled=Eend/(m*m*d**3),
                   minimum_plus_char=minimum_char,minimum_E_over_q2d3=minimum_energy)
        bands.append(row);chosen.extend(qs)
    return dict(k=k,d=d,mode=mode,seed=seed,reflection_source=reflect,bands=bands,
                total_regular_L=total,total_anchor_L=anchors,
                periodic_cost_per_phase_per_residue=(total+anchors)/(d*sum(z['r']+3 for z in bands)),
                minimum_band_L_over_rd2=min(z['L_over_rd2'] for z in bands),
                minimum_Eanchor_scaled=min(z['Eanchor_scaled'] for z in bands),
                minimum_positive_edges=min_positive,minimum_negative_edges=min_negative,
                minimum_range_over_qd=min_range,
                unimodal_first_failure=unimodal_fail,
                gaps_sha256=hashlib.sha256(','.join(map(str,chosen)).encode()).hexdigest())

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--k',type=int,default=64)
    ap.add_argument('--d',type=int,default=16);ap.add_argument('--seeds',type=int,default=8)
    ap.add_argument('--maxbands',type=int);ap.add_argument('--greedy',action='store_true')
    ap.add_argument('--original',action='store_true');args=ap.parse_args()
    start=time.time();runs=[]
    modes=['midpoint','low','high','alternating']+(['greedy_energy','greedy_L'] if args.greedy else [])
    for mode in modes:runs.append(run(args.k,args.d,mode,0,not args.original,args.maxbands))
    for seed in range(args.seeds):runs.append(run(args.k,args.d,'random',seed,not args.original,args.maxbands))
    audit=dict(finite_diagnostic_only=True,elapsed_seconds=time.time()-start,runs=runs)
    name=f'scratch-agent-affine-nested-anchor-search-k{args.k}-d{args.d}-'+('original' if args.original else 'reflection')+'-61.json'
    Path(name).write_text(json.dumps(audit,indent=2))
    print(json.dumps([dict(mode=z['mode'],seed=z['seed'],bands=len(z['bands']),
                          min_L=z['minimum_band_L_over_rd2'],min_E=z['minimum_Eanchor_scaled'],
                          cost_density=z['periodic_cost_per_phase_per_residue'],
                          min_positive=z['minimum_positive_edges'],min_negative=z['minimum_negative_edges'],
                          min_range=z['minimum_range_over_qd'],
                          unimodal_fail=z['unimodal_first_failure']) for z in runs],indent=2))
    print(name)

if __name__=='__main__':main()
