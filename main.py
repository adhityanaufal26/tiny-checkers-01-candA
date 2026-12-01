import os,json,urllib.request as u
U=os.environ['MAKEFUN_ENV_URL'];L=16000;I=10**6
S=[];J=[]
for q in range(32):
 r,f=q//4,2*(q%4)+(q//4&1);s=[];j=[]
 for a,b in((1,1),(1,-1),(-1,1),(-1,-1)):
  c,d=r+a,f+b;e,g=r+2*a,f+2*b
  s.append(c*4+(d-(c&1))//2 if 0<=c<8 and 0<=d<8 else -1)
  j.append(e*4+(g-(e&1))//2 if 0<=e<8 and 0<=g<8 else -1)
 S.append(s);J.append(j)
A=(0,0,2,4,7,11,16,0);M=[];K=[];W=((0,1),(2,3),(0,1,2,3))
for q in range(32):
 r,f=q//4,2*(q%4)+(q//4&1);v=A[r]+(3 if 2<=r<=5 and 2<=f<=5 else 0)-(f in(0,7))
 if r==0:v+=8 if f in(2,6) else 4 if f==4 else 0
 M.append(v);K.append(3*(min(f,7-f)+min(r,7-r))-6)
def P(s,g,h,o,t,n,c,a,r,f):
 z=0
 for d in h:
  l=J[s][d]
  if l<0 or o>>l&1:continue
  y=S[s][d]
  if not t>>y&1:continue
  z=1
  if not g and l//4==r:a.append((f,l,n|1<<y,1,c*33+l+1))
  else:P(l,g,h,o&~(1<<y),t&~(1<<y),n|1<<y,c*33+l+1,a,r,f)
 if not z and n:a.append((f,s,n,0,c))
def G(b,w,k,s):
 v=b if s==0 else w;t=w if s==0 else b;o=v|t;c=7 if s==0 else 0;x=[];u=v
 while u:
  l=u&-u;q=l.bit_length()-1;u^=l;g=k>>q&1
  P(q,g,W[2 if g else s],o&~(1<<q),t,0,q+1,x,c,q)
 if x:return x,1
 y=[];u=v
 while u:
  l=u&-u;q=l.bit_length()-1;u^=l;g=k>>q&1
  for d in W[2 if g else s]:
   z=S[q][d]
   if z>=0 and not o>>z&1:y.append((q,z,0,0 if g or z//4!=c else 1,(q+1)*33+z+1))
 return y,0
def Y(b,w,k,s,m):
 f,z,t,n=m[0],m[1],m[2],m[3]
 if s==0:b^=(1<<f)|(1<<z);w&=~t
 else:w^=(1<<f)|(1<<z);b&=~t
 k&=~t
 if k>>f&1:k^=(1<<f)|(1<<z)
 elif n:k|=1<<z
 return b,w,k,1-s
def E(b,w,k,s):
 m=0;p=0;u=b
 while u:
  l=u&-u;q=l.bit_length()-1;u^=l
  if k>>q&1:m+=130;p+=K[q]
  else:m+=100;p+=M[q]
 u=w
 while u:
  l=u&-u;q=l.bit_length()-1;u^=l
  if k>>q&1:m-=130;p-=K[31-q]
  else:m-=100;p-=M[31-q]
 n=(b|w).bit_count();v=m+p+m*(24-n)//96
 return v if s==0 else -v
def O(m,t,h):
 c=[x for x in m if x[2]];q=[x for x in m if not x[2]]
 c.sort(key=lambda x:(-x[2].bit_count(),-x[3]))
 if h and h in q:q.remove(h);q.insert(0,h)
 m=c+q
 if t:
  for i,x in enumerate(m):
   if x==t:m.insert(0,m.pop(i));break
 return m
T={};C=[0];H=[0]*128
class X(Exception):pass
def R(b,w,k,s,d,a,e,p,q):
 C[0]+=1
 if C[0]>L:raise X
 z=(b,w,k,s);t=T.get(z) if q+d<40 else None
 if t and t[0]>=d:
  _,f,v,_=t
  if f==0:return v
  if f==1:
   if v>a:a=v
  elif v<e:e=v
  if a>=e:return v
 m,c=G(b,w,k,s)
 if not m:return -100000+p
 if d<=0 and not c:return E(b,w,k,s)
 m=O(m,t[3] if t else 0,H[p])
 o=-I;bm=m[0];a0=a;y=d-1+(len(m)==1)
 for i,x in enumerate(m):
  B2,W2,K2,S2=Y(b,w,k,s,x);w2=0 if x[2] else q+1
  if w2>=40:v=0
  elif i==0:v=-R(B2,W2,K2,S2,y,-e,-a,p+1,w2)
  else:
   v=-R(B2,W2,K2,S2,y,-a-1,-a,p+1,w2)
   if a<v<e:v=-R(B2,W2,K2,S2,y,-e,-a,p+1,w2)
  if v>o:o=v;bm=x
  if v>a:a=v
  if a>=e:
   if not x[2]:H[p]=x
   break
 if abs(o)<90000 and q+d<40:T[z]=(d,0 if a0<o<e else 1 if o>=e else 2,o,bm)
 return o
def D(b,w,k,s,q):
 m,c=G(b,w,k,s)
 if len(m)==1:return m[0]
 if len(T)>3e5:T.clear()
 C[0]=0;best=m[0]
 for d in range(1,16):
  try:
   a=-I;bb=m[0]
   for x in O(m,bb,0):
    B2,W2,K2,S2=Y(b,w,k,s,x);w2=0 if x[2] else q+1
    if w2>=40:v=0
    else:v=-R(B2,W2,K2,S2,d-1,-I,-a,1,w2)
    if v>a:a=v;bb=x
   best=bb
  except X:break
 return best
def Q(q):
 r,f=q//4,2*(q%4)+(q//4&1);return chr(97+f)+str(r+1)
def V(c):
 p=''
 while c:c,r=divmod(c,33);p=Q(r-1)+p
 return p
def N(p,y):
 q=u.Request(U+p,data=json.dumps(y).encode(),headers={'Content-Type':'application/json'})
 return json.loads(u.urlopen(q,timeout=9).read())
def main():
 while 1:
  try:g=N('/game',{})
  except Exception:break
  if g.get('status')=='done':break
  while g.get('status')=='your_move':
   z=g['position'].split();o=z[0];s=0 if z[1]=='b' else 1;b=w=k=0
   for i,ch in enumerate(o):
    if ch=='b':b|=1<<i
    elif ch=='B':b|=1<<i;k|=1<<i
    elif ch=='w':w|=1<<i
    elif ch=='W':w|=1<<i;k|=1<<i
   try:v=V(D(b,w,k,s,int(z[2]))[4])
   except Exception:v=None
   l=g.get('legal_moves') or []
   if not v or v not in l:v=l[0] if l else 'a3b4'
   try:g=N('/move',{'game':g['game'],'move':v})
   except Exception:
    try:g=N('/game',{})
    except Exception:return
if __name__=='__main__':main()
