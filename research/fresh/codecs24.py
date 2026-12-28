import numpy as np,zlib
def vb(n):
 b=bytearray()
 while n>=128:b.append((n&127)|128);n>>=7
 b.append(n);return b
def packet(x):
 x=np.asarray(x).astype('<i4');idx=np.flatnonzero(x);sp=bytearray();prev=-1
 for i in idx:
  v=int(x[i]);sp+=vb(int(i-prev));sp+=vb((v<<1)^(v>>31));prev=i
 dense=x.tobytes()
 return 1+min(len(sp),len(dense),len(zlib.compress(dense,9)),len(zlib.compress(sp,9)))
def score(L,outer,top,allowed,menu,model):
 anchor=np.array([a==0 for a,b,c,d in menu])
 z=L[:,0];outergap=z-outer
 # Construct prediction using ONLY prefix interactions and known interval floors
 P={m:o for m,o in zip(menu,allowed) if m[0]==0}
 def predict(a,b,c,d):
  if not a:return P[0,b,c,d]
  k=a+c-b
  return P[0,b,c,d]-P[0,a,k,d]+P[0,a,k,c]
 est=z-allowed+np.array([predict(*m) for m in menu])
 err=z-np.clip(est,outer,top)
 assert not err[anchor].any()
 # one mode byte per packet, u16 length for first stream, second length inferred
 return [packet(allowed),packet(outergap),packet(np.diff(outergap,prepend=0)),2+packet(outergap[anchor])+packet(err[~anchor]),model]
