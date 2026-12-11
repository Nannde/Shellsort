"""High-precision audit of elementary Pratt mesh quantification."""
import json
from decimal import Decimal,localcontext,ROUND_HALF_EVEN,ROUND_FLOOR
from pathlib import Path


def main():
    choices=nets=thresholds=coefficients=0
    with localcontext() as ctx:
        ctx.prec=100
        D=Decimal;ln2=D(2).ln();ln3=D(3).ln();alpha=ln3/ln2;tol=D('1e-85')
        for K in range(1,41):
            candidates=[]
            for k in range(1,K+1):
                m=int((D(k)*alpha).to_integral_value(rounding=ROUND_HALF_EVEN))
                eps=abs(D(k)*alpha-D(m))
                candidates.append((eps,k,m))
            eps,k,m=min(candidates)
            assert 0<eps<=D(1)/K+tol
            assert abs(3**k-2**m)>=1 and max(3**k,2**m)<2*3**k
            assert eps>=D(1)/(2*ln2*D(3)**k)-tol
            J=int((D(1)/eps).to_integral_value(rounding=ROUND_FLOOR));B=k*J
            assert D(B)<=2*ln2*K*D(3)**K+tol
            points=[]
            for j in range(J+1):
                value=D(j*k)*alpha
                points.append(value-value.to_integral_value(rounding=ROUND_FLOOR))
            points.sort()
            gaps=[points[i+1]-points[i] for i in range(len(points)-1)]+[1+points[0]-points[-1]]
            assert max(gaps)<=eps+tol
            choices+=1;nets+=len(points)
        for K in range(3,41):
            t=D(3)**(2*K)
            assert t>=729
            assert 2*ln3*K*(D(3)**K)<=t.sqrt()*t.ln()*(1+tol)
            assert t.ln()<=t.sqrt()
            assert 1+(t+1)*ln2<=t
            assert t*ln2>=2*t.ln() and K<=t
            thresholds+=1
            delta=(ln2/K).exp()-1
            assert delta<=D(1)/K and delta<=(-D(1)).exp()
            coefficient_upper=2*(1+delta)*(2*delta*(1/delta).ln()+2*delta+D(1)/K)
            assert coefficient_upper<=14*D(K).ln()/K
            coefficients+=1
    result=dict(pigeonhole_choices=choices,finite_net_points=nets,
                explicit_threshold_checks=thresholds,entropy_coefficient_checks=coefficients,
                all_checks_passed=True)
    Path('scratch-agent-pratt-quantitative-mesh-audit-61.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result))

if __name__=='__main__':main()
