import bisect,glob
f=glob.glob('/input/*')[0]
o=open('/output'+f[6:-2]+'out','w')
for s in[*open(f)][2::2]:
 t=[]
 for x in map(int,s.split()):
  i=bisect.bisect(t,x);t[i:i+1]=x+.5,
 print(len(t),file=o)