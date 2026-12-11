"""ONE low-wave source followed through every later real rotating stage."""
from pathlib import Path
import importlib.util
import json

spec=importlib.util.spec_from_file_location('wf','scratch-agent-oct28-algebra-global-exact-low-wave-fold-check.py')
wf=importlib.util.module_from_spec(spec);spec.loader.exec_module(wf)
qspec=importlib.util.spec_from_file_location('qo','scratch-agent-oct28-algebra-global-periodic-quantile-operator.py')
qo=importlib.util.module_from_spec(qspec);qspec.loader.exec_module(qo)


def run(B,M,m,R,r,c,stats):
    initialH=B**m;P=M*B**(m-2);beta=initialH//4
    gamma=[2*(initialH+c*B**j%initialH)-beta for j in range(m-1)]
    v=wf.field(P,B,M,c,gamma);ids=[0]*P
    H=initialH;records=[];total=0
    lam=(1<<r)-1-B
    while H>1:
        v,ids,w=qo.fullpass(v,ids,H);anchor=w
        ds=[];d=1
        while d<H:ds.append(d);d*=B
        row=[]
        for j in reversed(range(len(ds))):
            g=H+c*ds[j]%H
            v,ids,w=qo.fullpass(v,ids,g)
            row.append(dict(j=j,gap=g,moves_per_period=w))
            stats['actual_offset_passes']+=1
        price=anchor+sum(x['moves_per_period'] for x in row)
        total+=price
        records.append(dict(H=H,c=c,anchor_moves=anchor,row=row,moves_per_period=price,
                            height_span=max(v)-min(v),scaled_span_numerator=max(v)-min(v),
                            scaled_span_denominator=H))
        stats['actual_anchor_passes']+=1
        nextH=max(1,H//R)
        c=c*pow(lam,-1,nextH)%nextH if nextH>1 else 0
        H=nextH
    v,ids,w=qo.fullpass(v,ids,1);total+=w
    assert len(set(v))==1
    stats['actual_final_one_passes']+=1
    stats['total_periodic_moves']+=total
    stats['actual_complete_histories']+=1
    return dict(B=B,M=M,m=m,R=R,r=r,initial_c=records[0]['c'],initialH=initialH,
                period=P,records=records,final_one_moves=w,total_moves_per_period=total,
                final_height=v[0],final_original_id_offsets=ids)


def main():
    stats=dict(actual_complete_histories=0,actual_anchor_passes=0,actual_offset_passes=0,
               actual_final_one_passes=0,total_periodic_moves=0)
    operator_audit=qo.audit()
    records=[]
    for B,M,m,R,r in ((32,4,4,4,4),(64,8,4,8,5),(128,8,4,8,5)):
        for c in (1,17):records.append(run(B,M,m,R,r,c,stats))
    result=dict(scope='Same WF original source through complete later rotating stages and real1; earlier prefix not assumed held and no asymptotic rate',
                counts=stats,operator_audit=operator_audit,records=records)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf8')
    print(json.dumps(dict(scope=result['scope'],counts=stats,
                         summary=[dict(B=x['B'],M=x['M'],R=x['R'],c=x['initial_c'],period=x['period'],
                                       rows=[y['moves_per_period']/x['period'] for y in x['records']],
                                       span_over_H=[y['height_span']/y['H'] for y in x['records']],
                                       tail=x['final_one_moves']/x['period'],total=x['total_moves_per_period']/x['period']) for x in records])))


if __name__=='__main__':main()
