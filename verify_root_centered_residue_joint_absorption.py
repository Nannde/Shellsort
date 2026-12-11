"""Independent537 centered-cut proof, sharp sources and signed actual-word audit."""
from fractions import Fraction as F
from itertools import permutations
from math import gcd,lcm,isqrt
from pathlib import Path
from random import Random
import json
from scratch_root_centered_residue_transport import (
    centered_error_parameters,centered_transport_cap,sharp_discrepancy_source,
    lifted_discrepancy_source,
)
from scratch_root_joint_anchor_absorption import joint_anchor_switch_bound,anchored_frame_word_bound
from scratch_root_anchor_residue_transport import anchor_transport_cap,anchor_transport_source
from scratch_root_anchor_move_transfer import anchor_transport_move_cap


def state(x,d):
    u=[0]*len(x);Q=I=0
    for r in range(min(d,len(x))):
        vals=x[r::d];rr={v:j for j,v in enumerate(sorted(vals))};tree=[0]*(len(vals)+1)
        for j,v in enumerate(vals):
            a=rr[v];u[r+d*j]=j-a;Q+=(j-a)**2
            pos=a+1;seen=0
            while pos:seen+=tree[pos];pos-=pos&-pos
            I+=j-seen;pos=a+1
            while pos<len(tree):tree[pos]+=1;pos+=pos&-pos
    return F(d*Q,2),u,I


def run(x,word):
    x=list(x);W=C=B=0;history=[]
    for g in word:
        before=tuple(x);w=c=b=0
        for i in range(g,len(x)):
            b+=1;key=x[i];j=i
            while j>=g:
                c+=1
                if x[j-g]<key:break
                x[j]=x[j-g];j-=g;w+=1
            x[j]=key
        history.append((g,before,tuple(x),w,c,b));W+=w;C+=c;B+=b
    return tuple(x),W,C,B,history


def count_residue(v,p,m):return 0 if v<=p else (v-1-p)//m+1


def closure(gens,n):
    held=[True]+[False]*(n-1)
    for k in range(1,n):held[k]=any(g<=k and held[k-g] for g in gens)
    return held


def main():
    out=dict(status='passed');rng=Random(537)
    params=primitive=0
    for q in range(1,19):
        for e in range(1,10):
            for f in range(1,10):
                if gcd(q,e)>1 or gcd(q,f)>1:continue
                z=centered_error_parameters(q,e,f);L=lcm(e,f);invq=pow(q,-1,L) if L>1 else 0
                low=high=0;S=0
                for rho in range(1,q):
                    pe=(-rho*invq)%e;pf=(-rho*invq)%f
                    values=[e*count_residue(c,pe,e)-f*count_residue(c,pf,f) for c in range(L)]
                    low+=min(values);high+=max(values)
                    w=rho*invq-1;S+=w%f-w%e;primitive+=len(values)
                assert S==F((q-1)*(f-e),2)
                assert low==-z['error_per_key'] and high==z['error_per_key'];params+=1
    out.update(centeredPrimitiveParameterTriples=params,independentResiduePrefixCounts=primitive)
    sources=lifted=0
    for q in range(1,17):
        for e in range(1,12):
            for f in range(1,12):
                if gcd(q,e)>1 or gcd(q,f)>1:continue
                for sign in (-1,1):
                    z=sharp_discrepancy_source(q,e,f,sign);x=z['input'];key=z['key_position']
                    assert tuple(sorted(x))==tuple(range(len(x)))
                    assert all(x[i]<x[i+q] for i in range(len(x)-q))
                    ue=state(x,e)[1][key];uf=state(x,f)[1][key]
                    assert e*ue-f*uf==sign*z['parameters']['error_per_key'];sources+=1
    for h in (2,3,5,8):
        for q,e,f in ((5,2,3),(7,3,4),(3,2,4),(2,3,5),(11,4,6)):
            for sign in (-1,1):
                z=lifted_discrepancy_source(h*q,h*e,h*f,sign);x=z['input'];key=z['key_position']
                assert all(x[i]<x[i+h*q] for i in range(len(x)-h*q))
                ue=state(x,h*e)[1][key];uf=state(x,h*f)[1][key]
                assert e*ue-f*uf==z['signed_error'];lifted+=1
    out.update(exactOrdinarySharpDiscrepancySources=sources,unequalPhysicalChainSharpLifts=lifted)
    print(json.dumps(dict(stage='primitive and sharp source checks passed',sources=sources)),flush=True)

    input_count=joint=keychecks=energychecks=switches=0
    for n in range(1,8):
        for x in permutations(range(n)):
            states={d:state(x,d) for d in range(1,n+1)}
            for a in range(1,n+1):
                if any(x[i]>x[i+a] for i in range(n-a)):continue
                input_count+=1
                for d in range(1,n+1):
                    cap=centered_transport_cap(n,a,d)
                    assert states[d][0]<=cap['energy_upper']<=anchor_transport_cap(n,a,d)['energy_upper']
                    move=anchor_transport_move_cap(n,a,d)
                    assert states[d][2]<=move['successful_moves_upper']
                    W=states[d][2]
                    assert W*(W+n)<=move['move_quadratic_budget'];energychecks+=1
                for e in range(1,n+1):
                    h=gcd(a,e);q=a//h;E=e//h
                    for f in range(1,n+1):
                        if gcd(a,f)!=h:continue
                        G=f//h;D=centered_error_parameters(q,E,G)['error_per_key']
                        assert all(abs(E*states[e][1][i]-G*states[f][1][i])<=D for i in range(n))
                        joint+=1;keychecks+=n
                        if e!=f:
                            aa,bb=F(2*E),F(G)
                            z=joint_anchor_switch_bound(n,a,e,f,aa,bb)
                            assert z['status']=='PROVED_JOINT_ANCHOR_SWITCH'
                            assert bb*states[f][0]-aa*states[e][0]<=z['switch_upper'];switches+=1
    out.update(allSmallGenuinelyHeldAnchorEntries=input_count,exhaustiveJointFrameCases=joint,
               exhaustiveKeyDiscrepancyChecks=keychecks,exhaustiveCenteredEnergyAndMovesCaps=energychecks,
               exhaustiveSignedOldNegativeAbsorption=switches)
    print(json.dumps(dict(stage='all small input checks passed',joint=joint)),flush=True)

    varied=actual=capstrict=0
    for n in (15,31,64,129,257):
        for _ in range(16):
            x=list(range(n));rng.shuffle(x);a=rng.randrange(1,n);d=rng.randrange(1,n+20)
            y=run(x,(a,))[0];E,u,I=state(y,d)
            z=centered_transport_cap(n,a,d);old=anchor_transport_cap(n,a,d)
            assert E<=z['energy_upper']<=old['energy_upper']
            capstrict+=int(z['energy_upper']<old['energy_upper'])
            move=anchor_transport_move_cap(n,a,d);assert I<=move['successful_moves_upper']
            if d<n:
                _,w,c,b,_=run(y,(d,));assert w==I and w<=move['successful_moves_upper']
                assert c<=move['successful_moves_upper']+b;actual+=1
            varied+=1
    out.update(variedNonmultipleActualAnchorInputs=varied,actualTransportedMovesHistories=actual,
               strictCenteredEnergyEnvelopeImprovements=capstrict)

    certificates=wordhist=actualswitch=0
    for n in (12,20,32,48):
        for _ in range(10):
            word=tuple(rng.randrange(2,n) for _ in range(6))+(1,)
            z=anchored_frame_word_bound(n,word,max_size=300,max_work=2000000)
            assert z['status']=='PROVED_ANCHORED_FRAME_WORD_BOUND'
            assert z['moves_upper']<=z['previous_upper'];certificates+=1
            for _ in range(4):
                x=list(range(n));rng.shuffle(x);y,w,c,b,hist=run(x,word)
                assert y==tuple(range(n)) and w<=z['moves_upper'] and c<=z['comparisons_upper']
                assert w+c+b<=z['total_upper'] and b==z['scans'];wordhist+=1
                for t in range(1,len(word)):
                    p,g=word[t-1:t+1];state_x=hist[t][1];held=closure(word[:t],n)
                    e=p;f=g
                    for a in range(1,n):
                        if not held[a]:continue
                        assert all(state_x[i]<state_x[i+a] for i in range(n-a))
                        cert=joint_anchor_switch_bound(n,a,e,f,F(1,p),F(1,g))
                        if cert['status']=='PROVED_JOINT_ANCHOR_SWITCH':
                            change=state(state_x,f)[0]/g-state(state_x,e)[0]/p
                            assert change<=cert['switch_upper'];actualswitch+=1
    out.update(fullOriginalInputFixedWordCertificates=certificates,
               independentlyReplayedFullSortingHistories=wordhist,
               genuinelyHeldSameHistoryAnchorSwitches=actualswitch)

    dilation=0
    for H in (1,2,7,13,101,2**1000):
        N=9*H+3
        z=joint_anchor_switch_bound(N,5*H,2*H,3*H,F(1,4*H),F(1,3*H))
        assert z['switch_upper']==18*N;dilation+=1
    x=(1,3,2,0,4,5);y,w,c,b,_=run(x,(5,4))
    assert y==x and w==0 and c==b==3
    assert state(x,3)[0]/3-state(x,2)[0]/4==F(1,2)
    out.update(scaleIndependentLinearSwitchBudgets=dilation,positiveActualPaidSwitchCalibration=1)

    # The unregistered division-by-gap^3 draft is demonstrably false.
    z=anchor_transport_source(600,2,9);x=z['input'];_,w,c,b,_=run(x,(9,))
    old=anchor_transport_cap(600,2,9)['energy_upper'];wrong=isqrt((8*600*old)//9**3)
    correct=anchor_transport_move_cap(600,2,9)['successful_moves_upper']
    assert w==5016 and wrong==2690 and wrong<w<=correct
    out['rejectedUnregisteredWrongDimensionCalibration']=dict(actual=w,wrongDraft=wrong,correct=correct)
    assert centered_transport_cap(1000,5,3)['energy_upper']==22846657
    assert anchor_transport_cap(1000,5,3)['energy_upper']==23342981
    out['strictFiniteCenteredEnvelopeExample']=dict(new=22846657,old=23342981)
    unknown=0
    for z in (sharp_discrepancy_source(5,2,3,max_size=2),sharp_discrepancy_source(5,2,3,max_work=1),
              lifted_discrepancy_source(10,4,6,max_size=2),
              anchored_frame_word_bound(20,(19,8,1),max_size=2),
              anchored_frame_word_bound(20,(19,8,1),max_work=1)):
        assert z['status']=='UNKNOWN' and z.get('moves_upper') is None and z.get('input') is None
        unknown+=1
    invalid=0
    for fn in (lambda:centered_error_parameters(2,2,3),lambda:centered_transport_cap(0,2,3),
               lambda:sharp_discrepancy_source(5,2,3,0),lambda:joint_anchor_switch_bound(10,5,2,3,0,F(1)),
               lambda:anchored_frame_word_bound(10,(10,1))):
        try:fn()
        except ValueError:invalid+=1
        else:raise AssertionError('invalid proof input accepted')
    assert joint_anchor_switch_bound(10,6,2,3,1,1)['status']=='NOT_APPLICABLE'
    assert joint_anchor_switch_bound(10,5,2,3,1,3)['status']=='NOT_APPLICABLE'
    out.update(unknownWithoutPartialBounds=unknown,invalidInputsRejected=invalid,notApplicablePremises=2)
    Path('scratch-root-centered-residue-joint-absorption-audit.json').write_text(json.dumps(out,indent=2),encoding='utf8')
    print(json.dumps(out),flush=True)


if __name__=='__main__':main()
