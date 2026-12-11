"""CD7--12 actual finite integer-key executions and one original relabelling."""
from pathlib import Path
from random import Random
from collections import Counter
import json


def run(x,g):
    W=C=0
    for root in range(g,len(x)):
        key=x[root];j=root
        while j>=g:
            C+=1
            if x[j-g]<key:break
            x[j]=x[j-g];j-=g;W+=1
        x[j]=key
    return W,C,max(0,len(x)-g)


def main():
    rng=Random(28102861); totals=Counter()
    for bits in range(1,10):
        P=1<<bits
        for _ in range(12):
            mask=rng.randrange(P)
            mapped=[(u-2*(u&mask))%P for u in range(P)]
            assert len(set(mapped))==P
            totals['wf_mask_bijection_parameters']+=1
            totals['wf_mask_residues']+=P
    for n in [4,8,16,32]:
        for trial in range(30):
            xv=rng.sample(range(-4*n,5*n),n)
            yv=[rng.randrange(-5*n,5*n) for _ in range(n)]
            x=list(zip(xv,range(n)));y=list(zip(yv,range(n)))
            ys=sorted(range(n),key=lambda i:y[i]);xs=sorted(xv)
            zv=[0]*n
            for rank,i in enumerate(ys):zv[i]=xs[rank]
            z=list(zip(zv,range(n)))
            spacing=min(xs[i+1]-xs[i] for i in range(n-1))
            e=[xv[i]-yv[i] for i in range(n)];E=sum(e)
            rawVnum=sum((n*t-E)**2 for t in e)
            V0=sum((xv[i]-zv[i])**2 for i in range(n))
            assert V0*n*n<=4*rawVnum
            lossbudget=0
            word=[rng.randrange(1,n+3) for _ in range(6)]+[max(1,n//3),2,1]
            for t,g in enumerate(word):
                before=sum((a[0]-b[0])**2 for a,b in zip(x,z))
                dx=dy=discordant=lost=0
                tau=[1,3,7][t%3]
                for i in range(n):
                    for j in range(i+g,n,g):
                        a=x[i][0]-x[j][0];b=z[i][0]-z[j][0]
                        if a*b<0:
                            dx+=abs(a);dy+=abs(b);discordant+=1
                        if a>=tau and b<0:lost+=1
                wx,cx,sx=run(x,g);wz,cz,sz=run(z,g);wy,cy,sy=run(y,g)
                assert (wz,cz,sz)==(wy,cy,sy)
                assert [i for _,i in z]==[i for _,i in y]
                after=sum((a[0]-b[0])**2 for a,b in zip(x,z))
                drop=before-after
                assert drop>=2*spacing*dx and drop>=2*spacing*dy
                assert drop>=2*spacing*tau*lost
                lossbudget+=tau*lost
                assert 2*spacing*lossbudget<=V0
                totals.update(common_passes=1,weighted_discordant_pairs=discordant,
                              selected_lost_edges=lost,weighted_selected_loss=tau*lost,
                              baseline_moves=wx,comparison_moves=wy,
                              comparisons_x_and_y=cx+cy,scans_x_and_y=sx+sy)
            assert [v for v,_ in x]==[v for v,_ in z] and y==sorted(y)
            totals['original_quantile_pairs']+=1
    output=dict(scope='CD finite separated-key quadratic DROP and original quantile bridge; no later reranking',totals=dict(totals))
    Path(__file__).with_suffix('.json').write_text(json.dumps(output,indent=2),encoding='utf8')
    print(json.dumps(totals))


if __name__=='__main__':main()
