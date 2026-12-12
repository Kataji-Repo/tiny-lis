from os import listdir as L
from bisect import bisect_left as B
f=L('/input')[0]
d=[*map(int,open('/input/'+f).read().split())]
o='';d.pop(0)
while d:
 t=[]
 for x in d[1:d[0]+1]:j=B(t,x);t[j:j+1]=[x]
 o+=f'{len(t)}\n';d=d[d[0]+1:]
open('/output/'+f[:-2]+'out','w').write(o)
