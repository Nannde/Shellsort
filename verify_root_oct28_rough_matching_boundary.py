"""Independent finite/affine matching coupling at every complete checkpoint."""
from pathlib import Path
from fractions import Fraction
import json
from scratch_root_oct28_rough_core_history_probe import source_displacements, requests


def insertion(raw,g):
    W=C=B=0
    for i in range(g,len(raw)):
        B+=1
        key,j=raw[i],i
        while j>=g:
            C+=1
            if raw[j-g]<=key:
                break
            raw[j]=raw[j-g];j-=g;W+=1
        raw[j]=key
    return W,C,B


def canonical_transfer_audit(weights=(Fraction(1),)):
    """Direct centered canonical source; full ordinary cost at safe finite sizes."""
    rows=[];checks=0;passes=0;inert=0
    for j,lam in ((j,lam) for j in (2,3) for lam in weights):
        Q=3**j;R=1<<((2*Q).bit_length()-1)
        v=[(Q-1)//2*(R-1-2*(pow(Q,-1,R)*i%R)) for i in range(R)]
        D=(Q-1)*(R-1)//2;U=2*D+1
        assert sum(v)==0 and max(map(abs,v))==D
        assert len({(i+v[i])%R for i in range(R)})==R
        effective=requests(U,[1,5,11]);T=sum(g for g,_ in effective)
        for extra in (0,1):
            n=4*T+2*R+extra
            original=[i+v[i%R] for i in range(n)]
            keys=sorted(original);rank={y:i for i,y in enumerate(keys)}
            assert len(rank)==n
            finite=[rank[y] for y in original];periodic=v[:]
            margin=0;E=0;totals=[0,0,0]
            actual_word=sorted(requests(n,[1,5,11]),
                               key=lambda item:(Fraction(item[0]**2,item[1])*(lam if item[1]==5 else 1),item[0]),
                               reverse=True)
            for g,core in actual_word:
                assert all(finite[i]<finite[i+g*p] for p in(2,3) for i in range(n-g*p))
                if g<U:
                    starts=[i for i in range(R) if periodic[i]>g+periodic[(i+g)%R]]
                    assert all((i+g)%R not in starts for i in starts)
                    out=periodic[:]
                    for i in starts:
                        k=(i+g)%R;out[i]=periodic[k]+g;out[k]=periodic[i]-g
                    cost=insertion(finite,g);margin+=g;periodic=out;E+=len(starts)
                    assert cost[0]>=((n-2*T)//R)*len(starts)
                    assert all(keys[finite[i]]==i+periodic[i%R] for i in range(margin,n-margin))
                    checks+=max(0,n-2*margin)
                else:
                    cost=insertion(finite,g);assert cost[0]==0;inert+=1
                totals=[a+b for a,b in zip(totals,cost)];passes+=1
            assert finite==list(range(n)) and not any(periodic) and margin==T
            assert 2*R*totals[0]>=n*E
            if Fraction(44,45)<lam<=Fraction(11,5):assert 32*E>=3*R*j
            rows.append(dict(j=j,Q=Q,R=R,D=D,U=U,T=T,N=n,periodic_moves=E,
                             weight=[lam.numerator,lam.denominator],
                             ordinary_W_C_B=totals,scope='literal finite execution, not asymptotic j>=8 bound'))
    size_checks=0
    for j in range(8,129):
        Q=3**j;R=1<<((2*Q).bit_length()-1);U=(Q-1)*(R-1)+1
        for n in (4*81**j,4*81**j+1,4*81**(j+1)-1):
            assert U*U<=n and R*R<=n and n>=2**32
            # The sufficient radius 4T+2R is <=18U bitlength(U)+2R.
            assert 18*U*U.bit_length()+2*R<=n
            ell=(2*Q).bit_length()-1
            depth=min((j-2)//4,(ell-5)//2)
            assert 16*(depth+1)*(j-1-depth)>=j*j
            size_checks+=1
    return dict(status='PASS',ordinary_originals=len(rows),finite_passes=passes,
                protected_raw_label_checks=checks,inert_large_passes=inert,
                integer_size_checks=size_checks,rows=rows,
                scope='RF direct canonical finite transfer plus arithmetic all-N sizing; CT30--33 supplies asymptotic periodic proof.')


def main():
    counts=dict(originals=0,finite_passes=0,central_values=0,
                effective_couplings=0,inert_large_passes=0,fee_lower_checks=0)
    results=[]
    for m,k in [(2,2),(2,3),(3,2),(3,3),(4,3),(4,4)]:
        initial=source_displacements(m,k)
        R=len(initial);D=max(map(abs,initial));cutoff=2*D+1
        effective=requests(cutoff,[1,5,11]);T=sum(g for g,_ in effective)
        assert 2*T<=9*cutoff*(cutoff.bit_length())
        for extra in [0,1]:
            n=4*T+2*R+extra
            raw_original=[i+initial[i%R] for i in range(n)]
            sorted_keys=sorted(raw_original)
            rank={x:i for i,x in enumerate(sorted_keys)}
            assert len(rank)==n
            finite=[rank[x] for x in raw_original]
            periodic=initial.copy()
            margin=0;total=[0,0,0];period_fee=0
            for g,core in requests(n,[1,5,11]):
                assert all(finite[i]<finite[i+2*g] for i in range(n-2*g))
                assert all(finite[i]<finite[i+3*g] for i in range(n-3*g))
                if g>=cutoff:
                    cost=insertion(finite,g)
                    assert cost[0]==0
                    counts['inert_large_passes']+=1
                else:
                    inv=[i for i in range(R) if periodic[i]>g+periodic[(i+g)%R]]
                    chosen=set(inv)
                    assert all((i+g)%R not in chosen for i in inv)
                    next_v=periodic.copy()
                    for i in inv:
                        j=(i+g)%R
                        next_v[i]=periodic[j]+g
                        next_v[j]=periodic[i]-g
                    cost=insertion(finite,g)
                    assert cost[0]>=((n-2*T)//R)*len(inv)
                    margin+=g
                    periodic=next_v
                    assert max(map(abs,periodic))<=D
                    for i in range(margin,n-margin):
                        assert sorted_keys[finite[i]]==i+periodic[i%R]
                    counts['central_values']+=max(0,n-2*margin)
                    period_fee+=len(inv)
                    counts['effective_couplings']+=1
                    counts['fee_lower_checks']+=1
                total=[a+b for a,b in zip(total,cost)]
                counts['finite_passes']+=1
            assert margin==T and finite==list(range(n)) and not any(periodic)
            assert 2*R*total[0]>=n*period_fee
            counts['originals']+=1
            results.append(dict(m=m,k=k,N=n,R=R,D=D,T=T,
                                periodic_moves=period_fee,ordinary_W_C_scans=total))
    canonical=canonical_transfer_audit()
    weighted=canonical_transfer_audit((Fraction(49,50),Fraction(2),Fraction(11,5)))
    weighted['scope']='RF8 ordinary all-N transfer of CT40 linear-height bound; no quadratic moves bound at weight2 claimed.'
    record=dict(status='PASS',counts=counts,cases=results,canonical_transfer=canonical,
                weighted_canonical_transfer=weighted,
                scope='All-checkpoint finite boundary transfer; canonical asymptotic proof supplied by CT30--33 and RF7.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(record,indent=2)+'\n')
    print(json.dumps(dict(status=record['status'],counts=counts,largest_case=results[-1])))


if __name__=='__main__':
    main()
