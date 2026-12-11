# A concrete diamond component, to avoid an unjustified tree identification.
q=16;g=122;S=(q,q+1);A={0,16,17,33};N=g+34
low={a+g for a in A}
B=set(low)
while True:
 C=B|{x-h for x in B for h in S if x>=h}
 if C==B:break
 B=C
held=lambda C,h:all(i in C or i+h not in C for i in range(max(0,N-h)))
assert all(held(B,h)for h in S+(2*g,3*g)) and not(B&A)
M={i for i in range(N-g)if i not in B and i+g in B}
print(dict(q=q,g=g,N=N,active_sources=sorted(M),diamond=sorted(A),diamond_is_whole=M==A))
