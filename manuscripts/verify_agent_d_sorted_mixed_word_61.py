"""Exact finite all-d-sorted-input mixed-word audit; independent new artifact."""
from fractions import Fraction as F
from pathlib import Path
import json
import random
from verify_agent_affine_coset_band_energy_61 import registered_r
from verify_agent_affine_nested_anchor_search_61 import allowed


def cutoff(d):
    M=256
    while M<16*d*registered_r(M):M*=2
    return M


def gap_sorted(v,h):
    return all(v[i]<=v[i+h] for i in range(max(0,len(v)-h)))


def pass_exact(v,q):
    """Output plus exact insertion shifts/comparisons via chain inversion counts."""
    N=len(v)
    if q>=N:return 0,0
    shifts=comp=0
    for a in range(q):
        indices=list(range(a,N,q))
        if len(indices)<=1:continue
        raw=[v[i] for i in indices]
        ordered=sorted(raw)
        n=len(raw)
        if n<=16:
            inv=sum(raw[i]>raw[j] for i in range(n) for j in range(i+1,n))
        else:
            ranks={x:i+1 for i,x in enumerate(ordered)}
            bit=[0]*(n+1)
            inv=0
            for j,x in enumerate(raw):
                r=ranks[x]
                at=r
                below=0
                while at:
                    below+=bit[at]
                    at-=at&-at
                inv+=j-below
                at=r
                while at<=n:
                    bit[at]+=1
                    at+=at&-at
        minimum=raw[0]
        failed=0
        for x in raw[1:]:
            if x>minimum:failed+=1
            minimum=min(minimum,x)
        shifts+=inv
        comp+=inv+failed
        for i,x in zip(indices,ordered):v[i]=x
    return shifts,comp


def initial(rng,N,d,mode):
    if mode=='random':
        out=list(range(N))
        rng.shuffle(out)
        for a in range(min(d,N)):
            pos=list(range(a,N,d))
            vals=sorted(out[i] for i in pos)
            for i,x in zip(pos,vals):out[i]=x
        return out
    out=[None]*N
    top=N
    for a in range(min(d,N)):
        pos=list(range(a,N,d))
        low=top-len(pos)
        for i,x in zip(pos,range(low,top)):out[i]=x
        top=low
    assert top==0
    return out


def run(N,d,mode,seed):
    rng=random.Random(seed)
    v=initial(rng,N,d,mode)
    assert gap_sorted(v,d)
    Mmin=cutoff(d)
    Mtop=1<<(max(N,Mmin)-1).bit_length()
    p=Mtop+1
    assert p%d==1 and gap_sorted(v,p)
    previous=N+Mtop
    word=[]
    total_shift=total_comp=regular_passes=executed_passes=bands=0
    sum_r=0
    max_regular=F(0)
    M=Mtop
    while M>=Mmin:
        r=registered_r(M)
        assert M>=16*d*r and M%(4*d)==0
        h=M-d+3
        events=[(M-1,'negative'),(h,'mixer'),(3*M//4,'divisible'),(M//2,'divisible')]
        for j in range(r-1,-1,-1):
            first,n=allowed(M,r,d,j)
            q=first+d*(n//2)
            events.append((q,'regular'))
        events.sort(reverse=True)
        assert len({q for q,kind in events})==len(events)
        for q,kind in events:
            assert q<previous
            previous=q
            assert gap_sorted(v,d) and gap_sorted(v,p)
            if kind=='regular':
                Delta=p-q
                assert 0<Delta<=F(2*M,r)
                assert gap_sorted(v,h)
                assert 3*q-h>=2*Delta
            shift,comp=pass_exact(v,q)
            assert comp<=shift+N and gap_sorted(v,d) and gap_sorted(v,p)
            if kind=='regular':
                assert shift<=2*N and comp<=3*N
                p=q
                regular_passes+=1
                max_regular=max(max_regular,F(shift,N))
            elif kind=='divisible':assert shift==0
            else:
                assert shift<=N*((d*p+q-1)//q)
                assert shift<=3*d*N
            if q<N:
                word.append(q)
                executed_passes+=1
            total_shift+=shift
            total_comp+=comp
        bands+=1
        sum_r+=r
        M//=2
    retained=p
    for q in [d+1,1]:
        assert q<previous
        previous=q
        shift,comp=pass_exact(v,q)
        if q==d+1:
            assert shift<=N*((d*retained+q-1)//q)<=N*retained
            assert comp<=N*(retained+1)
            assert gap_sorted(v,d) and gap_sorted(v,d+1)
        else:
            conductor=d*(d-1)
            assert shift<=N*(conductor-1)
            assert comp<=N*conductor
        if q<N:
            word.append(q)
            executed_passes+=1
        total_shift+=shift
        total_comp+=comp
    assert all(word[i]>word[i+1] for i in range(len(word)-1))
    assert all(0<q<N for q in word) and (N<2 or word[-1]==1)
    assert v==list(range(N))
    Wbound=N*(2*sum_r+6*d*bands+Mmin+d*(d-1))
    Cbound=N*(3*sum_r+(6*d+4)*bands+Mmin+1+d*(d-1))
    assert total_shift<=Wbound and total_comp<=Cbound
    return dict(N=N,d=d,mode=mode,top=Mtop,cutoff=Mmin,bands=bands,
                virtual_regular_passes=regular_passes,actual_passes=executed_passes,
                total_shifts=total_shift,total_comparisons=total_comp,
                proved_shift_bound=Wbound,proved_comparison_bound=Cbound,
                maximum_regular_shifts_over_N=float(max_regular))


def main():
    # Non-affine arbitrary finite permutations, including a non-dyadic N and
    # the case where all retained high-scale passes are vacuous.
    cases=[(4*cutoff(8)+37,8,'reversed_columns'),
           (2*cutoff(8)+53,8,'random'),
           (cutoff(16)+73,16,'random'),(3001,32,'reversed_columns')]
    rows=[]
    for j,(N,d,mode) in enumerate(cases):
        row=run(N,d,mode,2026101122+j)
        rows.append(row)
        print(json.dumps(row),flush=True)
    result=dict(all_checks_passed=True,cases=rows,
                scope='finite all-initially-d-sorted-input word bound; no arbitrary unsorted-input upper')
    Path('scratch-agent-d-sorted-mixed-word-audit-61.json').write_text(json.dumps(result,indent=2),encoding='utf-8')


if __name__=='__main__':main()
