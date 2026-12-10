from bisect import*
import os
f=os.listdir('/input')[0]
t,*v=map(int,open('/input/'+f).read().split())
p=0;r=[]
for _ in range(t):
 n=v[p];p+=1;d=[]
 for x in v[p:p+n]:i=bisect_left(d,x);d[i:i+1]=[x]
 p+=n;r+=[len(d)]
print(*r,sep='\n',file=open('/output/'+f[:-2]+'out','w'))
