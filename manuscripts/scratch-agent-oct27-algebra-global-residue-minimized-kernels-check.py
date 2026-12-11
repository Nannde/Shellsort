"""Independent literal nonmultiple replacement histories and closure dominance."""
from pathlib import Path
from random import Random
from heapq import heappop,heappush
import importlib.util
import json

spec=importlib.util.spec_from_file_location('rk','scratch-agent-oct27-algebra-global-residue-minimized-kernel-probe.py')
rk=importlib.util.module_from_spec(spec);spec.loader.exec_module(rk)


def held(array,g):return all(array[i]<array[i+g] for i in range(max(0,len(array)-g)))


def insertion(array,g,matching=False):
    w=c=0;touched=set()
    for i in range(g,len(array)):
        j=i
        while j>=g:
            c+=1
            if array[j-g]<array[j]:break
            if matching:
                assert array[j-g] not in touched and array[j] not in touched
                touched.update((array[j-g],array[j]))
            array[j-g],array[j]=array[j],array[j-g];w+=1;j-=g
    return w,c,max(0,len(array)-g)


def apery(H,gaps):
    distance=[10**30]*H;distance[0]=0;queue=[(0,0)]
    while queue:
        cost,residue=heappop(queue)
        if cost!=distance[residue]:continue
        for gap in gaps:
            following=(residue+gap)%H;candidate=cost+gap
            if candidate<distance[following]:
                distance[following]=candidate;heappush(queue,(candidate,following))
    return distance


def main():
    rng=Random(271050)
    stats={'actual_histories':0,'true_matching_parents':0,'actual_passes':0,
           'nonmultiple_modules':0,'moves':0,'comparisons':0,'scans':0,
           'separately_paid_entry_TOTAL':0,'module_held_checks':0,
           'independent_closure_states':0,'oldkernel_dominance_checks':0}
    for h,t,r in ((3,3,1),(4,3,1),(5,3,1),(6,3,1),(6,6,2)):
        H=1<<h
        for policy in ('cheapest','smallest_endpoint'):
            package=rk.construct(h,t,r,policy)
            # Fresh Dijkstra, independent of the min-plus update used in construction.
            real_generators=[H,H+1]+package['word']
            distances=apery(H,real_generators)
            assert max(distances)-H+1==package['conductor']
            stats['independent_closure_states']+=1
            for n in (H+3,3*H+1,H*H+3):
                for mode in range(3):
                    array=list(range(n))
                    if mode==0:array.reverse()
                    elif mode==1:rng.shuffle(array)
                    for gap in (H,H+1):stats['separately_paid_entry_TOTAL']+=sum(insertion(array,gap))
                    for module in package['modules']:
                        gaps=package['word'][module['word_start']:module['word_end']]
                        stats['nonmultiple_modules']+=int(any(g%module['gap'] for g in gaps))
                        for gap in gaps:
                            assert held(array,2*gap) and held(array,3*gap)
                            stats['true_matching_parents']+=2
                            fee=insertion(array,gap,True)
                            for key,value in zip(('moves','comparisons','scans'),fee):stats[key]+=value
                            stats['actual_passes']+=1
                        assert held(array,module['gap'])
                        stats['module_held_checks']+=1
                    bound=max(0,package['conductor']-1)
                    assert all(abs(i-key)<=bound for i,key in enumerate(array))
                    stats['actual_histories']+=1
            # General replacement lemma compared with each truly ready ordinary kernel.
            old=apery(H,[H,H+1])
            for g in range(1,H*H+H):
                if 2*g<old[2*g%H]:continue
                for depth in range(1,5):
                    if 3**depth*g<old[3**depth*g%H]:continue
                    new,word,last=rk.replacement(old,g%H,H,depth)
                    literal=[3**a*g for a in reversed(range(depth))]
                    expected=apery(H,[H,H+1]+literal)
                    assert all(a<=b for a,b in zip(new,expected))
                    assert last<=g and len(word)<=depth
                    stats['oldkernel_dominance_checks']+=1
    output={'scope':'fresh actual nonmultiple word and independent residue-Dijkstra dominance; no exact oldmacro identity assumed',**stats}
    Path(__file__).with_name(Path(__file__).stem.replace('-check','-audit')+'.json').write_text(json.dumps(output,indent=2)+'\n',encoding='utf8')
    print(json.dumps(output))


if __name__=='__main__':main()
