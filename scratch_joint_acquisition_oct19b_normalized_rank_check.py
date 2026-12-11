"""Fresh literal fixed-role histories for the exact normalized rank reserve."""
import random,json

def run():
    rng=random.Random(191019733);histories=events=components=0;largest=0;open_groups=external_updates=0;reference_insertions=0
    for q in [2,4,8,16,32,64]:
        for _ in range(30):
            p=rng.sample(range(2*q),2*q)
            initial=[min(p[i],p[q+i]) for i in range(q)]+[max(p[i],p[q+i]) for i in range(q)]
            x=initial[:];order=list(range(q));rng.shuffle(order)
            parent=list(range(2*q));history=[]
            def find(a):
                while parent[a]!=a:parent[a]=parent[parent[a]];a=parent[a]
                return a
            for d in order:
                for i in range(q-d):
                    j=q+i+d
                    if x[i]>x[j]:
                        parent[find(i)]=find(j);history.append((i,j));x[i],x[j]=x[j],x[i]
            groups={}
            for a in range(2*q):groups.setdefault(find(a),[]).append(a)
            rankmaps={};slotgroup={}
            for gid,slots in groups.items():
                rankmaps[gid]={v:i for i,v in enumerate(sorted(initial[a] for a in slots))}
                for a in slots:slotgroup[a]=gid
            def potential(state):
                out=0.
                for gid,slots in groups.items():
                    rank=rankmaps[gid];n=len(slots)
                    for v in range(1,n):
                        a=sum(z<q and rank[state[z]]>=v for z in slots)
                        b=sum(z>=q and rank[state[z]]<v for z in slots)
                        out+=min(a,b)/min(v,n-v)
                return out
            x=initial[:];start=potential(x);assert start<=2*q+1e-8
            for i,j in history:
                gid=slotgroup[i];assert gid==slotgroup[j]
                rank=rankmaps[gid];n=len(groups[gid]);a,b=rank[x[i]],rank[x[j]]
                expected=sum(1/min(v,n-v) for v in range(b+1,a+1))
                before=potential(x);x[i],x[j]=x[j],x[i];after=potential(x)
                assert abs(before-after-expected)<1e-8
            for _ in range(5):
                slots=set(rng.sample(range(2*q),rng.randint(2,2*q)))
                keys=sorted(initial[a] for a in slots);nn=len(keys)
                def open_potential(state):
                    value=0.
                    for v in range(1,nn):
                        tau=keys[v]
                        aa=sum(z<q and state[z]>=tau for z in slots)
                        bb=sum(z>=q and state[z]<tau for z in slots)
                        value+=min(aa,bb)/min(v,nn-v)
                    return value
                x=initial[:];assert open_potential(x)<=nn+1e-9
                for i,j in history:
                    before=open_potential(x);aa,bb=x[i],x[j]
                    x[i],x[j]=x[j],x[i];after=open_potential(x)
                    assert after<=before+1e-9
                    if i in slots and j in slots:
                        expected=sum(1/min(v,nn-v) for v in range(1,nn) if bb<keys[v]<=aa)
                        assert abs(before-after-expected)<1e-8
                    elif (i in slots)!=(j in slots):external_updates+=1
                x=initial[:];reference=set(keys)
                def refined_potential(state,refs):
                    zz=sorted(refs);value=0.;nnn=len(zz)
                    for v in range(1,nnn):
                        tau=zz[v]
                        aa=sum(z<q and state[z]>=tau for z in slots)
                        bb=sum(z>=q and state[z]<tau for z in slots)
                        value+=min(aa,bb)/min(v,nnn-v)
                    return value
                drops=0.
                for i,j in history:
                    imported=[]
                    if i in slots and j not in slots:imported=[x[j]]
                    elif j in slots and i not in slots:imported=[x[i]]
                    for key in imported:
                        if key not in reference:
                            before=refined_potential(x,reference);reference.add(key)
                            after=refined_potential(x,reference)
                            assert after-before<=1+1e-9;reference_insertions+=1
                    before=refined_potential(x,reference);aa,bb=x[i],x[j]
                    x[i],x[j]=x[j],x[i];after=refined_potential(x,reference)
                    assert after<=before+1e-9;drops+=before-after
                    if i in slots and j in slots:
                        zz=sorted(reference);nnn=len(zz)
                        expected=sum(1/min(v,nnn-v) for v in range(1,nnn) if bb<zz[v]<=aa)
                        assert expected>0 and abs(before-after-expected)<1e-8
                assert drops<=len(reference)+1e-8
                open_groups+=1
            histories+=1;events+=len(history);components+=len(groups);largest=max(largest,max(map(len,groups.values())))
    return dict(histories=histories,actual_successes=events,frozen_final_components=components,max_component_size=largest,arbitrary_open_groups=open_groups,one_endpoint_external_updates=external_updates,paid_reference_insertions=reference_insertions,failed=0)

if __name__=='__main__':print(json.dumps(run()))
