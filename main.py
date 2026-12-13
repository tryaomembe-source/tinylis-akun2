import bisect,glob
f=glob.glob('/input/*')[0]
h=open('/output'+f[6:-2]+'out','w')
for s in[*open(f)][2::2]:
 d=[]
 for x in map(int,s.split()):
  p=bisect.bisect(d,x);d[p:p+1]=x+.5,
 print(len(d),file=h)