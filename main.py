from bisect import*
import os
i='/input/'
a=os.listdir(i)[0]
t=map(int,open(i+a).read().split())
n=next
f=open(f'/output/{a[:-2]}out','w')
for _ in[0]*n(t):
 s=[]
 for _ in[0]*n(t):x=n(t);s[(j:=bisect(s,x-1)):j+1]=x,
 print(len(s),file=f)