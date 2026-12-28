import numpy as np,zlib
from codecs24 import vb
def pack(x):
 x=np.asarray(x,dtype='<i4')
 assert x.min()>=0
 w=int(x.max()).bit_length()
 assert w<=31
 packed=np.packbits(((x[:,None]>>np.arange(w))&1).astype(np.uint8)).tobytes()
 opts=[bytes([w])+packed]
 for i,y in enumerate([x,np.diff(x,prepend=np.int32(0))]):
  sp=bytearray();prev=-1
  for j in np.flatnonzero(y):
   v=int(y[j]);sp+=vb(int(j-prev));sp+=vb((v<<1)^(v>>31));prev=j
  raw=y.astype('<i4').tobytes()
  for j,b in enumerate([sp,raw,zlib.compress(raw,9),zlib.compress(sp,9)]):
   opts.append(bytes([32+4*i+j])+b)
 return min(opts,key=len)
def unpack(b,n):
 t=b[0];r=b[1:]
 if t<32:
  return np.unpackbits(np.frombuffer(r,dtype='u1'))[:n*t].reshape(n,t)@(1<<np.arange(t))
 if t%4>=2:r=zlib.decompress(r)
 if t%4 in (1,2):x=np.frombuffer(r,dtype='<i4')
 else:
  x=np.zeros(n,dtype=int);j=-1
  def vals():
   v=p=0
   for c in r:
    v|=(c&127)<<p;p+=7
    if c<128:yield v;v=p=0
  a=vals()
  for gap in a:
   j+=gap;v=next(a);x[j]=(v>>1)^-(v&1)
 return x.cumsum() if t>=36 else x
def send(S):
 assert len(S)<256
 if not len(S):return bytes([0])
 D=np.diff(S[:,1:],axis=1)
 opts=[bytes([len(S),i])+pack(v) for i,v in enumerate((S.T.ravel(),S.ravel(),np.c_[S[:,:2],np.abs(D)*2-(D<0)].T.ravel()))]
 return min(opts,key=len)
def receive(b):
 n=b[0]
 if not n:return np.empty((0,13),int)
 x=unpack(b[2:],13*n)
 if b[1]==1:return x.reshape(n,13)
 S=x.reshape(13,n).T.copy().astype(int)
 if b[1]==2:
  v=S[:,2:];S[:,2:]=(v>>1)^-(v&1);S[:,1:]=S[:,1:].cumsum(1)
 return S
