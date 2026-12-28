import numpy as np,itertools as it
def sets(n,a,b,c,d):
 g=c-b
 def w(l,r):return (1<<r)-(1<<l)
 return [w(a,b)|w(c,d),w(0,b)|w(c,d),w(0,a)|w(a+g,d),w(0,a)|w(a+g,c),w(a,b),w(0,b),w(a+g,d),w(a+g,c)]
sign=[1,-1,1,-1,-1,1,-1,1]
if __name__=='__main__':
 for n in range(4,13):
  mx={}
  for a,b,c,d in it.combinations(range(1,n+1),4):
   s=sets(n,a,b,c,d)
   for i,j in it.combinations(range(n+1),2):
    W=(1<<j)-(1<<i)
    for p in range(i,j):
     h=[0]*(n+1)
     for x,z in zip(s,sign):
      if not x>>p&1:h[(x&W).bit_count()]+=z
     r=0
     for k in range(j-i,0,-1):
      r+=h[k]
      mx.setdefault(r,(a,b,c,d,i,j,p,k))
  print(n,mx,flush=True)
