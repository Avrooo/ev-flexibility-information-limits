import urllib.request as req, json,base64,gzip,concurrent.futures,os,sys,hashlib
from pathlib import Path
root='https://github.com/tongxin-li/ACN-Data-Static'
a=json.load(open('manifest.json'))
os.makedirs('acn',exist_ok=True)
def get(i):
 p=Path('acn/'+i['sha']+'.gz')
 if p.exists():return
 for url in ['https://raw.githubusercontent.com/tongxin-li/ACN-Data-Static/main/'+i['path'],i['url'],'https://cdn.jsdelivr.net/gh/tongxin-li/ACN-Data-Static@main/'+i['path']]:
  try:
   r=req.urlopen(url.replace(" ","%20"),timeout=7)
   b=base64.b64decode(json.load(r)['content']) if 'api.github' in url else r.read()
   assert hashlib.sha1(('blob %s'%len(b)).encode()+b'\0'+b).hexdigest()==i['sha']
   gzip.decompress(b)
   p.write_bytes(b);print('ok',i['path'],flush=True);return
  except Exception as e:print(str(e)[:35],getattr(locals().get('r'),'status_code',''),flush=True)
with concurrent.futures.ThreadPoolExecutor(16) as ex:list(ex.map(get,a))
