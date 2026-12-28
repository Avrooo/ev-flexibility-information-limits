from core import *
import zlib
def w(a,b):return (1<<b)-(1<<a)
intervals=[0]+[w(a,b) for a,b in it.combinations(range(13),2)]
pairs=[w(a,b)|w(c,d) for a,b,c,d in menu]
order=sorted(range(len(menu)), key=lambda j:(menu[j][2]-menu[j][1],menu[j][3]-menu[j][0],j))
keys=intervals+[pairs[j] for j in order]
rank={m:i for i,m in enumerate(keys)}
rules=[([],[]) for i in keys]
# L(X union Y) + L(X intersection Y) >= L(X)+L(Y)
for i,x in enumerate(keys):
 for j in range(i):
  y=keys[j];u=rank.get(x|y);v=rank.get(x&y)
  if u==None or v==None or u in (i,j):continue
  p=max(i,u,v)
  if p<79:continue
  if p==i:rules[p][1].append((u,v,j))
  else:rules[p][0].append((i,j,min(u,v)))
def transform(init,lower,upper,J=None,stream=None,cap=None):
 data=list(map(int,init));out=[];forced=0
 if stream!=None:
  body=zlib.decompress(stream[1:]) if stream[0] else stream[1:]
  bits=int.from_bytes(body,'little')
 else:bits=0
 offset=0
 for j in order:
  left,right=rules[len(data)]
  lo=max(int(lower[j]),max((data[a]+data[b]-data[c] for a,b,c in left),default=0))
  hi=min(int(upper[j]),min((data[a]+data[b]-data[c] for a,b,c in right),default=int(upper[j])))
  assert hi>=lo
  if cap is not None:
   width=min(cap,(hi-lo).bit_length())
   if stream is None:
    z=int(J[j]);delta=z-lo
    assert 0<=delta<(1<<width)
    bits|=delta<<offset
   else:z=lo+((bits>>offset)&((1<<width)-1))
   offset+=width
  elif hi==lo:z=lo;forced+=1
  else:
   width=(hi-lo-2).bit_length() if hi-lo>1 else 0
   if stream==None:
    z=int(J[j]);assert lo<=z<=hi
    if z==lo:offset+=1
    elif z==hi:bits|=3<<offset;offset+=2
    else:bits|=(1+((z-lo-1)<<2))<<offset;offset+=2+width
   else:
    if not ((bits>>offset)&1):z=lo;offset+=1
    elif (bits>>offset)&2:z=hi;offset+=2
    else:z=lo+1+((bits>>(offset+2))&((1<<width)-1));offset+=2+width
  data.append(z)
 if stream!=None:return np.array([data[rank[x]] for x in pairs])
 raw=bits.to_bytes((offset+7)//8,'little')
 return min([b'\0'+raw,b'\1'+zlib.compress(raw,9)],key=len),forced
def bench(f):
 C=f.iloc[:,4:].values;e=f.request.values;k=f.slack.values
 floor=lambda M:np.maximum(0,M@C.T-k).sum(axis=-1)
 init=floor(mat(intervals));J=floor(A+B);base=floor(A)+floor(B)
 lo=np.maximum(base,floor(H)-np.minimum(G@C.T,e).sum(axis=-1))
 hi=floor(H)-floor(G)
 msg,num=transform(init,lo,hi,J)
 assert np.array_equal(transform(init,lo,hi,stream=msg),J)
 # matched independent bounds with no reuse of previous answers
 global rules
 old=rules;rules=[([],[])]*len(old)
 naive,_=transform(init,lo,hi,J);rules=old
 vals=run(f)
 mixed=J-floor(Q[:,0]-mat([1<<a for a,b,c,d in menu]))-floor(Q[:,0]-mat([1<<(d-1) for a,b,c,d in menu]))+floor(Q[:,0]-mat([(1<<a)+(1<<(d-1)) for a,b,c,d in menu]))
 assert mixed.min()>=0
 diff=code(mixed)
 # Mixed difference is one of the lower-bound slacks. Its maximum width is sufficient.
 cap=int(mixed.max()).bit_length()
 compact,_=transform(init,lo,hi,J,cap=cap)
 # First octet identifies both representation and zlib flag.
 wide=bytes([42+2*cap+compact[0]])+compact[1:]
 alt=bytes([40+msg[0]])+msg[1:]
 winner=min([pack(mixed),wide,alt],key=len)
 tag=winner[0]
 if tag>=40:
  back=transform(init,lo,hi,stream=bytes([tag%2])+winner[1:],cap=None if tag<42 else (tag-42)//2)
 else:
  mixed=unpack(winner,len(menu))
  known=dict(zip(intervals,init))
  for j in order:
   x=pairs[j];a,b,c,d=menu[j];l=1<<a;r=1<<(d-1)
   known[x]=known[x-l]+known[x-r]-known[x-l-r]+mixed[j]
  back=np.array([known[x] for x in pairs])
 assert np.array_equal(back,J)
 return [vals[0],vals[2],vals[3],vals[6],len(naive),diff,min(diff,len(naive),vals[2],vals[3]),len(msg),num,len(wide),len(winner)]
