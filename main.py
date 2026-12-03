import json,os,sys,urllib.request as u
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("!")
F="abcdefgh"
def T(j):
 o=[[],[],[]]
 for i in range(32):
  q=i>>2;f=(i&3)*2+(q&1)
  for k,d in enumerate(((1,),(-1,),(1,-1))):
   e=[]
   for a in d:
    for b in(1,-1):
     x,y=q+a,f+b
     if j:
      if 0<=x<8 and 0<=y<8 and 0<=x+a<8 and 0<=y+b<8:e.append((x*4+(y>>1),(x+a)*4+((y+b)>>1)))
     elif 0<=x<8 and 0<=y<8:e.append(x*4+(y>>1))
   o[k].append(e)
 return o
J=T(1);S=T(0);K=(0,0,2,1,2);V=(0,100,130,100,130);A=(0,0,2,4,7,11,16,0)
M=[0]*32;W=[0]*32
for i in range(32):
 q=i>>2;f=(i&3)*2+(q&1);m=A[q]
 if 2<=q<=5 and 2<=f<=5:m+=3
 if f==0 or f==7:m-=1
 if q==0:m+=8 if f in(2,6)else 4 if f==4 else 0
 M[i]=m;W[i]=3*(min(f,7-f)+min(q,7-q))-6
N=[M[(7-(i>>2))*4+(i&3)]for i in range(32)];O=[W[(7-(i>>2))*4+(i&3)]for i in range(32)]
n=0;TT={};KL={};HI={};B=14000
class X(Exception):pass
def C(b,s):
 o=[]
 def R(p,pa,ca):
  q=b[p];m=0
  for d,l in J[K[q]][p]:
   x=b[d]
   if x and((x-1)>>1)!=s and b[l]==0:
    b[d]=0;b[p]=0;b[l]=q
    if q in(1,3)and(l>>2)==(7 if s==0 else 0):o.append((pa+(l,),ca+(d,)))
    else:R(l,pa+(l,),ca+(d,))
    b[l]=0;b[p]=q;b[d]=x;m=1
  if not m and ca:o.append((pa,ca))
 for p in range(32):
  q=b[p]
  if q and((q-1)>>1)==s:R(p,(p,),())
 return o
def G(b,s):
 c=C(b,s)
 if c:return c
 o=[]
 for p in range(32):
  q=b[p]
  if q and((q-1)>>1)==s:
   for t in S[K[q]][p]:
    if b[t]==0:o.append(((p,t),()))
 return o
def D(b,m):
 p,ca=m;q=b[p[0]];v=[b[c] for c in ca];b[p[0]]=0
 for c in ca:b[c]=0
 w=q in(1,3)and(p[-1]>>2)==(7 if q==1 else 0)
 b[p[-1]]=q+1 if w else q
 return q,v,w
def E(b):
 s=0;t=0;z=0
 for i,q in enumerate(b):
  if q==1:t+=100;s+=100+M[i];z+=1
  elif q==2:t+=130;s+=130+W[i];z+=1
  elif q==3:t-=100;s-=100+N[i];z+=1
  elif q==4:t-=130;s-=130+O[i];z+=1
 return s+t*(24-z)//96
def Y(m,t,p,b):
 def k(m):
  pa,ca=m;v=0
  if m==t:v+=100000
  for c in ca:v+=V[b[c]]*10
  if m in KL.get(p,()):v+=500
  v+=HI.get(pa[0]*32+pa[-1],0)
  q=b[pa[0]]
  if q in(1,3)and(pa[-1]>>2)==(7 if q==1 else 0):v+=300
  return -v
 return sorted(m,key=k)
def Q(b,s,a,c):
 global n;n+=1
 if n>B:raise X
 e=E(b) if s==0 else -E(b)
 if e>=c:return c
 if e>a:a=e
 p=C(b,s)
 if not p:return a
 for m in Y(p,None,0,b):
  q,v,w=D(b,m);x=-Q(b,1-s,-c,-a);L(b,m,q,v,w)
  if x>=c:return c
  if x>a:a=x
 return a
def L(b,m,q,v,w):
 p,ca=m;b[p[-1]]=0;b[p[0]]=q
 for c,x in zip(ca,v):b[c]=x
def H(b,s,d,a,c,y):
 global n;n+=1
 if n>B:raise X
 k=(bytes(b),s);t=TT.get(k);z=None
 if t and t[0]>=d:
  v,g,w=t[1],t[2],t[3];z=w
  if g==0:return v
  if g==1 and v>=c:return v
  if g==2 and v<=a:return v
 m=G(b,s)
 if not m:return -100000+y
 if d<=0:return Q(b,s,a,c)
 a0=a;e=-10**9;f=None;g=1
 for x in Y(m,z,y,b):
  q,v,w=D(b,x)
  if g:t=-H(b,1-s,d-1,-c,-a,y+1);g=0
  else:
   t=-H(b,1-s,d-1,-a-1,-a,y+1)
   if a<t<c:t=-H(b,1-s,d-1,-c,-a,y+1)
  L(b,x,q,v,w)
  if t>e:e=t;f=x
  if t>a:a=t
  if a>=c:
   if not x[1]:
    KL.setdefault(y,set()).add(x);h=x[0][0]*32+x[0][-1];HI[h]=HI.get(h,0)+d*d
   break
 if len(TT)<300000:TT[k]=(d,e,2 if e<=a0 else 1 if e>=c else 0,f)
 return e
def P(p,y):
 q=u.Request(U+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(q) as z:return json.load(z)
 except Exception as e:sys.exit(str(e))
def Z(b,s,r=1200):
 global n,B;B=5000 if r<=700 else 14000 if r<=1000 else 26000
 m=G(b,s)
 if len(m)==1:return m[0]
 z=None;n=0
 for d in range(1,33):
  try:
   a=-10**9;w=None
   for x in Y(m,None,0,b):
    q,v,c=D(b,x);t=-H(b,1-s,d-1,-10**9,-a,1);L(b,x,q,v,c)
    if t>a:a=t;w=x
   z=w
  except X:break
 return z
while 1:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  h={".":0,"b":1,"B":2,"w":3,"W":4};b=[h[c] for c in g["position"].split()[0]];s=0 if g["position"].split()[1]=="b" else 1
  m=Z(b,s,g.get("opponent_rating") or 1200)
  v="".join(F[(x&3)*2+((x>>2)&1)]+str((x>>2)+1) for x in m[0])
  if v not in g["legal_moves"]:v=g["legal_moves"][0]
  g=P("/move",{"game":g["game"],"move":v})
