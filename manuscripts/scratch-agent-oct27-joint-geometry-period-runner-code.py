"""Actual periodic complete insertion using exact affine-runner length formula."""
from math import gcd

def complete(v,g):
 q=len(v);e=gcd(q,g);L=q//e;T=L*g;out=[None]*q;W=0
 for r in range(e):
  z=[v[(r+t*g)%q]+q*((r+t*g)//q) for t in range(L)];u=[x//T for x in z];mods=[x%T for x in z];rank={x:j for j,x in enumerate(sorted(mods))};S=sum(u);trees={};counts={}
  def update(tree,at):
   at+=1
   while at<=L:tree[at]+=1;at+=at&-at
  def prefix(tree,at):
   ans=0;at+=1
   while at:ans+=tree[at];at-=at&-at
   return ans
  for t in range(L):
   level=u[t];at=rank[mods[t]]
   subtotal=sum(c*abs(level-old) for old,c in counts.items())
   for old,tree in trees.items():
    above=counts[old]-prefix(tree,at)
    subtotal+=(-above if old<level else above)
   W+=subtotal
   if level not in trees:trees[level]=[0]*(L+1);counts[level]=0
   update(trees[level],at);counts[level]+=1
   dest=r+g*(L*level+at-S);assert out[dest%q] is None;out[dest%q]=z[t]-q*(dest//q)
 return tuple(x-out[0] for x in out),W
