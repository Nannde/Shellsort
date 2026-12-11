"""Exact GI calendar/resource guards without materializing enormous arrays."""
from pathlib import Path
from fractions import Fraction
from random import Random
import json


def ceildiv(a,b):return (a+b-1)//b


def check(logh,kind):
    h=1<<logh;t=logh//4
    q=logh//100 if kind=='P87' else logh//logh.bit_length()
    R=1<<q;B=1<<t;M=R//256
    assert R>=1024 and M>=4 and B%M==0 and M<=h
    first=h-q*ceildiv(h,2*q)
    assert h//2-q<first<=h//2
    stride=ceildiv(8*logh,q);step=stride*q
    assert 8*logh<=step<8*logh+q
    last_min=ceildiv(h,4)
    count=(first-last_min)//step+1
    assert count>0 and count<=h
    last=first-(count-1)*step
    assert last_min<=last<last_min+step
    m_min=ceildiv(last_min,t)
    assert m_min>=2
    assert h//2-1>=8*logh # first H/N <= h^-8 for every admissible N.
    assert 140*count<=h**5 # sum loss <=1/2 using exact70 h^-5 bound.
    inv=(M-2)*(M-3)//2
    assert inv*16>=M*M
    coefficient=Fraction(count*(m_min-1)*inv*logh*logh,2*M*R*h*h)
    assert coefficient>=Fraction(1,1<<20)
    return dict(kind=kind,log2_h0=logh,t=t,log2_R=q,log2_M=q-8,
                actual_stage_stride=stride,exponent_stride=step,
                selected_levels_bitlength=count.bit_length(),
                worst_fractional_loss_bound='70/h0^5 per selected level',
                normalized_lower_coefficient_floor=float(coefficient))


def main():
    records=[check(L,kind) for kind in ['P87','P86_subpolynomial'] for L in [1000,1100,1200,1400,1600,1800,2000,2400,2800,3200,3600,4096]]
    rng=Random(28102903);bins_checked=separations=good_count=0
    for L in [1024,4096,16384,65536,262144,1048576]:
        logL=L.bit_length()-1;t=L//4;W=32*L;a=100*L
        for mode in ['sparse','moderate','variable']:
            endpoint=a+8*W+rng.randrange(t)
            bins=[[] for _ in range(8)]
            while endpoint>a:
                q=t if mode=='sparse' else t//4 if mode=='moderate' else rng.choice([1,t//4,t])
                endpoint-=q
                if a<endpoint<=a+8*W:
                    bins[(endpoint-a-1)//W].append((endpoint,q))
            good=[]
            for i,items in enumerate(bins):
                assert items and sum(q for _,q in items)>=W-t
                if len(items)*logL<=L:
                    selected=max(items,key=lambda z:z[1])
                    assert selected[1]>=31*logL
                    good.append((i,selected[0]));good_count+=1
                bins_checked+=1
            parity=max([0,1],key=lambda p:sum(i%2==p for i,_ in good))
            chosen=sorted(e for i,e in good if i%2==parity)
            for x,y in zip(chosen,chosen[1:]):
                assert y-x>=W
                separations+=1
    result=dict(scope='GI exact calendar/mass guards plus variable-ratio ending-bin telescopes and original-bin-parity separation; no giant finite input executed',cases=records,
                variable_ratio_ending_bins=bins_checked,variable_ratio_good_bins=good_count,
                variable_ratio_checkpoint_separations=separations,failures=0)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2),encoding='utf8')
    print(json.dumps(dict(parameter_cases=len(records),variable_ratio_ending_bins=bins_checked,variable_ratio_good_bins=good_count,variable_ratio_checkpoint_separations=separations,failures=0,min_coefficient=min(x['normalized_lower_coefficient_floor'] for x in records))))


if __name__=='__main__':main()
