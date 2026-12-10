from bisect import*
import os
f=os.listdir('/input')[0]
d=map(int,open('/input/'+f).read().split())
n=next
w=open('/output/'+f[:-2]+'out','w').write
for _ in[0]*n(d):
 s=[]
 for _ in[0]*n(d):x=n(d);s[(j:=bisect_left(s,x)):j+1]=x,
 w(f'{len(s)}\n')