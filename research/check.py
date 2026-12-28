import itertools,pandas as pd
fleets=[[(1,4,2),(1,4,3),(2,5,3),(3,5,1)],[(1,3,2),(1,5,3),(2,4,2),(3,4,1),(4,5,1)]]
def L(f,S):return sum(max(0,e-len(set(range(a,b+1))-S)) for a,b,e in f)
for i,j in itertools.combinations(range(1,7),2):
 S=set(range(i,j))
 for t in [S,set(range(1,6))-S]:assert L(fleets[0],t)==L(fleets[1],t)
assert [L(f,{2,4}) for f in fleets]==[2,1]
r=pd.read_csv('fresh27.csv')
for n,d in r.groupby('size'):
 print(n,len(d),round(d.baseline.mean(),1),round(d.new.mean(),1),round(100*(1-d.new.sum()/d.baseline.sum()),2))
assert len(r)*715==70070
