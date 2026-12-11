"""Fresh exact rational mass-flow checks on real ordinary insertion histories."""
from decimal import Decimal,localcontext
from fractions import Fraction
from pathlib import Path
from random import Random
import json


def entropy(counts,D):
    with localcontext() as ctx:
        ctx.prec=70
        return (Decimal(D).ln()-sum(Decimal(x)*Decimal(x).ln() for x in counts if x)/D)/Decimal(2).ln()


def fraction_entropy(row):
    with localcontext() as ctx:
        ctx.prec=70
        return -sum((Decimal(x.numerator)/Decimal(x.denominator))*
                    (Decimal(x.numerator)/Decimal(x.denominator)).ln()/Decimal(2).ln()
                    for x in row if x)


def check_repair(p,D,child,classes,stats):
    k=len(p)
    assert all(not p[v][o] or classes[v]==classes[o] for v in range(k) for o in range(k))
    repaired=[[Fraction(0) for _ in range(k)] for _ in range(k)]
    for group in set(zip(child,classes)):
        members=[v for v in range(k) if (child[v],classes[v])==group]
        rows={v:D-sum(p[v][o] for o in members) for v in members}
        cols={o:D-sum(p[v][o] for v in members) for o in members}
        total=sum(rows.values())
        assert total==sum(cols.values())
        for v in members:
            for o in members:
                repaired[v][o]=Fraction(p[v][o],D)+(Fraction(rows[v]*cols[o],D*total) if total else 0)
    assert all(sum(row)==1 for row in repaired)
    assert all(sum(repaired[v][o] for v in range(k))==1 for o in range(k))
    assert all(not repaired[v][o] or (child[v],classes[v])==(child[o],classes[o])
               for v in range(k) for o in range(k))
    f=[Fraction(D-sum(p[v][o] for o in range(k) if child[v]==child[o]),D) for v in range(k)]
    assert all(sum(abs(Fraction(p[v][o],D)-repaired[v][o]) for o in range(k))==2*f[v] for v in range(k))
    oldphi=sum(entropy(row,D) for row in p)
    newphi=sum(fraction_entropy(row) for row in repaired)
    with localcontext() as ctx:
        ctx.prec=70
        bound=sum(fraction_entropy([x,1-x])+Decimal(x.numerator)/x.denominator*Decimal(k-1).ln()/Decimal(2).ln() for x in f)
        assert oldphi-newphi<=bound+Decimal('1e-25')
    stats['exact_block_repairs']+=1
    stats['repaired_origin_column_checks']+=k


def check_static_tree(k,history,stats):
    M=1<<(k-1).bit_length();J=M.bit_length()-1
    nodes={(j,b):[v for v in range(k) if v//(1<<j)==b]
           for j in range(J+1) for b in range(M>>j)}
    nodes={node:members for node,members in nodes.items() if members}
    matrices={node:[[int(v==o) for o in members] for v in members] for node,members in nodes.items()}
    budget={node:Fraction(0) for node in nodes};D=1
    Umax=max(U for _,U in history)
    total=Fraction(0)
    for edges,U in history:
        q=2*U
        for u,v in edges:
            level=next(j for j in range(1,J+1) if u//(1<<j)==v//(1<<j))
            budget[(level,u//(1<<level))]+=Fraction(1,U)
            total+=Fraction(1,U)
            stats['exact_tree_lca_assignments']+=1
        new={}
        for node,members in nodes.items():
            index={v:i for i,v in enumerate(members)}
            nei=[[] for _ in members]
            for u,v in edges:
                if u in index and v in index:
                    nei[index[u]].append(index[v]);nei[index[v]].append(index[u])
            old=matrices[node]
            new[node]=[[(q-len(nei[v]))*old[v][o]+sum(old[u][o] for u in nei[v])
                        for o in range(len(members))] for v in range(len(members))]
        matrices=new;D*=q
    assert sum(budget.values())==total
    for node,members in nodes.items():
        level,block=node
        if not level:continue
        children=[(level-1,2*block+b) for b in (0,1) if (level-1,2*block+b) in nodes]
        child_positions={v:(ch,i) for ch in children for i,v in enumerate(nodes[ch])}
        parallel=[]
        for v in members:
            row=[];ch,vi=child_positions[v]
            for o in members:
                och,oi=child_positions[o]
                row.append(matrices[ch][vi][oi] if ch==och else 0)
            parallel.append(row)
        parent=matrices[node];n=len(members)
        dist=Fraction(sum(abs(parent[v][o]-parallel[v][o]) for v in range(n) for o in range(n)),2*D)
        assert dist<=budget[node]
        diff=abs(sum(entropy(row,D) for row in parent)-sum(entropy(row,D) for row in parallel))
        with localcontext() as ctx:
            ctx.prec=70
            if budget[node]:
                charge=Decimal(budget[node].numerator)/budget[node].denominator*(Decimal(1)+(Decimal(n*n*Umax).ln()))/Decimal(2).ln()
                assert diff<=charge+Decimal('1e-25')
            else:assert diff<Decimal('1e-25')
        stats['exact_static_tree_commutators']+=1
    for u in range(k):
        for v in range(u+1,k):
            levels=[]
            for shift in range(M):
                x,y=(u+shift)%M,(v+shift)%M
                levels.append(next(j for j in range(1,J+1) if x//(1<<j)==y//(1<<j)))
            assert Fraction(sum(levels),M)<=(v-u-1).bit_length()+2
            stats['exact_shifted_tree_span_checks']+=1
    stats['static_tree_histories']+=1


def insertion(a,g):
    w=c=0
    for i in range(g,len(a)):
        j=i
        while j>=g:
            c+=1
            if a[j-g]<a[j]:break
            a[j-g],a[j]=a[j],a[j-g]
            j-=g;w+=1
    return w,c,max(0,len(a)-g)


def run(a,word,I,stats):
    keys=sorted(I);k=len(keys);idx={v:i for i,v in enumerate(keys)}
    child=[i>=k//2 for i in range(k)]
    p=[[int(i==j) for j in range(k)] for i in range(k)];D=1
    parallel=[row[:] for row in p]
    budget=Fraction(0);F=Fraction(0);Phi=By=Decimal(0)
    separated_budget=Fraction(0)
    distance_old=Fraction(0)
    residue=Fraction(0);residence=Fraction(0)
    history=[]
    for g in word:
        edges=[(idx[a[i]],idx[a[j]]) for i in range(len(a)) for j in range(i+g,len(a),g)
               if a[i]>a[j] and a[i] in I and a[j] in I]
        neighbors=[[] for _ in range(k)]
        for u,v in edges:neighbors[u].append(v);neighbors[v].append(u)
        U=max(1,max(map(len,neighbors)));q=2*U
        history.append((edges,U))
        disjoint=all(not any(x and y for x,y in zip(p[u],p[v])) for u,v in edges)
        new=[[(q-len(neighbors[v]))*p[v][o]+sum(p[u][o] for u in neighbors[v])
              for o in range(k)] for v in range(k)]
        newD=q*D
        internal=[[u for u in neighbors[v] if child[u]==child[v]] for v in range(k)]
        parallel_new=[[(q-len(internal[v]))*parallel[v][o]+sum(parallel[u][o] for u in internal[v])
                       for o in range(k)] for v in range(k)]
        assert all(sum(row)==newD for row in parallel_new)
        assert all(sum(row[o] for row in parallel_new)==newD for o in range(k))
        assert all(not parallel_new[v][o] or child[v]==child[o] for v in range(k) for o in range(k))
        assert all(sum(row)==newD for row in new)
        assert all(sum(row[o] for row in new)==newD for o in range(k))
        masses=[[sum(row[o] for o in range(k) if child[o]==a) for a in (False,True)] for row in p]
        newmass=[[sum(row[o] for o in range(k) if child[o]==a) for a in (False,True)] for row in new]
        oldnum=sum(D-masses[v][child[v]] for v in range(k))
        newnum=sum(newD-newmass[v][child[v]] for v in range(k))
        flow=0;cross=0
        for u,v in edges:
            if child[u]!=child[v]:
                flow+=masses[u][child[u]]+masses[v][child[v]]-masses[v][child[u]]-masses[u][child[v]]
                cross+=1
        assert newnum-q*oldnum==flow and abs(flow)<=2*D*cross
        defect=Fraction(2*D*cross-flow,q*D)
        binary_defect=Fraction(sum((D-masses[u][child[u]])+(D-masses[v][child[v]])
                                  for u,v in edges if child[u]!=child[v]),U*D)
        assert defect==binary_defect and 0<=defect<=Fraction(oldnum,D)
        residue+=defect;residence+=Fraction(oldnum,D)
        budget+=Fraction(cross,U);Fnew=Fraction(newnum,newD)
        separated_increment=sum((Fraction(sum(abs(x-y) for x,y in zip(p[u],p[v])),2*D*U)
                                  for u,v in edges if child[u]!=child[v]),Fraction(0))
        separated_budget+=separated_increment
        distance=Fraction(sum(abs(new[v][o]-parallel_new[v][o]) for v in range(k) for o in range(k)),2*newD)
        assert distance<=distance_old+separated_increment
        assert distance<=separated_budget<=budget
        distance_old=distance
        parallel_phi=sum(entropy(row,newD) for row in parallel_new)
        if distance:
            commutator_bound=Decimal(k)*fraction_entropy([distance/k,1-distance/k])+Decimal(distance.numerator)/distance.denominator*Decimal(k-1).ln()/Decimal(2).ln()
        else:commutator_bound=Decimal(0)
        assert budget==Fnew+residue and budget<=Fnew+residence
        assert 0<=Fnew<=budget
        assert sum(newmass[v][True] for v in range(k) if not child[v])==sum(newmass[v][False] for v in range(k) if child[v])
        newPhi=sum(entropy(row,newD) for row in new)
        newBy=sum(entropy(row,newD) for row in newmass)
        tol=Decimal('1e-25')
        assert newPhi+tol>=Phi and newBy+tol>=By
        assert abs(newPhi-parallel_phi)<=commutator_bound+tol
        stats['exact_parallel_commutator_checks']+=1
        assert newPhi-newBy+tol>=Phi-By
        js=Decimal(0);child_js=Decimal(0);cross_ambiguity=Decimal(0)
        for u,v in edges:
            eu,ev=entropy(p[u],D),entropy(p[v],D)
            edge_js=entropy([x+y for x,y in zip(p[u],p[v])],2*D)-(eu+ev)/2
            js+=edge_js
            child_edge_js=entropy([x+y for x,y in zip(masses[u],masses[v])],2*D)-(entropy(masses[u],D)+entropy(masses[v],D))/2
            child_js+=child_edge_js
            if child[u]!=child[v]:
                fsum=2*D-masses[u][child[u]]-masses[v][child[v]]
                err=min(D,fsum)
                ambiguity=entropy([err,2*D-err],2*D)
                assert 1-child_edge_js<=ambiguity+tol
                cross_ambiguity+=ambiguity
                stats['mixed_edge_ambiguity_checks']+=1
            stats['edge_js_checks']+=1
        assert newPhi-Phi+tol>=2*js/U
        assert newBy-By+tol>=2*child_js/U
        assert Decimal(cross)/U<=(newBy-By)/2+cross_ambiguity/U+tol
        with localcontext() as ctx:
            ctx.prec=70
            c_half=(Decimal(1)+Decimal(2).sqrt()).ln()/Decimal(2).ln()
            assert Decimal(cross)/U<=newBy-By+c_half*Decimal(oldnum)/D+tol
        stats['exact_residence_updates']+=1
        if disjoint:
            assert newPhi-Phi+tol>=Decimal(2*len(edges))/U
            stats['disjoint_edge_fee_cases']+=1
        bound=Decimal(k)*entropy([newnum,k*newD-newnum],k*newD)
        assert newBy<=bound+tol
        p,D,F,Phi,By=new,newD,Fnew,newPhi,newBy
        parallel=parallel_new
        check_repair(p,D,child,[0]*k,stats)
        parity=[v%2 for v in keys]
        if all(not p[v][o] or parity[v]==parity[o] for v in range(k) for o in range(k)):
            check_repair(p,D,child,parity,stats)
            stats['residue_compatible_repairs']+=1
        stats['exact_mass_flow_updates']+=1
        stats['exact_cross_edges']+=cross
        stats['negative_return_steps']+=flow<0
        stats['mass_column_checks']+=k
        fee=insertion(a,g)
        for name,value in zip(('actual_moves','actual_comparisons','actual_scans'),fee):stats[name]+=value
        stats['actual_passes']+=1
    assert a==sorted(a)
    if stats['ordinary_histories']%8==0:check_static_tree(k,history,stats)
    stats['ordinary_histories']+=1


def main():
    rng=Random(281009)
    stats=dict(ordinary_histories=0,actual_passes=0,actual_moves=0,actual_comparisons=0,
               actual_scans=0,exact_mass_flow_updates=0,exact_cross_edges=0,
               negative_return_steps=0,mass_column_checks=0,disjoint_edge_fee_cases=0)
    stats.update(exact_residence_updates=0,edge_js_checks=0,mixed_edge_ambiguity_checks=0)
    stats.update(exact_block_repairs=0,repaired_origin_column_checks=0,residue_compatible_repairs=0)
    stats.update(exact_parallel_commutator_checks=0)
    stats.update(static_tree_histories=0,exact_static_tree_commutators=0,
                 exact_tree_lca_assignments=0,exact_shifted_tree_span_checks=0)
    for n in (6,8,10,12):
        word=[n-1,max(2,n//2),3,2,1]
        for _ in range(4):
            a=list(range(n));rng.shuffle(a)
            run(a,word,set(range(n)),stats)
            b=list(range(n));rng.shuffle(b)
            run(b,word,set(range(1,n-1)),stats)
    result=dict(scope='MS exact rational conservation, foreign flow, residence, block repairs and parallel commutator; 70-digit entropy/JS diagnostics only',counts=stats)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf8')
    print(json.dumps(result))


if __name__=='__main__':main()
