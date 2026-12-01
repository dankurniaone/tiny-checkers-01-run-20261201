import json,os,urllib.request as u
E=os.environ["MAKEFUN_ENV_URL"]
def post(p,b):
 r=u.Request(E+p,data=json.dumps(b).encode(),)
 try:
  with u.urlopen(r) as x:return json.load(x)
 except Exception as e:raise SystemExit(p+":"+str(e))
S=[tuple((((q>>2)+dr)*4+(((q&3)*2+((q>>2)&1)+df)-(((q>>2)+dr)&1))//2) if 0<=(q>>2)+dr<8 and 0<=(q&3)*2+((q>>2)&1)+df<8 else -1 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)))for q in range(32)]
J=[tuple(S[t][d] if t>=0 else -1 for d,t in enumerate(r))for r in S]
PM=(-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1)
PK=(-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,0,-6)
N=0;L=4e4;TT={}
A=Exception
def ev(B,W,K,s):
 v=0;n=[0,0];k=[0,0]
 for P,g in((B,1),(W,-1)):
  p=P
  while p:
   l=p&-p;q=l.bit_length()-1;p^=l;z=q if g>0 else 31-q
   if K>>q&1:v+=g*(130+PK[z]);k[g>0]+=1
   else:v+=g*(100+PM[z]);n[g>0]+=1
 t=100*(n[1]-n[0])+130*(k[1]-k[0]);p=sum(n)+sum(k)
 return(v+int(t*(24-p)/96))*(1-s*2)
def jmp(s0,q,kg,oc,th,tk,ms,s,d0,d1):
 a=0
 for d in range(d0,d1+1):
  l=J[q][d]
  if l<0 or oc>>l&1:continue
  m=S[q][d]
  if not th>>m&1:continue
  a=1;n=tk|(1<<m)
  if not kg and(l>>2)==7-7*s:ms.append((s0,l,n,1))
  else:jmp(s0,l,kg,oc&~(1<<m),th&~(1<<m),n,ms,s,d0,d1)
 if not a and tk:ms.append((s0,q,tk,0))
def gen(B,W,K,s):
 us=(B,W)[s];th=(W,B)[s];oc=B|W;ms=[]
 p=us
 while p:
  l=p&-p;q=l.bit_length()-1;p^=l;kg=K>>q&1
  d0,d1=((0,1),(2,3),(0,3))[2 if kg else s]
  jmp(q,q,kg,oc&~(1<<q),th,0,ms,s,d0,d1)
 if ms:return ms
 p=us
 while p:
  l=p&-p;q=l.bit_length()-1;p^=l;kg=K>>q&1
  d0,d1=((0,1),(2,3),(0,3))[2 if kg else s]
  for d in range(d0,d1+1):
   t=S[q][d]
   if t>=0 and not oc>>t&1:ms.append((q,t,0,1 if not kg and(t>>2)==7-7*s else 0))
 return ms
def mk(B,W,K,s,m):
 f,t,c,cr=m
 if s==0:B2=(B&~(1<<f))|(1<<t);W2=W&~c
 else:W2=(W&~(1<<f))|(1<<t);B2=B&~c
 K2=K&~(1<<f)&~c
 if cr or K>>f&1:K2|=1<<t
 return B2,W2,K2
def qs(B,W,K,s,a,b,pl,ms):
 global N
 N+=1
 if N>L:raise A
 st=ev(B,W,K,s)
 if st>=b:return b
 if st>a:a=st
 for m in ms:
  if not m[2]:continue
  B2,W2,K2=mk(B,W,K,s,m);ms2=gen(B2,W2,K2,1-s)
  v=10**5-pl-1 if not ms2 else -qs(B2,W2,K2,1-s,-b,-a,pl+1,ms2)
  if v>=b:return b
  if v>a:a=v
 return a
def sr(B,W,K,s,d,a,b,pl):
 global N
 N+=1
 if N>L:raise A
 key=(B,W,K,s);e=TT.get(key);a0=a
 if e and e[0]>=d and(e[1]==0 or e[1]==1 and e[2]>=b or e[1]==2 and e[2]<=a):return e[2]
 ms=gen(B,W,K,s)
 if not ms:return -10**5+pl
 if d<=0:return qs(B,W,K,s,a,b,pl,ms)
 if d>=3 and(B|W).bit_count()>6 and not ms[0][2]:
  st=ev(B,W,K,s)
  if st>=b:
   v=-sr(B,W,K,1-s,d-3,-b,-b+1,pl+1)
   if v>=b:return b
 ms.sort(key=lambda m:(-m[2].bit_count(),-m[3]))
 if e and e[3] in ms:ms.remove(e[3]);ms.insert(0,e[3])
 bv=-10**6;bm=0;cut=0
 for i,m in enumerate(ms):
  B2,W2,K2=mk(B,W,K,s,m)
  v=-sr(B2,W2,K2,1-s,d-1,-b if i==0 else -a-1,-a,pl+1)
  if i and a<v<b:v=-sr(B2,W2,K2,1-s,d-1,-b,-a,pl+1)
  if v>bv:bv=v;bm=m
  if v>a:a=v
  if a>=b:cut=1;break
 TT[key]=(d,1 if cut else 2 if bv<=a0 else 0,bv,bm)
 if len(TT)>99999:TT.clear()
 return bv
def parse(pos):
 f=pos.split();B=W=K=0
 for i,ch in enumerate(f[0]):
  v=1<<i
  if ch in"bB":B|=v
  if ch in"wW":W|=v
  if ch.isupper():K|=v
 return B,W,K,f[1]!='b'
def idx(n):
 r=int(n[1])-1;f=ord(n[0])-97
 return r*4+(f-(r&1))//2
def choose(pos,legal):
 global N
 if len(legal)==1:return legal[0]
 B,W,K,s=parse(pos);rms=[]
 for mv in legal:
  pth=[idx(mv[i:i+2])for i in range(0,len(mv),2)];c=0
  for x,y in zip(pth,pth[1:]):
   if abs((y>>2)-(x>>2))==2:c|=1<<((x+y)//2+((x>>2)&1))
  cr=0 if K>>pth[0]&1 else 1 if(pth[-1]>>2)==7-7*s else 0
  rms.append((mv,(pth[0],pth[-1],c,cr)))
 rms.sort(key=lambda m:(-m[1][2].bit_count(),-m[1][3]))
 best=rms[0][0];N=0
 for d in range(12):
  try:
   a=cv=-10**6;b=10**6;cb=0
   for mv,m in rms:
    B2,W2,K2=mk(B,W,K,s,m)
    v=-sr(B2,W2,K2,1-s,d,-b,-a,1)
    if v>cv:cv=v;cb=mv
    if v>a:a=v
   best=cb
  except A:break
 return best
while 1:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=post("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"])})
