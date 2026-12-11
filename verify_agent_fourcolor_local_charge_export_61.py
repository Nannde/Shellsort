"""Exact retained examples and two-endpoint residue-ledger audit."""
import json,random
from pathlib import Path
from verify_agent_fixed_lag_weighted_contraction_61 import sort_gap,defect

def rank_lift(colors):
    n=len(colors);keys=[(n+1)*c+i for i,c in enumerate(colors)];x=[0]*n
    for rank,i in enumerate(sorted(range(n),key=keys.__getitem__)):x[i]=rank
    return x
def retained(x,p,h):return all(x[i]<=x[i+g] for g in (p,h) for i in range(len(x)-g))
def local_d(x,d,l,u):
    pos=[i for i,v in enumerate(x) if l<=v<u]
    return sum(x[i]-x[j] for i in pos for j in pos if i<j and (j-i)%d==0 and x[i]>x[j])
def targets(x,q,l,m,u):
    return sum(m<=x[i]<u and l<=x[j]<m for i in range(len(x)) for j in range(i+q,len(x),q))

def exported(M,ell,r=128):
    d=4;p,h,q=M+1,M-1,M-ell;v=3*q;n=v+1
    P=[M-3*ell-2,M-3*ell,M-3*ell+2,2*M-3*ell-1,2*M-3*ell+1]
    prefix=sorted(P+[1]);assert len(set(prefix))==6 and min(P)>1
    order=prefix+[v,0];marked=set(order);order.extend(i for i in range(n) if i not in marked)
    x=[0]*n
    for rank,i in enumerate(order):x[i]=rank
    assert retained(x,p,h) and 3*q-h>=2*(p-q)
    assert x[0]==7 and x[v]==6 and x[h]>=8 and x[v-h]==5
    y=sort_gap(x,q)
    assert y[0]==6 and y[q]==7
    assert local_d(x,d,6,8)==local_d(y,d,6,8)==0
    assert targets(x,q,6,7,8)==1 and targets(y,q,6,7,8)==0
    assert x[h]>x[v] and (v-h)%d==0 and x[0]>x[v-h] and (v-h)%d==0
    row=dict(M=M,ell=ell,d=d,p=p,h=h,q=q,N=n,J=[6,8],initial_target_offset=3,
        target_lca_shifts=1,local_d_before=0,local_d_after=0,
        upper_bridge_rank=x[h],lower_bridge_rank=x[v-h],target_ranks=[7,6])
    if M>=16*r*d:
        assert M<=8*r*ell<=3*M and (p-q)*r<=2*M
        row['central_high_fit']=dict(r=r,loss=ell,lower=M/(8*r),upper=3*M/(8*r))
    return row

def signature(colors,d,q):
    y=sort_gap(colors,q);n=len(colors)
    counts=lambda g:[[sum(colors[i]==c for i in range(a,n,g)) for c in range(4)] for a in range(g)]
    cuts=[]
    for t in range(3):
        b=[int(c>t) for c in colors];out=[int(c>t) for c in y]
        c=[-sum(1-b[i] for i in range(a,n,d)) for a in range(d)]
        cp=[-sum(1-out[i] for i in range(a,n,d)) for a in range(d)]
        moment=sum((i//d)*(out[i]-b[i]) for i in range(n))
        drop=defect(b,d)-defect(out,d)
        assert 2*drop==2*moment+sum(v*v-u*u for u,v in zip(c,cp))
        cuts.append(dict(old_charge=c,new_charge=cp,moment=moment,drop=drop,
                         Iq=defect(b,q),K=sum(b[i]>out[i] for i in range(n))))
    return dict(d_counts=counts(d),q_counts=counts(q),
        color_position_moments=[sum(i for i,c in enumerate(colors) if c==t) for t in range(4)],
        output=y,cuts=cuts)

def count_d(x,d,l,u):
    return sum(l<=x[i]<u and l<=x[j]<u and x[i]>x[j] for i in range(len(x)) for j in range(i+d,len(x),d))
def ledger(x,u,v,d,l,z):
    a,b=x[u],x[v];r,s=u%d,v%d;assert a>b and r!=s
    def F(rr,cut,t):
        return sum(i not in (u,v) and i%d==rr and l<=value<z and
                   ((i<cut and value>t) or (i>cut and value<t)) for i,value in enumerate(x))
    predicted=int(l<=a<z)*(F(r,u,a)-F(s,v,a))+int(l<=b<z)*(F(s,v,b)-F(r,u,b))
    y=x[:];y[u],y[v]=y[v],y[u]
    actual=count_d(x,d,l,z)-count_d(y,d,l,z)
    assert predicted==actual

def fourcolor_ledger(x,u,v,d,l,m,z):
    a,b=x[u],x[v];r,s=u%d,v%d;assert a>b and r!=s
    color=lambda t:0 if t<l else 1 if t<m else 2 if t<z else 3
    def G(rr,cut,c):
        if c not in (1,2):return 0
        return sum(i not in (u,v) and i%d==rr and
            ((c==1 and i<cut and m<=value<z) or (c==2 and i>cut and l<=value<m))
            for i,value in enumerate(x))
    aa,bb=color(a),color(b)
    predicted=G(r,u,aa)-G(s,v,aa)+G(s,v,bb)-G(r,u,bb)
    C=lambda arr:sum(m<=arr[i]<z and l<=arr[j]<m for i in range(len(arr)) for j in range(i+d,len(arr),d))
    y=x[:];y[u],y[v]=y[v],y[u]
    assert predicted==C(x)-C(y)

def main():
    rows=[exported(32,3),exported(32768,35)]
    d,p,h,q=4,9,7,5
    a=[2,0,0,0,1,1,0,3,3,3,3,3,3,2,3,3]
    b=[1,0,0,0,3,2,0,3,2,1,3,3,3,3,3,3]
    assert retained(a,p,h) and retained(b,p,h) and 3*q-h==2*(p-q)
    sa,sb=signature(a,d,q),signature(b,d,q);assert sa==sb
    xa,xb=rank_lift(a),rank_lift(b);assert retained(xa,p,h) and retained(xb,p,h)
    ca,cb=targets(xa,q,4,6,8),targets(xb,q,4,6,8);assert (ca,cb)==(1,0)
    shifts=lambda x:sum(x[i]>x[j] for i in range(len(x)) for j in range(i+q,len(x),q))
    assert (shifts(xa),shifts(xb))==(2,1)
    collision=dict(d=d,p=p,h=h,q=q,J=[4,8],split=6,color_a=a,color_b=b,
        permutation_a=xa,permutation_b=xb,shared_signature=sa,lca_cost_a=ca,lca_cost_b=cb,
        total_shifts_a=2,total_shifts_b=1)
    rng=random.Random(61008);checks=0
    for n in (8,16,24):
        for _ in range(500):
            x=list(range(n));rng.shuffle(x);u,v=sorted(rng.sample(range(n),2));d=rng.randrange(2,n)
            if x[u]<=x[v] or u%d==v%d:continue
            l,m,z=sorted(rng.sample(range(n+1),3));ledger(x,u,v,d,l,z)
            fourcolor_ledger(x,u,v,d,l,m,z);checks+=1
    audit=dict(all_checks_passed=True,export_examples=rows,charge_state_collision=collision,
        exact_two_endpoint_ledger_checks=checks,exact_fourcolor_node_ledger_checks=checks,
        scope='Two retained gaps; pure intra-LCA defect charge and aggregated three-cut state fail. Richer ancestor/channel Carleson payment remains open.')
    Path('scratch-agent-fourcolor-local-charge-export-audit-61.json').write_text(json.dumps(audit,indent=2))
    print(dict(all_checks_passed=True,export_examples=rows,collision_lca_costs=[ca,cb],ledger_checks=checks))

if __name__=='__main__':main()
