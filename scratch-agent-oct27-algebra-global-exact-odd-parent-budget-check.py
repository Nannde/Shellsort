"""Independent actual arrays, parents and module identities for EP."""
from pathlib import Path
from random import Random
import importlib.util
import json

spec=importlib.util.spec_from_file_location('ep','scratch-agent-oct27-algebra-global-exact-odd-parent-budget-probe.py')
ep=importlib.util.module_from_spec(spec);spec.loader.exec_module(ep)


def held(a,g):return all(a[i]<a[i+g] for i in range(max(0,len(a)-g)))


def insertion(a,g,matching=False):
    shifts=comparisons=0
    touched=set()
    for i in range(g,len(a)):
        j=i
        while j>=g:
            comparisons+=1
            if a[j-g]<a[j]:break
            if matching:
                assert a[j-g] not in touched and a[j] not in touched
                touched.update((a[j-g],a[j]))
            a[j-g],a[j]=a[j],a[j-g]
            shifts+=1;j-=g
    return shifts,comparisons,max(0,len(a)-g)


def main():
    rng=Random(271049)
    stats={'actual_histories':0,'real_parent_checks':0,'module_endpoint_checks':0,
           'actual_matching_passes':0,'moves':0,'comparisons':0,'scans':0,
           'separately_paid_entry_TOTAL':0,'actual_output_checks':0}
    for h,t,cap in ((3,3,1),(4,3,1),(5,3,1),(6,3,1),(6,6,2)):
        H=1<<h
        for policy,parent_family in (('smallest_depth','allodd'),
                                     ('smallest_gap','allodd'),
                                     ('smallest_depth','powers3')):
            package=ep.construct(h,t,policy,cap,parent_family)
            for n in (H+3,3*H+1,H*H+3):
                for mode in range(3):
                    array=list(range(n))
                    if mode==0:array.reverse()
                    elif mode==1:rng.shuffle(array)
                    for gap in (H,H+1):
                        stats['separately_paid_entry_TOTAL']+=sum(insertion(array,gap))
                    for module in package['modules']:
                        g,L=module['gap'],module['odd_parent']
                        assert held(array,2*g) and held(array,L*g)
                        stats['real_parent_checks']+=2
                        expected=array[:]
                        insertion(expected,g)
                        for helper in package['word'][module['word_start']:module['word_end']]:
                            assert held(array,2*helper) and held(array,3*helper)
                            stats['real_parent_checks']+=2
                            fee=insertion(array,helper,True)
                            for key,value in zip(('moves','comparisons','scans'),fee):
                                stats[key]+=value
                            stats['actual_matching_passes']+=1
                        assert array==expected
                        stats['module_endpoint_checks']+=1
                    C=package['conductor']
                    assert all(abs(i-key)<=max(0,C-1) for i,key in enumerate(array))
                    assert held(array,H) and held(array,H+1)
                    stats['actual_output_checks']+=1
                    stats['actual_histories']+=1
    output={'scope':'fresh actual conditional-prefix audit, all entry acquisition separately paid',**stats}
    Path(__file__).with_name(Path(__file__).stem.replace('-check','-audit')+'.json').write_text(
        json.dumps(output,indent=2)+'\n',encoding='utf8')
    print(json.dumps(output))


if __name__=='__main__':main()
