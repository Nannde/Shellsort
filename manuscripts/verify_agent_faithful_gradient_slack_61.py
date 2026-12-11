import random, json, math
from collections import Counter
D=16; C=7
random.seed(610235)

def reflect_delta(delta):
    return all(delta[(6-a)%D]==delta[a] for a in range(D))

def make_window(L,K):
    # positive cyclic block centered at edge 3, reflection invariant
    if K==7: pos=list(range(0,7))
    elif K==9: pos=[15]+list(range(0,8))
    else: raise ValueError
    assert all((6-a)%D in pos for a in pos)
    # random positive heights in [.4L,L]
    vals={a:random.randint(max(1,math.ceil(.4*L)),L) for a in pos}
    # enforce reflection on paired edges
    for a in pos: vals[(6-a)%D]=vals[a]
    neg=[a for a in range(D) if a not in pos]
    # interiors all -L; two boundary shoulders solve sum; search values near -L
    # pick symmetric endpoint pair under reflection
    base={a:-L for a in neg}
    # choose two boundary edges nearest positive block
    b1=(pos[0]-1)%D; b2=(pos[-1]+1)%D
    assert b1 in neg and b2 in neg and (6-b1)%D==b2
    P=sum(vals.values()); need=-P-sum(base.values())
    # add equal shoulder correction need/2; require integral
    if need%2: return None
    corr=need//2
    # correction can be either sign; retain exact source, test slack separately
    base[b1]+=corr;base[b2]+=corr
    delta=[base.get(a,vals.get(a)) for a in range(D)]
    if sum(delta)!=0 or not reflect_delta(delta): return None
    # build w and v=d*w-sumw
    w=[0]
    for a in range(D-1):w.append(w[-1]+delta[a])
    sw=sum(w);v=[D*ww-sw for ww in w]
    assert sum(v)==0 and all((v[a]-v[(a-1)%D])==D*delta[(a-1)%D] for a in range(D))
    return delta,v,pos

def fold(v,q):
    d=len(v);s=q%d; a=[(j*s)%d for j in range(d)]
    y=[v[a[j]]+q*j for j in range(d)];P=d*q;R=sorted(z%P for z in y)
    Csum=(sum(y)-sum(R))//P;h=Csum%d;c=(Csum-h)//d
    z=R[h:]+[x+P for x in R[:h]];z=[x+c*P for x in z]
    out=[0]*d
    for j in range(d):out[a[j]]=z[j]-q*j
    return out

def stats(v,q):
 dv=[v[(a+1)%D]-v[a] for a in range(D)]
 neg=[x for x in dv if x<0];L=len(neg);R=-sum(neg);S=q*L-R
 pos=[x for x in dv if x>0]
 return {'L':L,'R':R,'S':S,'pos':len(pos),'minneg':min(neg) if neg else 0,'maxpos':max(pos) if pos else 0}

def core_slack(v,q):
    dv=[v[(a+1)%D]-v[a] for a in range(D)]
    candidates=[]
    for st in range(D):
        if dv[st] >= 0 or dv[(st-1)%D] < 0:
            continue
        ed=st; edges=[]
        while len(edges)<D and dv[ed] <= 0:
            edges.append(ed); ed=(ed+1)%D
        if edges and dv[edges[0]]<0 and dv[edges[-1]]<0:
            L=len(edges)
            Csum=sum(q+dv[e] for e in edges[1:-1]) if L>2 else 0
            candidates.append((L,Csum,edges))
    if not candidates:return {'L':0,'C':0,'edges':[]}
    # unique minimal weak falling arm; choose longest candidate if a plateau
    L,Csum,edges=max(candidates,key=lambda z:z[0])
    return {'L':L,'C':Csum,'edges':edges}

rows=[]; counts=Counter(); tests=0
for K in (7,9):
 for _ in range(20000):
  L=random.randint(8,80); q=16*L-15; p=q+16
  z=make_window(L,K)
  if z is None: counts['reject_balance']+=1;continue
  delta,v,pos=z; tests+=1
  pre=stats(v,q); p=q+16; cpre=core_slack(v,p)
  if pre['minneg'] < -(p-1): counts['reject_stability']+=1; continue
  out=fold(v,q); post=stats(out,q); cpost=core_slack(out,q)
  bound=2*q+16*16
  if post['S']>bound: counts['viol_S']+=1; rows.append({'K':K,'L':L,'q':q,'delta':delta,'pre':pre,'post':post,'bound':bound}); break
  cbound=max(cpre['C']-16,16*16)
  if cpost['C']>cbound:
   counts['viol_C']+=1; rows.append({'K':K,'L':L,'q':q,'delta':delta,'pre':pre,'post':post,'cpre':cpre,'cpost':cpost,'cbound':cbound}); break
  counts['pass']+=1
print(json.dumps({'tests':tests,'counts':counts,'violations':rows[:3]},indent=2,default=list))

