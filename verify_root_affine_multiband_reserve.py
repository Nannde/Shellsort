"""Independent root recomputation of the same-input multiband proof interfaces.

Large-N uniform inequalities are checked algebraically; faithful finite trajectories
support local formulas but are not extrapolated to prove the growing-d theorem.
Never overwrites the elapsed-time-containing frozen agent audit.
"""
from fractions import Fraction as F
from pathlib import Path
import json
from verify_agent_affine_actual_extended_cone_61 import run
from verify_agent_affine_nested_anchor_search_61 import reflection_source
from verify_agent_affine_trimmed_core_61 import arm, core
from verify_agent_affine_extended_rising_copy_61 import coredefect2


def symbolic(d,bands):
    r=1024*d
    minimum=1 << (16*r*d-1).bit_length()
    c=F(0)
    product=F(1)
    checks=0
    for j in range(bands):
        M=minimum << (bands-1-j)
        q=M-1
        p=F(M+1) if j==0 else F(M)+F(3*M,4*r)
        assert p/q <= F(17,16)
        assert F(9*M,8*r)+1 <= F(2*M,r)
        assert F(3*M,8*r)+2 <= F(2*M,r)
        assert F(M,2)-F(3*M,8*r) >= F(M,4)
        if j:
            multiplier=1+F(1,2*q)
            product*=multiplier
            reset=4+F(d,4)*(p-q)/q
            assert reset <=5
            c=max(multiplier*c,reset)
        assert product <=F(8,7)
        assert c<6
        assert F(8*(d-14),25)>=F(d,4)
        lower_h=(F(d,4)-1)/2
        assert lower_h>=F(d,16)
        assert F(4*M*d,r)<=F(M,8)*lower_h
        assert F(4*M*d,r)<=F(M,256)
        assert F(M*M,32)*F(d,16)**3 >= F(M*M*d**3,131072)
        assert F(r,128*d)*F(d,16)**3 ==F(r*d*d,524288)
        checks+=1
    return dict(d=d,bands=bands,parameter_checks=checks,
                max_inherited_product=str(product),max_normalized_defect=str(c))


def source_checks():
    count=0
    for d in [64,128,256]:
        for k in [24,32,64,128]:
            M=1<<k
            v=reflection_source(M,d)
            assert len(arm(v))==d//2-1
            assert core(v,M+1)==d//2-3
            assert coredefect2(v,M-1)==0
            assert max(abs(x) for x in v)<=M*d//4
            assert sorted((a+v[a])%d for a in range(d))==list(range(d))
            count+=1
    return count


def main():
    parameters=[symbolic(d,bands) for d in [64,128,256,512]
                for bands in [1,2,16,64]]
    frozen=json.loads(Path('scratch-agent-affine-actual-extended-cone-audit-61.json').read_text())
    faithful=[]
    for k,d in [(128,16),(192,32),(512,64)]:
        row=run(k,d,61)
        row.pop('elapsed_seconds',None)
        reference=next(x for x in frozen if x['k']==k and x['d']==d)
        reference={key:value for key,value in reference.items() if key!='elapsed_seconds'}
        assert row==reference
        faithful.append(row)
        print(json.dumps({key:row[key] for key in ['k','d','regular_passes',
                 'maximum_extended_defect_over_anchor','minimum_entry_falling_length']}),flush=True)
    audit=dict(all_checks_passed=True,uniform_source_checks=source_checks(),
               exact_parameter_cases=parameters,faithful=faithful,
               total_faithful_regular_passes=sum(x['regular_passes'] for x in faithful),
               frozen_agent_audit_exact_match_ignoring_elapsed=True,
               scope='uniform algebraic proof interface and independent finite same-orbit checks; constrained nested-coset family only')
    Path('scratch-root-affine-multiband-reserve-audit.json').write_text(json.dumps(audit,indent=2),encoding='utf-8')
    print(json.dumps({key:value for key,value in audit.items() if key not in ['faithful','exact_parameter_cases']}))


if __name__=='__main__':main()
