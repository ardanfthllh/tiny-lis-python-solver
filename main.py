from bisect import*
import os
a=os.listdir('/input')[0]
t=map(int,open('/input/'+a).read().split())
n=next
w=open(f'/output/{a[:-2]}out','w').write
for _ in[0]*n(t):
 s=[]
 for _ in[0]*n(t):x=n(t);s[(j:=bisect_left(s,x)):j+1]=x,
 w(f'{len(s)}\n')
