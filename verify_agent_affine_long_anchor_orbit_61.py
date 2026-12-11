"""Long correct-anchor orbit via exact O(d log d) canonical folding.

All figures are finite periodic diagnostics. Every band uses exact r_m.
"""
import argparse,hashlib,json,math,random,time
from pathlib import Path
from verify_agent_affine_coset_band_energy_61 import step,registered_r
from verify_agent_affine_nested_anchor_search_61 import reflection_source,allowed,unimodal,character

def fold(v,q):
    d=len(v);s=q%d
    assert s in (1,d-1)
    order=[(j*s)%d for j in range(d)];P=d*q
    y=[v[a]+q*j for j,a in enumerate(order)]
    R=sorted(x%P for x in y)
    K=(sum(y)-sum(R))//P;c,h=divmod(K,d)
    z=R[h:]+[x+P for x in R[:h]]
    out=[0]*d
    for j,a in enumerate(order):out[a]=z[j]+c*P-q*j
    return out

def audit_fold():
    rng=random.Random(61);count=0
    for d in (4,8,16,32):
        for m in (64*d,256*d):
            v=reflection_source(m,d)
            for _ in range(32):
                q=rng.randrange(m//2,2*m);q+=(rng.choice((1,d-1))-q)%d
                out=fold(v,q);exact,L,S,K=step(v,q)
                assert out==exact
                v=out;count+=1
    return count

def run(k,d,mode,seed):
    rng=random.Random(seed);v=reflection_source(1<<k,d);C=d//2-1
    previous_positive=(1<<k)+1;bands=[];start=time.time();passes=0;minrange=1;minenergy=1
    minimum_edges=d;sha=hashlib.sha256();min_drop=1
    for exponent in range(k,7,-1):
        m=1<<exponent;r=registered_r(m)
        if 8*d>r or m<4*r*d:break
        Eenter=sum(x*x for x in v);v=fold(v,m-1);Ea=sum(x*x for x in v);maxdelta=0
        for j in range(r-1,-1,-1):
            first,count=allowed(m,r,d,j)
            if mode=='midpoint':index=count//2
            elif mode=='random':index=rng.randrange(count)
            elif mode=='alternating':index=0 if j%2 else count-1
            elif mode=='low':index=0
            elif mode=='high':index=count-1
            else:raise ValueError(mode)
            q=first+d*index;maxdelta=max(maxdelta,previous_positive-q)
            out=fold(v,q)
            assert all(out[a]+out[(C-a)%d]==0 for a in range(d))
            assert unimodal(out)
            v=out;previous_positive=q;passes+=1
            minrange=min(minrange,(max(v)-min(v))/(q*d))
            minenergy=min(minenergy,sum(x*x for x in v)/(q*q*d**3))
            diffs=[v[(a+1)%d]-v[a] for a in range(d)]
            minimum_edges=min(minimum_edges,sum(x>0 for x in diffs),sum(x<0 for x in diffs))
        Ee=sum(x*x for x in v)
        # Exact slope-energy interface for this band's actual maximum decrement.
        assert (d-1)*maxdelta<m//2
        lower_L=(Ea-Ee)/(2*m*d*maxdelta)
        fraction=lower_L/(r*d*d);min_drop=min(min_drop,fraction)
        bands.append(dict(exponent=exponent,r=r,Eenter=Eenter/(m*m*d**3),
                          Eanchor=Ea/(m*m*d**3),Eend=Ee/(m*m*d**3),
                          regular_L_lower_over_rd2=fraction,range_over_md=(max(v)-min(v))/(m*d),
                          plus_char=abs(character(v,m//2,1)),minus_char=abs(character(v,m//2,-1))))
        sha.update(','.join(map(str,v)).encode());sha.update(b'\n')
        if len(bands)%128==0:
            print(json.dumps(dict(progress_bands=len(bands),exponent=exponent,elapsed=time.time()-start,
                                  minrange=minrange,minenergy=minenergy,min_L_lower=min_drop)),flush=True)
    return dict(finite_periodic_diagnostic_only=True,k=k,d=d,mode=mode,seed=seed,
                exact_r_m=True,includes_every_negative_anchor=True,regular_passes=passes,
                elapsed_seconds=time.time()-start,minimum_range_over_qd=minrange,
                minimum_E_over_q2d3=minenergy,minimum_edges=minimum_edges,
                minimum_regular_L_lower_over_rd2=min_drop,state_chain_sha256=sha.hexdigest(),bands=bands)

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--k',type=int,default=1024)
    ap.add_argument('--d',type=int,default=16);ap.add_argument('--mode',default='midpoint');ap.add_argument('--seed',type=int,default=0)
    args=ap.parse_args();checked=audit_fold();audit=run(args.k,args.d,args.mode,args.seed)
    audit['fold_recurrence_comparisons']=checked
    name=f'scratch-agent-affine-long-anchor-k{args.k}-d{args.d}-{args.mode}-s{args.seed}-61.json'
    Path(name).write_text(json.dumps(audit,indent=2))
    print(json.dumps({k:v for k,v in audit.items() if k!='bands'},indent=2));print(name)

if __name__=='__main__':main()
