import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as p
from matplotlib.patches import Rectangle
mpl.rcParams.update({'pdf.fonttype':42,'font.family':'DejaVu Sans','font.size':7.5})
fig,axes=p.subplots(1,2,figsize=(3.48,1.39))
fig.subplots_adjust(left=.01,right=.99,bottom=.015,top=.985,wspace=.12)
ink='#122b40';blue='#215579';accent='#aa470a'
for ax,name,data in zip(axes,['I','II'],[[(1,4,2),(1,4,3),(2,5,3),(3,5,1)],[(1,3,2),(1,5,3),(2,4,2),(3,4,1),(4,5,1)]]):
 ax.set(xlim=(.39,7.97),ylim=(-.1,7.6));ax.axis('off')
 def tx(x,y,s,**kw):ax.text(x,y,s,ha='center',va='center',**kw)
 tx(2.98,7.11,'Fleet '+name,weight='bold',color=ink)
 for x,t in enumerate(['1','2','3','4','5','e','min'],1):
  if x in [2,4]:ax.add_patch(Rectangle((x-.47,.99),.94,5.57,color='#ffead5',lw=0))
  tx(x if x<6 else x+.21,6.08,t,color=accent if x in [2,4] else ink,weight='bold' if x in [2,4] else 'normal')
 for j,(a,b,e) in enumerate(data):
  y=5.1-j*.92
  for x in range(1,6):
   if a<=x<=b:ax.add_patch(Rectangle((x-.41,y-.275),.82,.55,color=blue,lw=0))
  m=max(0,e-len(set(range(a,b+1))-{2,4}))
  tx(6.21,y,e,color=ink);tx(7.21,y,m,color=accent if m else ink,weight='bold' if m else 'normal')
 ax.plot([.55,7.85],[.85,.85],lw=.55,c=ink)
 tx(2.75,.31,'Total',color=ink,weight='bold');tx(6.21,.31,'9',weight='bold',color=ink);tx(7.21,.31,3-len(name),weight='bold',color=accent)
fig.savefig('slots.pdf')
fig,ax=p.subplots(figsize=(3.47,1.51));fig.subplots_adjust(0,0,1,1)
ax.set(xlim=(0,14),ylim=(-.15,8.65));ax.axis('off')
def text(x,y,s,w='normal',col=ink,fs=7.5):
 ax.text(x,y,s,va='center',ha='center',weight=w,color=col,fontsize=fs)
for xx,h in [(2.68,'Periods and gap'),(6.6,'Flat'),(9.48,'Dip'),(12.4,'Ramp')]:
 text(xx,8.07,h,'bold')
for i,(a,b) in enumerate([(2,2),(3,3),(4,4),(2,3),(3,4),(2,4)]):
 y=7.03-i*1.01
 for j in range(1,6):
  gap=a<=j<=b
  ax.add_patch(Rectangle((.09+(j-1)*1.04,y-.37),.95,.74,fc='#fce5cf' if gap else blue,lw=0))
  text(.565+(j-1)*1.04,y,j,'normal',ink if gap else 'white',6.8)
 for x,v in zip([6.6,9.48,12.4],[b-a+1,b-a+1-.1*(a<=3<=b),sum(1+.01*k for k in range(a,b+1))]):
  text(x,y,'%.2f'%v)
for y in [7.59,4.5,2.46,1.39]:ax.plot([.1,13.81],[y,y],lw=.4,color='#79909f')
for x,v in [(2.68,'Distinct sums'),(6.6,'3'),(9.48,'4'),(12.4,'6')]:text(x,.61,v,'bold',accent if x>4 else ink)
fig.savefig('times.pdf')
