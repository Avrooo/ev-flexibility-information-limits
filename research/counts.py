from math import comb
from itertools import combinations
import csv
def count(n,P):
 total=0
 for a,b in combinations(range(n),2):
  m=b-a-1
  hit=[j in P for j in range(a+1,b)]
  for g in range(1,m+1):
   total+=1+sum(hit)-sum(all(hit[i::g]) for i in range(g))
 return total
with open('counts.csv','w') as f:
 w=csv.writer(f);w.writerow(['slots','flat','one_center','alternating','all','shared_ramp'])
 for n in [4,5,6,7,8,12,24,48,96]:
  vals=[count(n,P) for P in [set(),{n//2},set(range(1,n-1,2)),set(range(n))]]
  assert vals[0]==comb(n,3) and vals[-1]==comb(n+1,4)
  print(n,vals,flush=True);w.writerow([n,*vals,comb(n+1,4)])
