import os,json,urllib.request
F='abcdefgh'
def X(f,r):return(r-1)*4+(f//2 if r%2 else(f-1)//2)
N=[]
for i in range(32):
 r=i//4+1;f=2*(i%4)+1-r%2;N.append(tuple(i+4*s+((d-1)//2 if r%2 else(d+1)//2)if 0<=f+d<8 and 1<=r+s<=8 else-1 for s in(1,-1)for d in(-1,1)))
def sq(i):
 r=i//4+1;return F[2*(i%4)+1-r%2]+str(r)
def op(s):return'w' if s=='b' else'b'
def ds(p):return(0,1,2,3)if p.isupper() else((0,1)if p in'bB' else(2,3))
def md(a,z):return M[a][z]
M=[[-1]*32 for _ in range(32)]
for _a in range(32):
 for _d in range(4):
  _m=N[_a][_d]
  if _m>=0:
   _l=N[_m][_d]
   if _l>=0:M[_a][_l]=_m
def cp(b,i,p):
 e='wW'if p in'bB'else'bB';d=ds(p);o=[]
 def f(c,q,t):
  h=0
  for x in d:
   m=N[c][x]
   if m<0 or q[m]not in e:continue
   l=N[m][x]
   if l<0 or q[l]!='.':continue
   h=1;n=q[:m]+'.'+q[m+1:];n=n[:c]+'.'+n[c+1:];n=n[:l]+p+n[l+1:];u=t+(l,)
   if p in'bw'and((p=='b'and l>=28)or(p=='w'and l<4)):o.append(u)
   else:f(l,n,u)
  if not h and len(t)>1:o.append(t)
 f(i,b,(i,));return o
def gn(b,s):
 c=[]
 for i,p in enumerate(b):
  if p!='.'and(p in'bB')==(s=='b'):c+=cp(b,i,p)
 if c:return c
 q=[]
 for i,p in enumerate(b):
  if p!='.'and(p in'bB')==(s=='b'):
   for d in ds(p):
    j=N[i][d]
    if j>=0 and b[j]=='.':q.append((i,j))
 return q
def ap(b,t):
 p=b[t[0]];s=list(b);s[t[0]]='.'
 for a,z in zip(t,t[1:]):
  if abs(z-a)>5:s[md(a,z)]='.'
 e=t[-1]
 if p=='b'and e>=28:p='B'
 elif p=='w'and e<4:p='W'
 s[e]=p;return''.join(s)
def ev(b,s):
 v=0
 for i,p in enumerate(b):
  if p=='.':continue
  r=i//4+1;f=2*(i%4)+1-r%2
  if p=='b':v+=100+(r-1)*6
  elif p=='w':v-=100+(8-r)*6
  else:v+=(150+8-abs(2*f-7)-abs(2*r-9))*(1 if p=='B'else-1)
 return v if s=='b'else-v
C=[0];L=[12000];T={}
class A(Exception):pass
def ok(b,m):
 if len(m)>2:
  v=b[md(m[0],m[1])];return(0,-len(m),-(300 if v.isupper()else 100))
 e=m[-1];return(1,-(1 if(b[m[0]]=='b'and e>=28)or(b[m[0]]=='w'and e<4)else 0),0)
def qs(b,s,a,e,q):
 C[0]+=1
 if C[0]>L[0]:raise A
 m=gn(b,s)
 if not m:return-9999
 t=ev(b,s)
 if t>=e:return e
 if t>a:a=t
 if q<=0:return a
 for x in sorted([x for x in m if len(x)>2],key=lambda x:ok(b,x)):
  v=-qs(ap(b,x),op(s),-e,-a,q-1)
  if v>a:a=v
  if a>=e:return e
 return a
def sc(b,s,d,a,e):
 C[0]+=1
 if C[0]>L[0]:raise A
 k=(b,s);y=T.get(k)
 if y and y[0]>=d:
  if y[2]==0:return y[1]
  if y[2]==1 and y[1]>=e:return y[1]
  if y[2]==2 and y[1]<=a:return y[1]
 m=gn(b,s)
 if not m:return-9999-d
 if d<=0:return qs(b,s,a,e,12)
 m.sort(key=lambda x:ok(b,x));B=-10**9;z=a
 for x in m:
  v=-sc(ap(b,x),op(s),d-1,-e,-z)
  if v>B:B=v
  if B>z:z=B
  if z>=e:break
 T[k]=(d,B,1 if B>=e else(2 if B<=a else 0),0)
 if len(T)>100000:T.clear()
 return B
def fm(t):return''.join(sq(i)for i in t)
def ch(b,s,m=None):
 m=m or gn(b,s)
 if len(m)==1:return fm(m[0])
 T.clear();C[0]=0;B=m[0]
 try:
  for d in range(1,14):
   u=None;v=-10**9;a=-10**9
   for x in sorted(m,key=lambda x:ok(b,x)):
    w=-sc(ap(b,x),op(s),d-1,-10**9,-a)
    if w>v:v=w;u=x
    if w>a:a=w
   if u:B=u
 except A:pass
 return fm(B)
def pm(s):return tuple(X(ord(s[i])-97,int(s[i+1]))for i in range(0,len(s),2))
def main():
 U=os.environ.get('MAKEFUN_ENV_URL','http://store:8080')
 def po(p,d):
  q=urllib.request.Request(U+p,data=json.dumps(d).encode(),headers={'Content-Type':'application/json'})
  with urllib.request.urlopen(q,timeout=9)as r:return json.load(r)
 while 1:
  g=po('/game',{})
  if g.get('status')=='done':return
  if g.get('status')!='your_move':continue
  while g.get('status')=='your_move':
   p=g.get('position')or'';l=g.get('legal_moves')or[]
   if len(p)<34 or not l:
    try:g=po('/resign',{'game':g['game']})
    except Exception:g=po('/game',{})
    break
   b=p[:32];s=p[33]
   try:v=ch(b,s,[pm(x)for x in l])
   except Exception:
    try:g=po('/resign',{'game':g['game']})
    except Exception:g=po('/game',{})
    break
   if v not in l:v=l[0]
   try:g=po('/move',{'game':g['game'],'move':v})
   except Exception:g=po('/game',{})
if __name__=='__main__':main()
