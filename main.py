import os
from math import gcd
P=[2,3,5,7,11,13,17,19,23,29,31,37]
def t(n):
 for p in P:
  if n%p==0:return n==p
 d=n-1;s=(d&-d).bit_length()-1;d>>=s
 for a in P:
  x=pow(a,d,n)
  if x in(1,n-1):continue
  for _ in range(s-1):
   x=x*x%n
   if x==n-1:break
  else:return False
 return True
def r(n):
 c=1
 while True:
  y=2;v=1;g=1
  while g==1:
   x=y;q=1
   for _ in range(v):y=(y*y+c)%n
   k=0
   while k<v and g==1:
    z=y
    for _ in range(min(128,v-k)):
     y=(y*y+c)%n;q=q*(x-y)%n
    g=gcd(q,n);k+=128
   v*=2
  if g==n:
   g=1
   for _ in range(128):
    z=(z*z+c)%n;g=gcd(x-z,n)
    if g>1:break
  if 1<g<n:return g
  c+=1
def s(n):
 L=[];st=[n]
 while st:
  m=st.pop()
  if m==1:continue
  if t(m):L+=m,
  else:
   d=r(m);st+=d,m//d
 o=1
 for p in set(L):o*=(p**(L.count(p)+1)-1)//(p-1)
 return o
fn=os.listdir('/input')[0]
a=[*map(int,open('/input/'+fn).read().split())]
open('/output/'+fn[:-3]+'.out','w').write('\n'.join(str(s(x)) for x in a[1:]))
