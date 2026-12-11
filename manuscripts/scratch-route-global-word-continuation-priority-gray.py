"""Global eligibility-aware reflected-Gray priority; no cost theorem."""
def revgray_key(g,bits):
 x=g^(g>>1);r=0
 for _ in range(bits):r=2*r+(x&1);x>>=1
 return r

def build(q,exponent=1.35,reverse=False):
 w=[r*(q+1)for r in range(q)];c=q*(q-1);bits=c.bit_length();word=[];trace=[]
 priority=sorted(range(q,c),key=lambda g:revgray_key(g,bits),reverse=reverse)
 while c>q**exponent:
  g=next(g for g in priority if g<c and g<w[g%q] and 2*g>=w[2*g%q] and 3*g>=w[3*g%q])
  before=c;w=[min(w[r],g+w[(r-g)%q])for r in range(q)];c=max(w)-q+1
  word.append(g);trace.append((g,before,c))
 return dict(q=q,word=tuple(word),conductor=c,trace=tuple(trace))

if __name__=='__main__':
 for q in(8,16,32,64,128,256,512):
  for reverse in(False,True):
   d=build(q,reverse=reverse);print(dict(q=q,reverse=reverse,passes=len(d['word']),conductor=d['conductor'],word=d['word']if q<=32 else None),flush=True)
