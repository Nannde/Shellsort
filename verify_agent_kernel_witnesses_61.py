"""Direct witness checks for weighted d-inversion kernel failures."""
import hashlib, json, math
from pathlib import Path


def qsort(x, q):
    y=x[:]
    for i in range(q,len(y)):
        z=y[i];j=i
        while j>=q and y[j-q]>z:y[j]=y[j-q];j-=q
        y[j]=z
    return y


def lca(a,b,bits):
    if a==b:return 0.0
    return (bits-(a^b).bit_length()+1)/bits


def phi(x,d,kind):
    bits=max(1,(len(x)-1).bit_length());t=0.0
    for i in range(len(x)):
        for j in range(i+d,len(x),d):
            if x[i]<=x[j]:continue
            z=x[i]-x[j]
            t += {'constant':1.0,'linear':float(z),'sqrt':math.sqrt(z),
                  'log':math.log2(1+z),'lca':lca(x[i],x[j],bits)}[kind]
    return t


def check(kind,N,d,q,x):
    y=qsort(x,q);a=phi(x,d,kind);b=phi(y,d,kind)
    assert b>a+1e-12
    return dict(kind=kind,N=N,d=d,q=q,input=x,output=y,phi_before=a,phi_after=b)


def main():
    witnesses=[
      check('constant',6,2,3,[1,3,2,4,5,0]),
      check('lca',4,1,3,[2,0,3,1]),
      check('sqrt',7,2,3,[3,0,2,4,5,1,6]),
      check('log',7,2,3,[4,2,0,3,5,1,6]),
    ]
    audit=dict(all_checks_passed=True,
      scope='direct finite witnesses only; no claim of complete kernel enumeration',
      witnesses=witnesses,
      prior_search_coverage='The earlier search loop broke out of the kernel loop after the first counterexample for a fixed (N,d,q), so it did not exhaustively test all kernels. Random N<=20 checks were external probes, not part of that verifier audit.',
      linear_span='Universal monotonicity is supplied by the separate §247 theorem; this artifact does not re-prove it.',
      sufficient_condition='For a fixed paired rearrangement, an oriented submodular/Monge kernel K(a,b)=0 for a<=b and K(a,b)=phi((a-b)+) with the required quadrangle inequality contracts under simultaneous increasing rearrangement. Applying this to a q-pass requires proving that the physical-lag pairing is exactly such a rearrangement; the condition is not automatic for arbitrary residue reassignment.',
      capacity_warning='Convex span phi has at least linear growth and therefore cannot reduce the rank-span capacity obstruction.')
    out='scratch-agent-kernel-witnesses-audit-61.json';Path(out).write_text(json.dumps(audit,indent=2))
    print(json.dumps(dict(output=out,witnesses=len(witnesses),sha256=hashlib.sha256(Path(out).read_bytes()).hexdigest()),indent=2))

if __name__=='__main__':main()
