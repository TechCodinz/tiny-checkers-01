import os,sys,json,urllib.request as U
R=[i//4 for i in range(32)]
F=[(i%4)*2+(i//4)%2 for i in range(32)]
def Q(r,f):
 return r*4+f//2 if 0<=r<8 and 0<=f<8 else -1
ST=[];JP=[]
for i in range(32):
 s=[];j=[]
 for dr in(-1,1):
  for df in(-1,1):
   n=Q(R[i]+dr,F[i]+df);j.append((n,Q(R[i]+2*dr,F[i]+2*df) if n>=0 else -1));s.append(n)
 ST.append(s);JP.append(j)
NM=[chr(97+F[i])+str(R[i]+1) for i in range(32)]
DR={'b':(2,3),'w':(0,1),'B':(0,1,2,3),'W':(0,1,2,3)}
EN={'b':'wW','B':'wW','w':'bB','W':'bB'}
PM=(6,4,4,6,3,6,6,3,5,9,9,5,8,13,13,8,12,18,18,12,17,24,24,17,25,32,32,25,0,0,0,0)
PK=(0,3,3,0,3,6,6,3,3,8,8,3,3,9,9,3,3,9,9,3,3,8,8,3,3,6,6,3,0,3,3,0)
def cap(b,i,p,pa,ac):
 e=EN[p];x=False
 for d in DR[p]:
  m,l=JP[i][d]
  if l>=0 and b[m] in e and b[l]=='.':
   x=True;v=b[m];b[i]='.';b[m]='.';b[l]=p
   if(p=='b' and l>27)or(p=='w' and l<4):ac.append(pa+(l,))
   else:
    n=len(ac);cap(b,l,p,pa+(l,),ac)
    if len(ac)==n:ac.append(pa+(l,))
   b[i]=p;b[m]=v;b[l]='.'
 return x
def gen(b,s):
 ow='bB' if s=='b' else 'wW';ac=[]
 for i in range(32):
  p=b[i]
  if p in ow:cap(b,i,p,(i,),ac)
 if ac:return ac,1
 ms=[]
 for i in range(32):
  p=b[i]
  if p in ow:
   for d in DR[p]:
    n=ST[i][d]
    if n>=0 and b[n]=='.':ms.append((i,n))
 return ms,0
def ap(b,p):
 nb=b[:];pc=nb[p[0]];nb[p[0]]='.';cp=0
 for x,y in zip(p,p[1:]):
  if abs(R[x]-R[y])==2:nb[(R[x]+R[y])//2*4+(F[x]+F[y])//4]='.';cp=1
 if pc=='b' and p[-1]>27:pc='B'
 if pc=='w' and p[-1]<4:pc='W'
 nb[p[-1]]=pc;return nb,cp
def ev(b,s):
 v=0
 for i in range(32):
  p=b[i]
  if p=='b':v+=100+PM[i]
  elif p=='B':v+=175+PK[i]
  elif p=='w':v-=100+PM[31-i]
  elif p=='W':v-=175+PK[31-i]
 return(v if s=='b' else -v)+2
T={};K={};N=0;CAP=20000
class X(Exception):pass
def S(b,s,d,a,be,q):
 global N;N+=1
 if N>CAP:raise X()
 if q>=40:return 0
 ms,c=gen(b,s)
 if not ms:return-9999-d
 if d<=0 and not c:return ev(b,s)
 o='w' if s=='b' else 'b';k=None;tm=None
 if d>0:
  k=''.join(b)+s;e=T.get(k)
  if e:
   tm=e[3]
   if e[0]>=d:
    if e[2]==0:return e[1]
    if e[2]==1:a=max(a,e[1])
    else:be=min(be,e[1])
    if a>=be:return e[1]
 if c:ms.sort(key=lambda p:-(len(p)+sum(9 if b[(R[x]+R[y])//2*4+(F[x]+F[y])//4]in'BW' else 0 for x,y in zip(p,p[1:])if abs(R[x]-R[y])==2)))
 else:
  ks=K.get(d,())
  ms.sort(key=lambda p:(p!=tm,p not in ks))
 ao=a;bs=-100000;bm=None
 for p in ms:
  nb,cp=ap(b,p);v=-S(nb,o,d-1,-be,-a,0 if cp else q+1)
  if v>bs:bs=v;bm=p
  if v>a:a=v
  if a>=be:
   if not c:
    kk=K.setdefault(d,[])
    if p not in kk:kk.insert(0,p);del kk[2:]
   break
 if k:
  T[k]=(d,bs,2 if bs<=ao else 1 if bs>=be else 0,bm)
 return bs
def root(b,s,q):
 global N,CAP
 ms,c=gen(b,s)
 if len(ms)==1:return ms[0]
 CAP=20000;T.clear()
 N=0;K.clear();bm=ms[0];d=1;o='w' if s=='b' else 'b'
 while d<64:
  try:
   a=-100000;bst=bm;ordr=[bm]+[p for p in ms if p!=bm]
   for p in ordr:
    nb,cp=ap(b,p);v=-S(nb,o,d-1,-100000,-a,0 if cp else q+1)
    if v>a:a=v;bst=p
   bm=bst;d+=1
  except X:break
 return bm
def post(r,o):
 q=U.Request(E+r,data=json.dumps(o).encode(),headers={'Content-Type':'application/json'})
 return json.loads(U.urlopen(q).read())
E=os.environ['MAKEFUN_ENV_URL']
while True:
 g=post('/game',{})
 if g['status']=='done':
  print('done',g.get('wins'),g.get('draws'),g.get('losses'),file=sys.stderr);break
 while g['status']=='your_move':
  z=g['position'].split();b=list(z[0]);mv=''.join(NM[i] for i in root(b,z[1],int(z[2])))
  if mv not in g['legal_moves']:mv=g['legal_moves'][0]
  g=post('/move',{'game':g['game'],'move':mv})
 print('game',g.get('game'),g.get('outcome'),g.get('opponent_name'),file=sys.stderr)
