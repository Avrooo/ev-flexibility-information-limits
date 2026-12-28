from itertools import combinations
import numpy as np, csv
from sympy.polys.matrices import DomainMatrix
from sympy.polys.domains import ZZ
def rank(a):
 p=1000003; a=a.copy()%p; r=0
 for j in range(a.shape[1]):
  ix=np.flatnonzero(a[r:,j]);
  if not len(ix):continue
  i=r+ix[0];a[[r,i]]=a[[i,r]];a[r]=a[r]*pow(int(a[r,j]),-1,p)%p
  rows=r+1+np.flatnonzero(a[r+1:,j])
  if len(rows):a[rows]=(a[rows]-a[rows,j,None]*a[r])%p
  r+=1
 return r
def predict(P):
 n=P.shape[1]-2;ans=0
 for i,j in combinations(range(1,n+1),2):
  if i+1==j:continue
  blocks=[]
  for p in P:
   totals=np.array([sum(p[b:c]) for b,c in combinations(range(i+1,j+1),2)])
   blocks.append((totals[:,None]==np.unique(totals)).astype(int))
  ans+=rank(np.hstack(blocks))
 return ans
def check(P):
 t=P.shape[1];seq=np.arange(t)
 def mask(a,b):return ((seq>=a)&(seq<b)).astype(int)
 intervals=[mask(i,j) for i,j in combinations(range(t+1),2)]
 given=intervals+[1-mask(i,j) for i,j in combinations(range(1,t),2)]
 pairs=[mask(a,b)+mask(c,d) for a,b,c,d in combinations(range(1,t),4)]
 Y=np.stack(given+pairs);cols=[]
 for w in intervals:
  for r in np.unique(P*w,axis=0):
   caps=Y@r
   knots=np.unique(caps)
   cols.append(np.maximum(0,caps[:,None]-knots[None,:-1] if knots[0]==0 else caps[:,None]-np.r_[0,knots[:-1]]))
 X=np.hstack(cols);obs=rank(X)-rank(X[:len(given)])
 return obs
def patterns(n):
 v=np.ones(n+2,dtype=int)*10
 eye=np.eye(n+2,dtype=int)[2:n]
 yield 'flat',v[None,:]
 yield 'common',np.array([v-eye[len(eye)//2]])
 yield 'restricted',np.vstack([v,v-eye[::2]])
 yield 'all_single',np.vstack([v,v-eye])
 yield 'two_shapes',np.array([v-np.arange(n+2)%2,v-np.arange(n+2)%3])
 yield 'simultaneous',np.array([v-x-y for x,y in combinations(eye,2)])
 yield 'tiny_drift',1000000+2**np.arange(n+2)[None,:]
with open('modular.csv','w') as f:
 writer=csv.writer(f);writer.writerow(['n','family','predicted','observed'])
 for n in range(4,9):
  for label,P in patterns(n):
   pred=predict(P);o=check(P);print(n,label,pred,o,flush=True);writer.writerow([n,label,pred,o]);assert pred==o
