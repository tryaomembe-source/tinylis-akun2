from bisect import*
from glob import glob
b=glob('/input/*.in')[0]
a=list(map(int,open(b).read().split()));i=1;j=[]
for _ in[0]*a[0]:
 t=[];n=a[i];i+=1
 for v in a[i:i+n]:
  p=bisect_left(t,v)
  try:t[p]=v
  except:t+=v,
 i+=n;j+=len(t),
open('/output/'+b[7:-3]+'.out','w').write('\n'.join(map(str,j)))
