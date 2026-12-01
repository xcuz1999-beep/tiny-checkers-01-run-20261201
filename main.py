import json,os,sys,urllib.request as u
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit(1)
R=[i//4 for i in range(32)];F=[(i%4)*2+(i//4)%2 for i in range(32)]
def I(r,f):return r*4+(f-r%2)//2
S=[[I(R[i]+a,F[i]+b) if 0<=R[i]+a<8 and 0<=F[i]+b<8 else -1 for a,b in((1,1),(1,-1),(-1,1),(-1,-1))] for i in range(32)]
J=[[S[S[i][d]][d] if S[i][d]>=0 else -1 for d in range(4)] for i in range(32)]
M=[I(7-R[i],7-F[i]) for i in range(32)]
PM=[];PK=[]
for i in range(32):
 r,f=R[i],F[i];v=[0,0,2,4,7,11,16,0][r]
 if 1<r<6 and 1<f<6:v+=3
 if f in(0,7):v-=1
 if r==0:v+=8 if f in(2,6) else 4*(f==4)
 PM.append(v);PK.append(3*(min(f,7-f)+min(r,7-r))-6)
DS=[(0,1),(2,3),(0,1,2,3)]
MT=100000;NOD=0;LIM=20000;TT={}
class A(Exception):pass
def ev(B,W,K,sd):
 s=0;mt=0;n=0
 for q in range(32):
  if B>>q&1:
   v=300+PK[q] if K>>q&1 else 100+PM[q];s+=v;mt+=v;n+=1
  elif W>>q&1:
   v=300+PK[M[q]] if K>>q&1 else 100+PM[M[q]];s-=v;mt-=v;n+=1
 v=s+mt*(24-n)//96
 return v if sd==0 else -v
def jm(us,th,sd,f0,sq,cp,kg,out,cr):
 oc=us|th;fd=False
 for d in DS[2 if kg else sd]:
  md=S[sq][d];t=J[sq][d]
  if t>=0 and th>>md&1 and not oc>>t&1:
   fd=True;nc=cp|(1<<md)
   if not kg and R[t]==cr:out.append(f0|(t<<5)|(nc<<10)|(1<<42))
   else:jm((us^(1<<sq))|(1<<t),th^(1<<md),sd,f0,t,nc,kg,out,cr)
 if not fd and cp:out.append(f0|(sq<<5)|(cp<<10))
def gen(B,W,K,sd):
 us=B if sd==0 else W;th=W if sd==0 else B;oc=B|W;cp=[];mv=[];p=us;cr=7 if sd==0 else 0
 while p:
  b=p&-p;sq=b.bit_length()-1;p^=b;kg=K>>sq&1
  for d in DS[2 if kg else sd]:
   md=S[sq][d];t=J[sq][d]
   if t>=0 and th>>md&1 and not oc>>t&1:jm(us,th,sd,sq,sq,0,kg,cp,cr)
   elif not cp and md>=0 and not oc>>md&1:mv.append(sq|(md<<5)|((R[md]==cr and not kg)<<42))
 return cp or mv
def ap(B,W,K,sd,m):
 f=m&31;t=(m>>5)&31;cp=(m>>10)&0xFFFFFFFF;cr=m>>42
 if sd==0:nb=(B^(1<<f))|(1<<t);nw=W&~cp
 else:nw=(W^(1<<f))|(1<<t);nb=B&~cp
 nk=K&~cp
 if cr:nk|=1<<t
 elif K>>f&1:nk=(nk^(1<<f))|(1<<t)
 return nb,nw,nk
def sr(B,W,K,sd,dep,a,b,pl,qt,gp):
 global NOD
 NOD+=1
 if NOD>LIM:raise A
 if qt>=40 or gp>=400:return 0
 ms=gen(B,W,K,sd)
 if not ms:return -MT+pl
 if dep<=0 and not ms[0]>>10:return ev(B,W,K,sd)+len(ms)*2
 key=(B,W,K,sd,qt)
 e=TT.get(key)
 if e and e[0]>=dep:
  s=e[1]
  if e[2]==0 or e[2]==1 and s>=b or e[2]==2 and s<=a:return s
  tm=e[3]
 else:tm=-1
 ms.sort(key=lambda m:(m!=tm,-((m>>10).bit_count())))
 a0=a;bst=-MT-1;bm=ms[0]
 for m in ms:
  nb,nw,nk=ap(B,W,K,sd,m)
  s=-sr(nb,nw,nk,1-sd,dep-1,-b,-a,pl+1,0 if m>>10 else qt+1,gp+1)
  if s>bst:bst=s;bm=m
  if s>a:a=s
  if a>=b:break
 if abs(bst)<MT-1000:TT[key]=(dep,bst,2 if bst<=a0 else 1 if bst>=b else 0,bm)
 return bst
def pmv(st,B,K,sd):
 cp=0
 for i in range(2,len(st),2):
  x,y=st[i-2:i],st[i:i+2];a,b=int(x[1]),int(y[1])
  if abs(b-a)==2:cp|=1<<I((a+b)//2-1,(ord(x[0])+ord(y[0]))//2-97)
 f=I(int(st[1])-1,ord(st[0])-97);t=I(int(st[-1])-1,ord(st[-2])-97);cr=7 if sd==0 else 0
 return f|(t<<5)|(cp<<10)|((R[t]==cr and not K>>f&1)<<42)
def post(p,bo):
 try:
  with u.urlopen(u.Request(U+p,json.dumps(bo).encode(),{"content-type":"application/json"})) as r:return json.load(r)
 except Exception as e:sys.exit(e)
def brd(po):
 B=W=K=0
 for i,c in enumerate(po):B|=(c in"bB")<<i;W|=(c in"wW")<<i;K|=(c in"BW")<<i
 return B,W,K
def ch(g):
 global NOD,TT,LIM
 pp=g["position"].split();B,W,K=brd(pp[0]);sd=0 if pp[1]=="b" else 1
 qt=int(pp[2]);gp=g["plies"];lg=g["legal_moves"]
 if len(lg)==1:return lg[0]
 ms=[pmv(s,B,K,sd) for s in lg];NOD=0;TT={};bst=lg[0];d=1;LIM=8000+(24-(B|W).bit_count())*2000
 while d<=32:
  try:
   sc=[];al=-MT-1
   for m in ms:
    nb,nw,nk=ap(B,W,K,sd,m)
    v=-sr(nb,nw,nk,1-sd,d-1,-MT-1,-al,1,0 if m>>10 else qt+1,gp+1)
    sc.append(v)
    if v>al:al=v
   o=sorted(zip(sc,ms,lg),key=lambda x:-x[0]);ms=[m for _,m,_ in o];lg=[s for _,_,s in o]
   bst=lg[0]
   d+=1
  except A:break
 return bst
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  try:g=post("/move",{"game":g["game"],"move":ch(g)})
  except SystemExit:g=post("/move",{"game":g["game"],"move":g["legal_moves"][0]})
