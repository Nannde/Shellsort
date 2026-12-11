"""Unregistered same-marker sensitivity at every cyclic window length.

Pure formulas; no registered files or audits are written. The matching
premises q,q+1,2g,3g are required for BOTH adjacent rank states.
"""
from scratch_root_anchored_rank_transfer import _ideal


def chips(a):
    return (2+a[-1]-a[0],)+tuple(1+a[r-1]-a[r] for r in range(1,len(a)))


def step(a,r,g):
    q=len(a);t,s=divmod(g,q)
    raw=tuple(v+int(i==r) for i,v in enumerate(a))
    if not _ideal(a,(q,q+1,2*g,3*g)) or not _ideal(raw,(q,q+1,2*g,3*g)):
        raise ValueError('both actual adjacent rank ideals must hold all parents')
    e=tuple(a[j]-a[(j-s)%q]-t-int(j<s) for j in range(q))
    u=tuple(max(v,0) for v in e)
    b=tuple(a[j]-u[j]+u[(j+s)%q] for j in range(q))
    left=int(e[r]>=0);right=int(e[(r+s)%q]>0)
    assert left+right<=1
    k=(r-s*left+s*right)%q
    z,zp=chips(a),chips(b);profiles=[]
    pos=lambda v:max(0,v)
    for L in range(1,q):
        A=sum(z[(r-j)%q] for j in range(L))
        B=sum(z[(r+L-j)%q] for j in range(L))
        Ap=sum(zp[(k-j)%q] for j in range(L))
        Bp=sum(zp[(k+L-j)%q] for j in range(L))
        if left:
            X=pos(-e[(r-L)%q])-pos(e[(k-L)%q])
            Y=pos(-e[(r+L)%q])-pos(e[(k+L)%q])
            assert X>=0 and Y>=0 and (Ap,Bp)==(A+X,B-Y)
        elif right:
            X=pos(-e[(k-L)%q])-pos(e[(k+s-L)%q])
            Y=pos(-e[(k+L)%q])-pos(e[(k+s+L)%q])
            assert X>=0 and Y>=0 and (Ap,Bp)==(A-X,B+Y)
        else:
            X=Y=None
            assert Ap==A-u[(r-L)%q]+u[(r+s-L)%q]
            assert Bp==B+u[(r+L)%q]-u[(r+s+L)%q]
        assert A>=1 and Ap>=1 and min(B,Bp)>=0
        profiles.append(dict(L=L,A=A,B=B,Ap=Ap,Bp=Bp,X=X,Y=Y))
    before_sum=sum(v['A'] for v in profiles)
    after_sum=sum(v['Ap'] for v in profiles)
    assert before_sum==q*(q-1)//2+q-1+sum(a)-(r+q*a[r])
    assert after_sum==q*(q-1)//2+q-1+sum(b)-(k+q*b[k])
    assert after_sum-before_sum==g*(left-right)
    if left or right:
        assert sum(abs(v['Ap']-v['A']) for v in profiles)==g
    return dict(output=b,residue=k,left=left,right=right,profiles=profiles)


if __name__=='__main__':
    from scratch_root_anchored_rank_transfer import build_anchored_rank_transfer
    out=dict(actual_marked_passes=0,window_sensitivities=0,left=0,right=0,stationary=0)
    for q in range(2,8):
        G=build_anchored_rank_transfer((q,q+1),(),max_states=10000,max_edge_work=100000000)
        assert G['status']=='exact'
        c=q*(q-1)
        for a in G['states']:
            for g in range(max(1,c//2),c+q):
                for r in range(q):
                    raw=tuple(v+int(i==r) for i,v in enumerate(a))
                    if not _ideal(raw,(q,q+1,2*g,3*g)):continue
                    d=step(a,r,g)
                    out['actual_marked_passes']+=1
                    out['window_sensitivities']+=len(d['profiles'])
                    out['left' if d['left'] else 'right' if d['right'] else 'stationary']+=1
        print(dict(q=q,**out,scope='exact formula checks only, no ordinary fee bound'),flush=True)
