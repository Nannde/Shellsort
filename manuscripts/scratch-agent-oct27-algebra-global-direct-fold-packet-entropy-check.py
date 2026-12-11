"""Fresh literal direct-fold graphs and exact support-doubling checks."""
from itertools import permutations
from random import Random
from pathlib import Path
import json


def fold(array,gap):
    n=len(array)
    assert all(array[i]<array[i+2*gap] for i in range(max(0,n-2*gap)))
    positions=[0]*n
    for i,key in enumerate(array):positions[key]=i
    graph=[set() for _ in array]
    for i in range(gap,n):
        j=i
        while j>=gap and array[j-gap]>array[j]:
            a,b=array[j-gap],array[j]
            assert b not in graph[a]
            assert ((positions[a]^(positions[b])) & (gap & -gap)) != 0
            graph[a].add(b);graph[b].add(a)
            array[j-gap],array[j]=array[j],array[j-gap]
            j-=gap
    components=[];seen=set()
    for key in range(n):
        if key in seen:continue
        todo=[key];seen.add(key);component=[]
        while todo:
            a=todo.pop();component.append(a)
            for b in graph[a]:
                if b not in seen:seen.add(b);todo.append(b)
        components.append(component)
    return {'gap':gap,'positions':positions,'graph':graph,'components':components,
            'degree':max(map(len,graph),default=0)}


def check_packet(history,initial_positions,mask,stats):
    n=len(initial_positions);keys=[k for k in range(n) if mask>>k&1]
    k=len(keys)
    supports=[(1<<key) if mask>>key&1 else 0 for key in range(n)]
    doublings=[0]*n
    U=max((entry['degree'] for entry in history),default=0)
    total=0
    for entry in history:
        divisor=entry['gap'] & -entry['gap']
        for key,support in enumerate(supports):
            origins=[o for o in keys if support>>o&1]
            assert all(initial_positions[o]%(2*divisor)==entry['positions'][key]%(2*divisor)
                       for o in origins)
        for component in entry['components']:
            unions=[0,0];Ikeys=[[],[]]
            for key in component:
                color=int(bool(entry['positions'][key]&divisor))
                unions[color] |= supports[key]
                if mask>>key&1:Ikeys[color].append(key)
            assert not unions[0]&unions[1]
            sizes=list(map(int.bit_count,unions))
            counts=list(map(len,Ikeys))
            assert counts[0]<=sizes[0] and counts[1]<=sizes[1]
            mixed=counts[0]*sizes[1]+counts[1]*sizes[0]
            assert mixed>=2*counts[0]*counts[1]
            assert mixed>=min(counts)*sum(sizes)
            color=int(unions[1].bit_count()<unions[0].bit_count())
            whole=unions[0]|unions[1]
            edges=sum(1 for a in Ikeys[0] for b in entry['graph'][a] if mask>>b&1)
            assert edges<=U*len(Ikeys[color])
            smaller_count=min(map(len,Ikeys))
            old_product=1
            for key in Ikeys[0]+Ikeys[1]:
                old_product*=supports[key].bit_count()
            new_product=whole.bit_count()**(len(Ikeys[0])+len(Ikeys[1]))
            assert new_product>=4**smaller_count*old_product
            assert edges<=U*smaller_count
            total+=edges
            for key in Ikeys[color]:
                assert 2*supports[key].bit_count()<=whole.bit_count()
                doublings[key]+=1
            for key in component:supports[key]=whole
            stats['component_packet_checks']+=1
    assert total<=U*sum(doublings)
    for key in keys:
        assert (1<<doublings[key])<=k
    stats['packet_histories']+=1
    stats['actual_packet_swaps']+=total


def run(array,masks,stats):
    n=len(array);initial_positions=[0]*n
    for i,key in enumerate(array):initial_positions[key]=i
    gap=1
    while 2*gap<n:gap*=2
    history=[]
    while gap:
        history.append(fold(array,gap));gap//=2
    assert array==list(range(n))
    for mask in masks:check_packet(history,initial_positions,mask,stats)
    stats['actual_histories']+=1
    stats['actual_direct_folds']+=len(history)


def main():
    stats={'actual_histories':0,'actual_direct_folds':0,'packet_histories':0,
           'component_packet_checks':0,'actual_packet_swaps':0}
    for n in range(2,8):
        for original in permutations(range(n)):
            run(list(original),range(1,1<<n),stats)
    rng=Random(271044)
    for n in (8,12,16,24,32,48,64):
        for trial in range(30):
            array=list(range(n));rng.shuffle(array)
            masks=[(1<<n)-1]+[rng.getrandbits(n) for _ in range(20)]
            run(array,masks,stats)
    result={'scope':'literal nonmatching strict-valuation direct folds; exact bitset over-unions and doubling counts',
            **stats}
    Path(__file__).with_name(Path(__file__).stem.replace('-check','-audit')+'.json').write_text(
        json.dumps(result,indent=2)+'\n',encoding='utf8')
    print(json.dumps(result))


if __name__=='__main__':main()
