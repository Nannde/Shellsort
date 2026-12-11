"""One genuinely patched source followed beside its baseline through the full word."""
from pathlib import Path
import importlib.util
from fractions import Fraction
import json


def module(name,path):
    spec=importlib.util.spec_from_file_location(name,path)
    result=importlib.util.module_from_spec(spec);spec.loader.exec_module(result)
    return result


wp=module('wp','scratch-agent-oct28-lower-exact-wave-prefix-patch.py')
qo=module('qo','scratch-agent-oct28-algebra-global-periodic-quantile-operator.py')


def run(H,B,R,M,rho,depth,c_top,stats):
    prefix,c=wp.prefix(H,B,R,rho,depth,c_top)
    inv=pow(c,-1,H);bs=wp.radices(H,B)
    gs=[H+c*B**j%H for j in range(len(bs))]
    beta=[H//4 if b==B else 0 for b in bs]
    gamma=[2*g-be if be else 0 for g,be in zip(gs,beta)]
    baseline=[-wp.weighted(inv*i%H,H,B,M,gamma) for i in range(H)]
    patched=wp.closure(baseline,prefix+[H])
    ids=[0]*H;pids=ids[:]
    E=sum(x-y for x,y in zip(baseline,patched))
    sortedbase,_,_=qo.fullpass(baseline,ids,1)
    assert len(set(sortedbase))==1
    Cx=sortedbase[0]
    _,sorttags,_=qo.fullpass(patched,pids,1)
    quantile=[None]*H
    for r,tag in enumerate(sorttags):quantile[(r+tag)%H]=Cx-tag
    zids=ids[:]
    assert sum(quantile)==sum(baseline)
    initial_raw_variance_num=sum((H*(x-y)-E)**2 for x,y in zip(baseline,patched))
    initial_quantile_variance=sum((x-z)**2 for x,z in zip(baseline,quantile))
    assert initial_quantile_variance*H*H<=4*initial_raw_variance_num
    for g in prefix:
        new,pids,w=qo.fullpass(patched,pids,g)
        assert w==0 and new==patched and pids==[0]*H
        newz,zids,zw=qo.fullpass(quantile,zids,g)
        assert zw==0 and newz==quantile and zids==[0]*H
        stats['actual_inert_prior_passes']+=1
    initialH=H;P=H;records=[];sumL=Fraction(0);sumA=0
    totalbase=totalpatch=0
    while H>=1:
        ds=[];d=1
        while d<H:ds.append(d);d*=B
        word=[H]+[H+c*d%H for d in ds[::-1]]
        passes=[];basefee=patchfee=0
        for g in word:
            A,L=qo.robust_edges(baseline,g,g)
            _,Lin=qo.robust_edges([-baseline[(-i)%P] for i in range(P)],g,g)
            centered_before=sum(abs(P*(x-y)-E) for x,y in zip(baseline,patched))
            centered_square_before=sum((P*(x-y)-E)**2 for x,y in zip(baseline,patched))
            variance_before=sum((x-z)**2 for x,z in zip(baseline,quantile))
            discordant_weight=discordant_count=selected_lost=0
            radius=max(max(baseline)-min(baseline),max(quantile)-min(quantile))//g+1
            for i in range(P):
                for ell in range(1,radius+1):
                    s=(i+ell*g)%P
                    mx=baseline[i]-ell*g-baseline[s]
                    mz=quantile[i]-ell*g-quantile[s]
                    if mx*mz<0:
                        discordant_weight+=abs(mx);discordant_count+=1
                        selected_lost+=mx>=g and mz<0
            baseline,ids,w=qo.fullpass(baseline,ids,g)
            patched,pids,pw=qo.fullpass(patched,pids,g)
            quantile,zids,zw=qo.fullpass(quantile,zids,g)
            assert zw==pw and zids==pids
            variance_after=sum((x-z)**2 for x,z in zip(baseline,quantile))
            assert variance_before-variance_after>=2*discordant_weight
            assert pw>=A-selected_lost
            assert (variance_before-variance_after)>=2*g*selected_lost
            assert all(y<=x for x,y in zip(baseline,patched))
            defect=[x-y for x,y in zip(baseline,patched)]
            assert sum(defect)==E
            assert Fraction(pw)>=A-Fraction(L*E,g)
            assert Fraction(pw)>=A-Fraction((L+Lin)*centered_before,P*g)
            sumL+=Fraction(L,g);sumA+=A
            basefee+=w;patchfee+=pw
            centered=sum((P*x-E)**2 for x in defect)
            centered_l1=sum(abs(P*x-E) for x in defect)
            assert centered_l1<=centered_before and centered<=centered_square_before
            passes.append(dict(gap=g,baseline_moves=w,patched_moves=pw,robust_margin=g,
                               robust_baseline_inversions=A,robust_max_outdegree=L,
                               robust_max_indegree=Lin,
                               quantile_variance_before=variance_before,quantile_variance_after=variance_after,
                               actual_discordant_pairs=discordant_count,
                               actual_discordant_X_margin_sum=discordant_weight,
                               selected_robust_lost_to_quantile=selected_lost,
                               centered_defect_l1_num=centered_l1,centered_defect_l1_den=P,
                               defect_min=min(defect),defect_max=max(defect),
                               defect_nonzero=sum(bool(x) for x in defect),
                               centered_defect_square_numerator=centered,
                               centered_defect_square_denominator=P*P))
            stats['actual_coupled_passes']+=1
            stats['ordered_coupling_values']+=P
            stats['exact_robust_transfer_checks']+=1
            stats['exact_centered_defect_contractions']+=1
            stats['exact_centered_robust_transfer_checks']+=1
            stats['exact_once_quantile_trace_checks']+=1
            stats['exact_weighted_discordant_drop_checks']+=1
            stats['actual_discordant_pairs']+=discordant_count
        totalbase+=basefee;totalpatch+=patchfee
        assert Fraction(totalpatch)>=sumA-E*sumL
        records.append(dict(H=H,c=c,baseline_moves=basefee,patched_moves=patchfee,
                            baseline_span=max(baseline)-min(baseline),
                            patched_span=max(patched)-min(patched),passes=passes,
                            cumulative_robust_A=sumA,
                            cumulative_L_over_tau_num=sumL.numerator,
                            cumulative_L_over_tau_den=sumL.denominator))
        if H==1:break
        H=max(1,H//R);c=c*pow(rho-B,-1,H)%H if H>1 else 0
    assert all((baseline[i],ids[i])<(1+baseline[(i+1)%P],1+ids[(i+1)%P]) for i in range(P))
    assert all((patched[i],pids[i])<(1+patched[(i+1)%P],1+pids[(i+1)%P]) for i in range(P))
    stats['complete_patched_original_histories']+=1
    stats['baseline_moves']+=totalbase;stats['patched_moves']+=totalpatch
    return dict(initialH=initialH,B=B,R=R,M=M,rho=rho,depth=depth,c_top=c_top,
                prefix=prefix,conserved_E=E,period=P,records=records,
                total_baseline_moves=totalbase,total_patched_moves=totalpatch,
                initial_quantile_variance=initial_quantile_variance,
                final_baseline_height=baseline,final_patched_height=patched)


def main():
    stats=dict(complete_patched_original_histories=0,actual_inert_prior_passes=0,
               actual_coupled_passes=0,ordered_coupling_values=0,
               exact_robust_transfer_checks=0,baseline_moves=0,patched_moves=0)
    stats.update(exact_centered_defect_contractions=0,exact_centered_robust_transfer_checks=0)
    stats.update(exact_once_quantile_trace_checks=0,exact_weighted_discordant_drop_checks=0,
                 actual_discordant_pairs=0)
    records=[]
    for case in [(64,8,2,2,7,3,1),(512,8,2,2,7,3,3),(256,16,4,4,15,3,1),(1024,32,4,4,31,3,7)]:
        records.append(run(*case,stats))
    result=dict(scope='Same full-prior-prefix patched source and exact baseline through every remaining rotating stage and real1; small diagnostic cases, not production asymptotics',counts=stats,records=records)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf8')
    print(json.dumps(dict(scope=result['scope'],counts=stats,summary=[dict(H=x['initialH'],B=x['B'],R=x['R'],E=x['conserved_E'],
                rows=[[y['baseline_moves']/x['period'],y['patched_moves']/x['period']] for y in x['records']],
                final_defect_range=[x['records'][-1]['passes'][-1]['defect_min'],x['records'][-1]['passes'][-1]['defect_max']],
                baseline=x['total_baseline_moves']/x['period'],patched=x['total_patched_moves']/x['period']) for x in records])))


if __name__=='__main__':main()
