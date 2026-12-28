from old import *
from collections import defaultdict
# A reference integer ANS implementation with an arbitrary precision state.
def symbols(rows,mode,stream=None):
 tables=defaultdict(lambda:[1]*34); stack=[]
 if stream is not None:state=int.from_bytes(stream,'little')
 for lo,hi,truth,pred,group in rows:
  w=hi-lo
  if w==0:yield lo;continue
  ctx=group if mode==1 else (min(3,w.bit_length()//5) if mode==2 else 0)
  tab=tables[ctx]
  if stream is None:
   x=truth-lo;assert 0<=x<=w
   if mode==3:
    v=truth-pred;x=2*abs(v)-(v<0)
   b=x.bit_length() if mode==3 or x!=w else 33
   l=max(b-1,0) if b<33 else 0
   stack.append((sum(tab),sum(tab[:b]),tab[b],l,x% (1<<l)))
   value=truth
  else:
   q,t=divmod(state,sum(tab));b=0
   while t>=tab[b]:t-=tab[b];b+=1
   state=q*tab[b]+t
   if b==33:x=w
   elif b==0:x=0
   else:
    state,r=divmod(state,1<<(b-1));x=(1<<(b-1))+r
   value=pred+(x//2 if not x%2 else -(x+1)//2) if mode==3 else lo+x
   assert lo<=value<=hi
  tab[b]+=4
  yield value
 if stream is None:
  state=1<<24
  for m,c,f,l,r in reversed(stack):
   q,t=divmod((state<<l)+r,f);state=q*m+c+t
  yield state.to_bytes((state.bit_length()+7)//8,'little')
 else:assert state==1<<24
def walk(init,lower,upper,kind,J,buffer):
 data=list(map(int,init));prev={}
 for j in order:
  a,b,c,d=menu[j];x=pairs[j];l=1<<a;r=1<<(d-1)
  origin=data[rank[x-l]]+data[rank[x-r]]-data[rank[x-l-r]]
  if kind==0:lo,hi=origin,origin+2**30
  elif kind==1:lo,hi=int(lower[j]),int(upper[j])
  else:
   left,right=rules[len(data)]
   lo=max(int(lower[j]),max((data[i]+data[k]-data[t] for i,k,t in left),default=0))
   hi=min(int(upper[j]),min((data[i]+data[k]-data[t] for i,k,t in right),default=int(upper[j])))
  key=(a,d,c-b)
  pred=min(hi,max(lo,origin+prev.get(key,0)))
  yield lo,hi,int(J[j]) if J is not None else None,pred,int(key in prev)
  data.append(buffer[-1]);prev[key]=buffer[-1]-origin
def test(init,lo,hi,J):
 sizes=[];wins=[]
 for kind in range(3):
  buf=[];src=walk(init,lo,hi,kind,J,buf)
  rows=[]
  for item in src:rows.append(item);buf.append(item[2])
  candidates=[bytes([100+kind*4+m])+list(symbols(rows,m))[-1] for m in range(4)]
  winner=min(candidates,key=len);sizes.append(len(winner));wins.append(winner[0]%4)
  buf=[];gen=walk(init,lo,hi,(winner[0]-100)//4,None,buf)
  for v in symbols(gen,winner[0]%4,winner[1:]):buf.append(v)
  assert np.array_equal(buf,J[order])
 return sizes,wins
def run27(f):
 C=f.iloc[:,4:].values;e=f.request.values;k=f.slack.values
 floor=lambda M:np.maximum(0,M@C.T-k).sum(axis=-1)
 init=floor(mat(intervals));J=floor(A+B)
 lo=np.maximum(floor(A)+floor(B),floor(H)-np.minimum(G@C.T,e).sum(axis=-1))
 hi=floor(H)-floor(G)
 sizes,wins=test(init,lo,hi,J)
 old=bench(f)
 return [old[3],old[6],old[-1],old[8],*sizes,*wins,min(old[6],*sizes[:2]),min(old[-1],sizes[-1])]
out=[]
for name in sys.argv[1:]:
 df=pd.read_csv(name+'.csv').query('mode=="15min"')
 for size in [5,20,50,100,200]:
  if len(df)<size:continue
  rng=np.random.default_rng(2602+size)
  for i,ix in enumerate(np.split(rng.permutation(len(df))[:len(df)//size*size],len(df)//size)):
   out.append([name,size,i,*run27(df.iloc[ix])])
  print(name,size,flush=True)
d=pd.DataFrame(out,columns='site size group clipped oldbase oldcodec forced mixedANS staticANS conditionalANS modeM modeS modeC baseline new'.split())
d.to_csv(sys.argv[1]+'27.csv',index=False)
print(d.groupby(['site','size']).mean().round(1).to_string())
