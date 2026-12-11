"""Fresh exact quotient-genus probe for shared interval acquisition.
No old script imports or numerical input fee claims.
"""
from math import ceil,log2
from random import Random

def close(bits,g,N):
 shift=g
 while shift<N:
  bits |= bits<<shift
  bits &= (1<<N)-1
  shift*=2
 return bits

def genus(bits,g,N):
 return sum(not(bits>>(k*g)&1) for k in range(1,(N-1)//g+1))

def solve(N,k,rng):
 bits=1;word=[];cost=0
 while not(bits>>1&1):
  C=bits.bit_length() # calculate actual finite conductor tail next
  holes=[i for i in range(1,N) if not(bits>>i&1)]
  C=max(holes)+1 if holes else 0
  # Near-full arity attempts, selected by cost per genuine new point.
  best=None
  for g in range(max(1,C//max(k,2)),min(N,C//2+2)):
   fee=genus(bits,g,N)
   if not fee:continue
   new=close(bits,g,N);gain=(new^bits).bit_count()
   key=(fee/gain,fee,-gain,g)
   if best is None or key<best[0]:best=(key,g,new,fee)
  if best is None:raise AssertionError((N,C))
  _,g,bits,fee=best;word.append(g);cost+=fee
 return cost,word
if __name__=='__main__':
 for J in range(5,12):
  N=2**J
  for k in (4,8,16,32):
   cost,word=solve(N,k,Random(1))
   print(dict(J=J,k=k,cost=cost,ratio=cost/J**2,passes=len(word),word=word if J<8 else None),flush=True)
