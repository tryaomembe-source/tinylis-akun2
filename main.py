import bisect,os
f=os.listdir('/input')[0]
d=map(int,open('/input/'+f).read().split())
for _ in[0]*next(d):
 t=[]
 for x in[next(d)for _ in[0]*next(d)]:
  i=bisect.bisect_left(t,x);t[i:i+1]=x,
 print(len(t),file=open('/output/'+f[:-3]+'.out','a'))