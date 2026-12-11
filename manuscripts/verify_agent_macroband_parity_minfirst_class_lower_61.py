"""Actual audits of the schedule class and a reflected-order finite counter."""

from itertools import permutations
from verify_agent_macroband_bitreversal_closed_lower_61 import profile


def schedule_class(H):
    if H == 1:
        yield [0]
        return
    for smaller in schedule_class(H//2):
        for rest in permutations(range(3,H,2)):
            yield [2*d for d in smaller]+[1]+list(rest)


def execute(initial,order):
    values=list(initial);H=len(values)//2;swaps=0
    for d in order:
        for i in range(H-d):
            j=H+i+d
            if values[i]>values[j]:
                values[i],values[j]=values[j],values[i];swaps+=1
    return swaps,values


def main():
    cases=0
    for H in (1,2,4,8):
        P=profile(H);initial=[2*p+1 for p in P]+[2*p for p in P]
        for order in schedule_class(H):
            count,output=execute(initial,order)
            assert count==H+(H//2)*(H.bit_length()-1)
            assert output==P+[H+p for p in P]
            cases+=1
    reflected=[0,4,6,2,3,7,5,1]
    initial=[15,4,14,7,12,8,10,1,13,3,11,2,6,5,9,0]
    count,output=execute(initial,reflected)
    assert count==21>2*8-1
    print(f'PASS: all {cases} class orders through H=8; same-input exact cost')
    print('Reflected H=8 actual swaps:',count,'output:',output)
    print('Analytic class lower only; unrestricted order lower remains open.')


if __name__=='__main__':
    main()
