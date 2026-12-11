"""AL3 coset phases and an actual prefix-inert long-insertion witness."""
from collections import Counter
from fractions import Fraction
import json
import math
from pathlib import Path
import random
import subprocess

from verify_agent_all_local_drift_obstruction_61 import phase_size
from verify_agent_all_local_deterministic_net_actual_61 import valid_drift_subset


def coset_phase(M,d,rng,totals):
    J=M//2;r=phase_size(M);b=Fraction(J,r);windows=[]
    assert d&(d-1)==0 and d>=4 and 8*d<=r
    for k in range(r):
        a=J+k*J//r;w=(k+1)*J//r-k*J//r
        lo=a+(w+3)//4;hi=a+3*w//4
        first=lo+(1-lo)%d;last=hi-(hi-1)%d
        assert first<=last
        windows.append((first,(last-first)//d+1))
    for trial in range(200):
        selected=[first+d*rng.randrange(count) for first,count in windows]
        if valid_drift_subset(M,selected):break
    else:raise AssertionError('finite coset sample failed')
    assert len(set(selected))==r and all(g%d==1 for g in selected)
    assert all(4*(v-u)>=b for u,v in zip(selected,selected[1:]))
    assert max([selected[0]-J]+[v-u for u,v in zip(selected,selected[1:])]+[M-selected[-1]])<=2*b
    # The m/d Fourier mode gives this exact regular-edge value.
    mode=sum(4*math.sin(math.pi*((g-J)%d)/d)**2 for g in selected)/r
    assert abs(mode-4*math.sin(math.pi/d)**2)<1e-12
    totals['exact_AL3_coset_phase_sets']+=1
    totals['exact_AL3_moduli_checked']+=J-1
    return dict(r=r,d=d,b=str(b),selected=selected,mode_energy=mode)


def existence_parameters(totals):
    for j in range(32768,65537,256):
        M=1<<j;J=M//2;L=j*math.log(2);r=phase_size(M)
        d=1<<((r//8).bit_length()-1);b=Fraction(J,r)
        ellmin=J//r//2-2
        assert math.log(L)>10 and r<=4*L and b>=128
        assert ellmin//d-1>=r*d
        assert (8*b+12)/(b/2-2)<17
        f=.5*r*math.log(r/480)
        assert f>2*L
        assert 2*math.log(r)+r*math.log(7/8)<math.log(.25)
        totals['coset_existence_parameter_checks']+=1


def main():
    totals=Counter();existence_parameters(totals);rng=random.Random(61929)
    d=16;K=7;n=1<<19;base=1<<16;phases={};gaps=set()
    for j in range(16,20):
        M=1<<j;row=coset_phase(M,d,rng,totals);phases[M]=row
        gaps.update(row['selected']);gaps.update((M//2,3*M//4,M-1))
    q=phases[base]['selected'][-1]
    prefix=sorted((g for g in gaps if g>q),reverse=True)
    assert q%d==1 and K*q<n and all(g%d in (0,1,d-1) for g in prefix)
    # Integer residue certificate excludes every positive q-multiple through Kq.
    for k in range(1,K+1):
        assert 2*k-1<d
        assert not any((k-residue)%d==0 for residue in range(-(k-1),k))
        totals['certified_target_chain_antichain_pairs']+=K+1-k
    compiler=r'C:\msys64\mingw64\bin\g++.exe'
    cpp=Path('scratch_agent_coset_prefix_long_insertion_61.cpp')
    exe=cpp.with_suffix('.exe').resolve()
    subprocess.run([compiler,'-O2','-std=c++17',str(cpp),'-o',str(exe)],check=True,capture_output=True,text=True)
    payload=f'{n} {q} {K} {len(prefix)}\n'+' '.join(map(str,prefix))+'\n'
    output=subprocess.run([str(exe)],input=payload,text=True,capture_output=True,check=True).stdout
    nn,qq,kk,pp,prefix_w,target_w,key_w,source_hash=map(int,output.split())
    assert (nn,qq,kk,pp)==(n,q,K,len(prefix)) and prefix_w==0 and key_w==K
    totals['actual_prefix_inert_target_orbits']+=1
    result=dict(all_checks_passed=True,summary=dict(totals),phase_sets=phases,
                actual_witness=dict(N=n,q=q,K=K,prefix_passes=len(prefix),prefix_moves=prefix_w,
                                    target_moves=target_w,target_key_moves=key_w,source_fnv64=source_hash),
                scope='nonconstant insertion-cap obstruction; no worst-input asymptotic cost bound')
    Path('scratch-agent-coset-quasiuniform-long-insertion-audit-61.json').write_text(json.dumps(result,indent=2))
    print(json.dumps(dict(totals),sort_keys=True));print(json.dumps(result['actual_witness'],indent=2))


if __name__=='__main__':main()
