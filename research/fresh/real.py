import numpy as np,pandas as pd,json,hashlib,itertools as it
from pathlib import Path
from test import sets,sign
from codecs24 import score
menu=list(it.combinations(range(13),4))
def mat(m):return (np.array(m)[...,None]>>np.arange(12))&1
arr=mat([sets(12,*q) for q in menu])
H=mat([(1<<d)-(1<<a) for a,b,c,d in menu])
G=mat([(1<<c)-(1<<b) for a,b,c,d in menu])
rows=[];result=[];profiles=[]
files=json.load(open('used.json'))
for rec in files:
 p=Path('acn/'+rec['sha']+'.gz');blob=p.read_bytes()
 assert hashlib.sha1(('blob %s'%len(blob)).encode()+b'\0'+blob).hexdigest()==rec['sha']
 x=pd.read_csv(p); t=pd.to_datetime(x.iloc[:,0],utc=True,format='mixed')
 t=(t-t.iloc[0]).dt.total_seconds().values
 v=x['Voltage (V)'].values[:-1];a=x['Actual Pilot (A)'].values[:-1]
 if len(t)<2 or not np.isfinite(x['Energy Delivered (kWh)'].max()):continue
 e=round(1000*x['Energy Delivered (kWh)'].max())
 if not np.isfinite(a).all() or not np.isfinite(v).all() or min(a)<0 or min(v)<0 or min(np.diff(t))<0 or max(np.diff(t))>60 or e<=0:continue
 cum=np.r_[0,np.cumsum(v*a*np.diff(t)/3600)]
 if cum[-1]<e:continue
 rows.append([rec['sha'],len(t),t[-1],len(np.unique(a)),e,cum[-1]])
 for tag,grid in [('relative',np.linspace(0,t[-1],15)),('15min',np.arange(15)*900)]:
  if t[-1]<grid[-1]:continue
  C=np.diff(np.rint(np.interp(grid,t,cum)).astype(int))[1:-1]
  slack=round(cum[-1])-e
  profiles.append([rec["sha"],tag,e,slack,*C])
  floor=lambda M:np.maximum(0,M@C-slack)
  L=floor(arr); y=L[:,0]-L@sign
  B=arr[:,0]-arr[:,4]
  allowed=L[:,0]-L[:,4]-floor(B)
  outer=np.maximum(L[:,0]-allowed,floor(H)-np.minimum(G@C,e))
  top=floor(H)-floor(G)
  err=L[:,0]-np.clip(y,outer,top)
  bound=np.abs(arr[:,4]-arr[:,7])@(C.max()-C)
  assert (abs(L@sign)<=bound).all() and (err[0:220]==0).all()
  result.append([rec['sha'],tag,sum(y!=L[:,0]),sum(y<L[:,0]),sum(err!=0),sum(err>0),max(abs(err)),*score(L,outer,top,allowed,menu,0)[:-1]])
pd.DataFrame(rows,columns='sha samples seconds pilot_levels requestWh budgetWh'.split()).to_csv('included.csv',index=False)
d=pd.DataFrame(result,columns='sha mode raw under corrections unsafe peakWh interaction direct delta prefix'.split())
d.to_csv('measured.csv',index=False)
print(len(files),len(rows));print(d.groupby('mode')[['raw','under','corrections','unsafe']].sum());print(d.groupby('mode').peakWh.agg(['size','max',lambda a:sum(a>0)]))
print(d.groupby('mode')[['interaction','direct','delta','prefix']].mean())
pd.DataFrame(profiles,columns=['sha','mode','request','slack']+list(range(12))).to_csv('profiles.csv',index=False)
