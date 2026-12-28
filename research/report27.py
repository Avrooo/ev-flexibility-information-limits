import pandas as pd
from pathlib import Path
x=pd.read_csv('fresh.csv').query('mode=="15min"')
assert x.sha.is_unique
for site in ['caltech','unseen','jpl']:
 assert not set(x.sha)&set(pd.read_csv(site+'.csv').sha)
print('Eligible sessions',len(x))
for fname in ('unseen27.csv','fresh27.csv'):
 d=pd.read_csv(fname)
 for key,v in d.groupby(['site','size']):
  print(*key,len(v),*(round(v[t].mean(),2) for t in ['forced','oldbase','oldcodec','baseline','new','clipped']),round(100*(1-v.new.sum()/v.baseline.sum()),2),sum(v.new<v.baseline),sum(v.new>v.baseline))
