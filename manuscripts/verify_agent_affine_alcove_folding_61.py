"""Canonical torus folding vs inversion counts, path lemma, and factor-four family."""
import cmath
import itertools
import json
import math
from pathlib import Path
import random
from verify_agent_affine_coset_band_energy_61 import step


def fold(v,q):
    d=len(v);s=q%d
    assert math.gcd(s,d)==1
    order=[j*s%d for j in range(d)]
    P=d*q;y=[v[a]+q*j for j,a in enumerate(order)]
    residues=sorted(z%P for z in y)
    assert len(set(residues))==d
    assert (sum(y)-sum(residues))%P==0
    c,h=divmod((sum(y)-sum(residues))//P,d)
    z=[x+c*P for x in residues[h:]]+[x+(c+1)*P for x in residues[:h]]
    assert sum(z)==sum(y)
    assert all(z[j]<z[j+1] for j in range(d-1)) and z[-1]<z[0]+P
    out=[None]*d
    for j,a in enumerate(order):out[a]=z[j]-q*j
    return out


def character(v,q,s,t):
    d=len(v);P=d*q
    return sum(cmath.exp(2j*math.pi*t*((v[(j*s)%d]+q*j)%P)/P)
               for j in range(d))/d


def peaks(v):
    signs=[1 if v[(a+1)%len(v)]>v[a] else -1 if v[(a+1)%len(v)]<v[a] else 0
           for a in range(len(v))]
    signs=[x for x in signs if x]
    return sum(signs[a]!=signs[(a+1)%len(signs)] for a in range(len(signs)))//2


def main():
    rng=random.Random(202610115)
    counts=dict(canonical_passes=0,character_checks=0,path_candidates=0,
                admissible_path_lemma_checks=0,exact_annihilation_windows=0)
    for d in [3,4,5,8,16,32]:
        for trial in range(16):
            pi=list(range(d));rng.shuffle(pi)
            k=[rng.randrange(-4,5) for _ in range(d-1)];k.append(-sum(k))
            v=[pi[a]-a+d*k[a] for a in range(d)]
            for j in range(12):
                s=rng.choice([x for x in range(1,d) if math.gcd(x,d)==1])
                q=d*rng.randrange(1,80)+s
                out,L,S,K=step(v,q)
                assert fold(v,q)==out
                E=sum(x*x for x in out)
                for t in range(1,d):
                    chi=character(v,q,s,t)
                    assert abs(chi-character(out,q,s,t))<1e-9
                    floor=d**3*q*q*abs(chi)**2/(4*math.pi**2*t*t)
                    assert floor<=E+1e-7*max(1,E)
                    counts['character_checks']+=1
                v=out;counts['canonical_passes']+=1

    for d in [3,4,5]:
        for pi in itertools.permutations(range(d)):
            for prefix in itertools.product(range(-1,2),repeat=d-1):
                k=(*prefix,-sum(prefix))
                alpha=[pi[a]+d*k[a] for a in range(d)]
                counts['path_candidates']+=1
                increments=[alpha[a+1]-alpha[a] for a in range(d-1)]+[alpha[0]+d-alpha[-1]]
                if all(-1<=x<=2 for x in increments):
                    assert all(abs(alpha[a]-a)<=1 for a in range(d))
                    counts['admissible_path_lemma_checks']+=1

    for d in [4,8,16,32]:
        q=100*d-1
        for a in range(d):
            v=[0]*d;v[a]=-q;v[(a+1)%d]=q
            assert all(v[a]-v[(a+1)%d]<=q+2 for a in range(d))
            assert all(v[a]-v[(a-1)%d]<=2*q+1 for a in range(d))
            assert fold(v,q)==[0]*d
            assert sum(x*x for x in v)<=d*q*q
            counts['exact_annihilation_windows']+=1

    sharp=[]
    for d in [16,32,64,128,256]:
        q=d*10000-1;c=9996;h=d//3
        H=[2*a if a<=h else max(0,3*h-a) for a in range(d)]
        pi=[0]*d
        for j,a in enumerate(sorted(range(d),key=lambda a:(-H[a],a))):pi[a]=j
        v=[d*c*H[a]+pi[a]-a-c*sum(H) for a in range(d)]
        assert sum(v)==0 and len({(a+v[a])%d for a in range(d)})==d
        assert all(v[a]-v[(a+1)%d]<=q+2 for a in range(d))
        assert all(v[a]-v[(a-1)%d]<=2*q+1 for a in range(d))
        out,L,S,K=step(v,q)
        assert fold(v,q)==out and peaks(v)==peaks(out)==1
        E0=sum(x*x for x in v);E1=sum(x*x for x in out)
        sharp.append(dict(d=d,q=q,Ebefore=E0,Eafter=E1,ratio=E0/E1,
                          normalized_before=E0/(q*q*d**3),
                          normalized_after=E1/(q*q*d**3),cyclic_peaks=1))
    assert sharp[-1]['ratio']>3.99
    result=dict(all_checks_passed=True,counts=counts,sharp_family=sharp,
                scope='exact pass formula and sharp inverse-class barrier; no same-orbit persistence')
    Path('scratch-agent-affine-alcove-folding-audit-61.json').write_text(
        json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result))


if __name__=='__main__':main()
