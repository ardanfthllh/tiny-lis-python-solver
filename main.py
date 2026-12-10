from bisect import*
import os
f=os.listdir('/input')[0]
d=map(int,open('/input/'+f).read().split())
n=next;o=''
for _ in range(n(d)):
 s=[]
 for _ in range(n(d)):
  x=n(d);j=bisect_left(s,x);s[j:j+1]=x,
 o+=f'{len(s)}\n'
open('/output/'+f[:-2]+'out','w').write(o)
