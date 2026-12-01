import json,os,urllib.request as r
U=os.getenv('MAKEFUN_ENV_URL')or exit(1)
S=[-1]*128;J=[-1]*128;M=[];K=[]
for q in range(32):
 a=q>>2;f=(q&3)*2+(a&1)
 M.append((0,0,2,4,7,11,16,0)[a]+(3 if 2<=a<=5 and 2<=f<=5 else 0)-(f in(0,7))+(8 if a==0 and f in(2,6) else 4 if a==0 and f==4 else 0))
 K.append(3*(min(f,7-f)+min(a,7-a))-6)
 for d in range(4):
  x=a+(1 if d<2 else -1);y=f+(-1 if d%2==0 else 1)
  if 0<=x<8 and 0<=y<8:S[q*4+d]=x*4+(y>>1)
  x+=1 if d<2 else -1;y+=-1 if d%2==0 else 1
  if 0<=x<8 and 0<=y<8:J[q*4+d]=x*4+(y>>1)
C=(0xF0000000,15)
def D(a,q,g,f,l,o,t,p,c,m):
 y=0
 for d in range(f,l+1):
  v=J[q*4+d]
  if v<0 or(o>>v)&1:continue
  n=S[q*4+d]
  if not(t>>n)&1:continue
  y=1;e=p|(1<<n)
  if not g and(c>>v)&1:m.append(a|(v<<5)|(e<<10))
  else:D(a,v,g,f,l,o&~(1<<n),t&~(1<<n),e,c,m)
 if not y and p:m.append(a|(q<<5)|(p<<10))
def I(u,k,s):
 x=u
 while x:
  l=x&-x;q=l.bit_length()-1;x^=l;g=(k>>q)&1;yield q,g,(0,3)if g else((0,1)if s==0 else(2,3))
def G(b,w,k,s):
 u=b if s==0 else w;t=w if s==0 else b;o=b|w;c=C[s];m=[]
 for q,g,(f,h) in I(u,k,s):D(q,q,g,f,h,o^(1<<q),t,0,c,m)
 if m:return list(dict.fromkeys(m))
 for q,g,(f,h) in I(u,k,s):
  for d in range(f,h+1):
   v=S[q*4+d]
   if v>=0 and not(o>>v)&1:m.append(q|(v<<5))
 return m
def A(b,w,k,s,v):
 f=v&31;t=v>>5&31;c=v>>10;x=1<<f;y=1<<t
 B,W=((b^x)|y,w&~c)if s==0 else(b&~c,(w^x)|y)
 K2=k&~c
 if(k>>f)&1:K2=(K2^x)|y
 elif(C[s]>>t)&1:K2|=y
 return B,W,K2
def V(b,w,k,s):
 a=p=0
 for m,z in((b,1),(w,-1)):
  while m:
   l=m&-m;q=l.bit_length()-1;m^=l;e=q if z>0 else 31-q
   if(k>>q)&1:a+=130*z;p+=K[e]*z
   else:a+=100*z;p+=M[e]*z
 z=(b|w).bit_count();t=a+p+int(a*(24-z)/96)
 return t if s==0 else -t
N=0;L=0;X=0;T={};H=[[-1,-1]for _ in range(128)];Y=[0]*2048;E=-100001
def P(u,p):return u-p if u>99871 else u+p if u<-99871 else u
def F(b,w,k,s,d,a,e,p,q,g):
 global N,X
 N+=1
 if L and N>=L:X=1;return 0
 if q>=40:return 0
 v=G(b,w,k,s)
 if not v:return -100000+p
 if g>=400:return 0
 z=v[0]>>10!=0
 if p>=128 or(d<=0 and not z):return V(b,w,k,s)
 if d<0:d=0
 l=400-g;y=b|(w<<32)|(k<<64)|(s<<96)|(q<<97)|(l*(l<=128)<<104);t=T.get(y);o=-1
 if t:
  u,n,f,o=t
  if n>=d:
   u=P(u,p)
   if f==1 or(f==2 and u>=e)or(f==3 and u<=a):return u
 c=[];k0,k1=H[p];h=s<<10
 for mv in v:
  cc=mv>>10;t2=(mv>>5)&31
  if mv==o:z2=1<<30
  elif cc:z2=(1<<29)+cc.bit_count()*40+(cc&k).bit_count()*10+(5 if(C[s]>>t2)&1 else 0)
  elif(C[s]>>t2)&1:z2=1<<28
  elif mv==k0:z2=1<<27
  elif mv==k1:z2=(1<<27)-1
  else:z2=Y[h+(mv&1023)]
  c.append((-z2,mv))
 c.sort();a0=a;B2=E;B3=v[0]
 for _,mv in c:
  B,W,K2=A(b,w,k,s,mv);cc=mv>>10
  u=-F(B,W,K2,s^1,d-1,-e,-a,p+1,0 if cc else q+1,g+1)
  if X:return 0
  if u>B2:B2=u;B3=mv
  if u>a:a=u
  if a>=e:
   if not cc and not(C[s]>>((mv>>5)&31))&1:
    if H[p][0]!=mv:H[p][1]=H[p][0];H[p][0]=mv
    Y[h+(mv&1023)]+=d*d+1
   break
 T[y]=(P(B2,p),d,3 if B2<=a0 else 2 if B2>=e else 1,B3)
 return B2
def O(b,w,k,s,q,g,R,B):
 global N,L,X
 if len(R)==1:return R[0]
 o=list(R);B3=o[0]
 for d in range(1,65):
  L=0 if d==1 else B;N=0;X=0;a=E;c=[]
  for mv in o:
   b2,w2,k2=A(b,w,k,s,mv);cc=mv>>10
   u=-F(b2,w2,k2,s^1,d-1,E,-a,1,0 if cc else q+1,g+1)
   if X:break
   c.append((u,mv))
   if u>a:a=u
  if X:break
  c.sort(key=lambda t:-t[0]);o=[mv for _,mv in c];B3=o[0]
  if c[0][0]>=99872:break
 return B3
def W(n):return(ord(n[1])-49)*4+((ord(n[0])-97)>>1)
def Z(mv):
 a=[W(mv[i:i+2])for i in range(0,len(mv),2)];c=0
 for x,y in zip(a,a[1:]):
  if abs((x>>2)-(y>>2))==2:c|=1<<(((x>>2)+1)*4+(((x&3)+(y&3)+((x>>2)&1))>>1))
 return a[0]|(a[-1]<<5)|(c<<10)
def H2(p,y):return json.load(r.urlopen(r.Request(U+p,data=json.dumps(y).encode())))
while True:
 g=H2('/game',{})
 if g['status']=='done':break
 while g['status']=='your_move':
  a,n,i=g['position'].split();B=W2=0;K2=0
  for sq,ch in enumerate(a):
   o='bBwW'.find(ch)
   if o>=0:
    if o<2:B|=1<<sq
    else:W2|=1<<sq
    if o%2:K2|=1<<sq
  s=0 if n=='b' else 1;R2={Z(m):m for m in g['legal_moves']};R3=list(R2)
  try:mv=O(B,W2,K2,s,int(i),g['plies'],R3,10000)
  except:mv=R3[0]
  g=H2('/move',{'game':g['game'],'move':R2[mv]})
