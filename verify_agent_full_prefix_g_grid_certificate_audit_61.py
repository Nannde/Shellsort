"""Exact AL3 failure and scale-aware weak-character audit; frozen files read-only."""
from fractions import Fraction
import json,math
from pathlib import Path

def ceildiv(a,b):return (a+b-1)//b
def r_phase(n):
    L=n*math.log(2);return math.ceil(max(128,16*L/math.log(L)))
def phase(M,g):
    # M is the physical upper endpoint of the phase [M/2,M).
    r=r_phase(M.bit_length()-1);H=M//2;G=[]
    for j in range(r):
        a=H+j*H//r;b=H+(j+1)*H//r;w=b-a
        lo=a+ceildiv(w,4);hi=a+3*w//4
        first=3*g+8*g*ceildiv(lo-3*g,8*g);count=(hi-first)//(8*g)+1
        assert count>0
        v=first+8*g*(count//2)
        assert lo<=v<=hi and v%g==0 and v%8==1
        G.append(v)
    assert len(set(G))==r and g<=H
    drift=sum(min(v%g,(-v)%g) for v in G)
    assert drift==0 and 4*drift<g
    return dict(log2_phase_upper=M.bit_length()-1,regular_count=r,AL3_test_modulus=g,
                exact_regular_drift=drift,required_strict_drift=str(Fraction(g,4)),
                all_regular_points_legal_grid=True)

def spectral_formula(m,n,j,b):
    g=(1<<m)-5;S=1<<(n+j);a=5*(1<<j);u=(S-a)//g
    assert S%g==a and 1<=u<S
    Z=sum(Fraction(1,2**k*(k+1)**2) for k in range(b+1))
    E=sum(Fraction(1,2**k*(k+1)**2)/Z*Fraction(40*a*a*4**k,g*g) for k in range(b+1))
    assert E<Fraction(80*a*a*2**b,g*g)
    return E

def main():
    frozen=json.loads(Path('scratch-agent-frequency-two-full-prefix-drop-audit-61.json').read_text())
    rows=[]
    for old in frozen['selected_legal_older_word_certificates']:
        m,n=old['m'],old['n'];g=(1<<m)-5;M=1<<n;R=m;r=r_phase(n)
        assert pow(2,n,g)==5 and m*m<=n<m*m+g
        t=ceildiv(M-28*r,32*r*g);K=(M-5)//g-8*t;q=K*g-2;N=q*R
        L=N.bit_length()-1-n;b0=math.floor(2*math.sqrt(math.log(n*math.log(2)))/(4*math.log(2)))
        raw=phase(2*M,g);windows=[]
        for j in range(old['J']+1):
            b=math.floor(2*math.sqrt(math.log((n+j)*math.log(2)))/(4*math.log(2)))
            if j+b+1>L:continue
            E=spectral_formula(m,n,j,b)
            assert 2**(j+b+1)*M<=1<<(N.bit_length()-1)
            assert E<Fraction(500*m*m,g*g)
            k=math.isqrt(4*(m+1));k+=int(k*k<4*(m+1))
            threshold_lower=Fraction(1,3**k)
            assert E<threshold_lower
            windows.append(dict(log2_base=n+j,b=b,character_floor_S_over_g=True,
                regular_energy_upper=str(E),uniform_energy_upper=str(Fraction(500*m*m,g*g)),
                required_energy_lower=str(threshold_lower),raw_test_fails=True,
                above_registered_fixed_cutoff_not_asserted=True))
        assert bool(windows)==(b0+1<=L)
        rows.append(dict(m=m,n=n,g=g,R=R,log2_P_over_M=L,phase_AL3_failure=raw,
            raw_fitting_spectral_windows=windows))
    rational=0
    for m in range(16,257):
        g=(1<<m)-5;k=math.isqrt(4*(m+1));k+=int(k*k<4*(m+1))
        assert Fraction(500*m*m,g*g)<Fraction(1,3**k)
        assert m*m+g+(m-1).bit_length()<(1<<(m+1))
        rational+=1
    identities=0
    for m in range(4,11):
        g=(1<<m)-5;n=m
        while n<m*m:n+=next(order for order in range(1,g+1) if pow(2,order,g)==1)
        assert pow(2,n,g)==5
        M=1<<n
        for j in range((m-1).bit_length()+1):
            if 5*(1<<j)>=g:continue
            S=M<<j;a=S%g;u=S//g
            for k in range(4):
                low=ceildiv((S<<k),g);high=((S<<(k+1))-1)//g
                for z in (low,(low+high)//2,high):
                    v=z*g
                    assert Fraction(u*v,S)==z-Fraction(a*v,g*S)
                    assert Fraction(a*v,g*S)<Fraction(a*(1<<(k+1)),g)
                    identities+=1
    audit=dict(all_checks_passed=True,rows=rows,uniform_rational_threshold_checks=rational,
        exact_character_phase_identities=identities,
        conclusion='Every completed g-grid phase fails registered regular-set AL3; every tested fitting older-prefix weighted window fails its actual scale-dependent threshold.',
        scope='No rejection of untested near-top windows, no new cost upper/lower, no assertion that finite rows exceed the registered fixed spectral cutoff.')
    Path('scratch-agent-full-prefix-g-grid-certificate-audit-61.json').write_text(json.dumps(audit,indent=2))
    print(dict(all_checks_passed=True,rows=[dict(m=row['m'],n=row['n'],
        AL3_drift=row['phase_AL3_failure']['exact_regular_drift'],
        raw_spectral_window_count=len(row['raw_fitting_spectral_windows'])) for row in rows],
        uniform_rational_threshold_checks=rational,exact_character_identities=identities))

if __name__=='__main__':main()
