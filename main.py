from bisect import*
from glob import*
b=glob('/input/*')[0]
a=map(int,open(b).read().split())
next(a)
f=open('/output/'+b[7:-2]+'out','w').write
for n in a:
 d=[]
 for o in map(next,[a]*n):s=bisect_left(d,o);d[s:s+1]=o,
 f(f'{len(d)}\n')