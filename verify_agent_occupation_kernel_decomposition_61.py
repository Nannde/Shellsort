"""Exact decomposition of the occupation kernel Psi_{q,d}."""
import hashlib, json
from pathlib import Path


def B(D,d): return int(D%d==0)
def A(D,d): return (1 if D>0 else -1 if D<0 else 0)*B(D,d)
def delta(D): return int(D==0)
def F(D,d): return int(D>0 and D%d==0)
def psi(D,q,d): return 2*F(D,d)-F(D-q,d)-F(D+q,d)
def Gamma(D,q,d): return 2*B(D,d)-B(D-q,d)-B(D+q,d)
def Xi(D,q,d): return 2*A(D,d)-A(D-q,d)-A(D+q,d)
def C(D,q,d): return Gamma(D,q,d)
def H(D): return int(D>0)


def primitive(d,q):
    vals=[C(r,q,d) for r in range(d)]
    assert sum(vals)==0
    G=[0]
    for r in range(1,d+1): G.append(G[-1]+C(r,q,d))
    assert G[-1]==0
    return vals,G[:-1]


def main():
    rows=[]
    for d in (2,4,8,16,32):
        for q in (1, d+1, 3*d+1, 5*d+1, 2*d):
            vals,G=primitive(d,q)
            bad=[]; rem_support=[]
            for D in range(-4*max(q,d)-2,4*max(q,d)+3):
                exact=(Gamma(D,q,d)+Xi(D,q,d)-(2*delta(D)-delta(D-q)-delta(D+q)))/2
                assert psi(D,q,d)==exact
                r=psi(D,q,d)-H(D)*C(D,q,d)
                if r: rem_support.append(D)
                if psi(D,q,d)!=(H(D)*C(D,q,d)+r):bad.append(D)
            assert not bad
            assert all(-q < D <= q for D in rem_support)
            # Far positive comb is periodic with zero residue charge.
            far=[(D,psi(D,q,d),C(D,q,d)) for D in range(q+1,q+1+2*d)]
            if q%d==0: assert all(z[1]==0 for z in far)
            else: assert all(z[1]==z[2] for z in far)
            # An orientation-free correction Z(D mod d) cannot cancel both far
            # signs when Gamma is nonzero: same residue occurs at +/-infinity,
            # but Psi is Gamma on the positive side and zero on the negative.
            cancel_obstruction=False
            if q%d:
                for r0 in range(d):
                    if Gamma(r0,q,d):
                        cancel_obstruction=True; break
            rows.append(dict(d=d,q=q,q_residue=q%d,residue_comb=vals,
                primitive=G,zero_mode=sum(vals),remainder_support=[min(rem_support),max(rem_support)] if rem_support else None,
                remainder_count=len(rem_support),orientation_free_cancel_impossible=cancel_obstruction))
    audit=dict(all_checks_passed=True,
      decomposition='F=(B+A-delta)/2; Psi=(Gamma+Xi-(2delta_0-delta_q-delta_-q))/2; equivalently Psi=H*Gamma+R with finite R',
      zero_mode='sum over one residue period of C is exactly zero; C=0 when d divides q',
      primitive='G(t)=sum_{u=1}^t C(u) is d-periodic with G(t+d)=G(t)',
      orientation='For |D|>q, Xi=sgn(D)Gamma, so Psi=Gamma for D>q and 0 for D<−q. Subtracting the zero-mode Gamma/2 leaves the signed comb Xi/2; any orientation-free periodic correction sees the same residue at both signs and cannot cancel both unless Gamma=0 (equivalently d divides q).',
      rows=rows,scope='exact pair-difference kernel; no packing or asymptotic claim')
    out='scratch-agent-occupation-kernel-decomposition-audit-61.json';Path(out).write_text(json.dumps(audit,indent=2))
    print(json.dumps(dict(output=out,rows=len(rows),sha256=hashlib.sha256(Path(out).read_bytes()).hexdigest()),indent=2))

if __name__=='__main__':main()
