"""RB seed+four fixed-role banks with minimum-first Gray priorities.

Only the offline priority changes; inputs never select requests. Direct
arithmetic assertions pay actual parents and the RB narrow cluster.
"""
from scratch_joint_history_oct19b_single_cluster_sweep import gray,apery


def compile_word(q,b=1,priority='minfirst',period=2,independent=False):
    R=b*q+1
    w=[r*R for r in range(q)]
    word=[]
    groups=[]
    coins=[q,R]

    def add(g):
        nonlocal w
        if g>=w[g%q]:
            return False
        assert 2*g>=w[2*g%q] and 3*g>=w[3*g%q]
        word.append(g)
        coins.append(g)
        w=[min(w[r],g+w[(r-g)%q]) for r in range(q)]
        if independent:
            assert w==apery(q,coins)
        return True

    def least(r):
        lo=max((w[2*r%q]+1)//2,(w[3*r%q]+2)//3,r)
        return r+q*max(0,(lo-r+q-1)//q)

    def node(d,scale):
        if d==1:
            return
        node(d//2,2*scale)
        z=pow(3,-1,d)
        g=least(scale*z)
        before=len(word)
        add(g)
        groups.append((scale,d,'seed',tuple(word[before:])))
        if d<8:
            if d==4:
                before=len(word)
                add(least(scale))
                groups.append((scale,d,'small',tuple(word[before:])))
            return
        for c in (7,5,1,3):
            # ceil(R/3+A*d), for the normalized RB class lower bound.
            A=4 if c in (7,5) else 5
            low=(R+2)//3+A*d
            pending=[]
            for r in gray(d):
                if r%8!=c or r==z:
                    continue
                h=r+d*max(0,(low-r+d-1)//d)
                g=scale*h
                assert 2*g>=w[2*g%q] and 3*g>=w[3*g%q]
                pending.append(g)
            if priority=='ascending':
                pending.sort()
            elif priority in ('bitreverse','shellgray','shellbitreverse'):
                pending.sort()
                # Complete class support is a dyadic arithmetic interval.
                # Missing the already-performed seed does not matter for
                # its local first-minimum property: that order is held.
                if pending:
                    base=min(pending)
                    size=d//8
                    def revindex(g):
                        a=(g-base)//(8*scale)
                        v=0
                        for _ in range(size.bit_length()-1):
                            v=2*v+(a&1)
                            a>>=1
                        return v
                    if priority=='bitreverse':
                        pending.sort(key=revindex)
                    else:
                        def shellkey(g):
                            a=(g-base)//(8*scale)
                            if a==0:
                                return (-1,0)
                            k=a.bit_length()-1
                            u=a-(1<<k)
                            # Invert bit-reversed reflected Gray on
                            # exactly k bits to get its request index.
                            rev=0
                            for _ in range(k):
                                rev=2*rev+(u&1)
                                u>>=1
                            if priority=='shellgray':
                                index=0
                                while rev:
                                    index^=rev
                                    rev>>=1
                            else:
                                index=rev
                            return (k,index)
                        pending.sort(key=shellkey)
            elif priority=='minfirst':
                if pending:
                    h=min(pending)
                    pending=[h]+[g for g in pending if g!=h]
            elif priority=='periodfirst':
                assert period>=1
                first={}
                for g in pending:
                    a=(g//scale)%period
                    first[a]=min(first.get(a,g),g)
                prefix=sorted(first.values())
                used=set(prefix)
                pending=prefix+[g for g in pending if g not in used]
            elif priority!='gray':
                raise ValueError(priority)
            before=len(word)
            for g in pending:
                assert scale*R<=3*g<=scale*R+18*q
                add(g)
            groups.append((scale,d,c,tuple(word[before:])))

    node(q,1)
    assert max(w)-q+1<=12*R
    return word,w,groups


if __name__=='__main__':
    for j in range(1,8):
        for b in (1,3,16,257):
            q=2**j
            for priority in ('gray','minfirst','ascending','periodfirst'):
                w,a,g=compile_word(q,b,priority,period=8,independent=True)
                print(q,b,priority,len(w),max(a)-q+1,flush=True)
