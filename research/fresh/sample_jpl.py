import json,urllib.request as u,random
q='https://api.github.com/repos/tongxin-li/ACN-Data-Static/git/trees/a205ccaa987d565d0f0ebf67c1b5829a6b1155c6'
b=json.load(u.urlopen(q+'?recursive=1',timeout=55))
a=[x for x in b['tree'] if x['path'].endswith('.csv.gz') and x['size']>30000 and any(t in x['path'] for t in ['-2019-','-2020-'])]
print(len(a),b['truncated'],a[:1],flush=True)
for x in a:x['path']='time series data/jpl/'+x['path']
random.Random(2601).shuffle(a);json.dump(a[390:990],open('manifest.json','w'))
