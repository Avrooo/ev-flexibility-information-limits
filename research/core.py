import pandas as pd,numpy as np,itertools as it,sys,zlib
from test import sets,sign
from codecs24 import score,packet
menu=list(it.combinations(range(13),4))
def mat(m):return (np.array(m)[...,None]>>np.arange(12))&1
Q=mat([sets(12,*q) for q in menu])
H=mat([(1<<d)-(1<<a) for a,b,c,d in menu])
G=mat([(1<<c)-(1<<b) for a,b,c,d in menu])
A=Q[:,4];B=Q[:,0]-A
from wire import pack,send,receive,unpack
def code(x):
 b=pack(x)
 assert np.array_equal(unpack(b,len(x)),x)
 return len(b)
def profile(S):
 b=send(S)
 assert np.array_equal(receive(b),S)
 return len(b)
def interact(S):
 F=lambda M:np.maximum(0,M@S[:,1:].T-S[:,0])
 return F(A+B)-F(A)-F(B)
def run(f):
 C=f.iloc[:,4:].values;e=f.request.values;k=f.slack.values
 S=np.c_[k,C];g=C.sum(1)-k
 floor=lambda M:np.maximum(0,M@C.T-k).sum(axis=-1)
 L=floor(Q);J=L[:,0];base=L[:,4]+floor(B)
 outer=np.maximum(base,floor(H)-np.minimum(G@C.T,e).sum(axis=-1))
 top=floor(H)-floor(G)
 v=J-outer
 assert v.min()>=0
 direct=1+min(code(J-base),code(v),code(J),packet(np.diff(v,prepend=0)))
 prefix=score(L,outer,top,J-base,menu,0)[3]
 I=interact(S);active=I.max(axis=0)>0
 assert np.array_equal(base+I.sum(1),J)
 # Upper clip each slot at service demand g, then strip singleton floors.
 D=np.minimum(C[active],g[active,None])
 h=D.sum(1)-g[active]
 T=np.c_[h,np.minimum(D,h[:,None])]
 assert np.array_equal(interact(T),I[:,active])
 full=profile(S);simple=profile(S[(g>0)&(k>0)])
 filtered=profile(S[active]);clipped=profile(T)
 gapfilter=profile(S[(g>C[:,1:-1].min(axis=1))&(k>0)])
 best=min(full,simple,direct,prefix,gapfilter)
 new=clipped
 # scaled gap count, exact tests of previous reconstruction
 err=J-np.clip(J-L@sign,outer,top)
 X=(Q[:,5]-A)@C.T;Z=B@C.T
 lim=np.minimum(np.minimum(X,Z),np.abs((A-Q[:,7])@C.T)).sum(1)
 assert (abs(L@sign)<=lim).all()
 return [full,simple,direct,prefix,gapfilter,filtered,clipped,best,new,active.sum(),sum(v>0),sum(err>0),sum(err!=0),max(abs(err))]
