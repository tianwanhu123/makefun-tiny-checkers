import json,os,urllib.request as u
N=[[(s+d if 0<=s+d<64 and abs((s+d)%8-s%8)==1 else -1) for d in (7,9,-9,-7)] for s in range(64)]
M=100000
PM=tuple(s//8*6+3-abs(2*(s%8)-7)//2 for s in range(64))
DR=lambda v,w:range(4) if abs(v)==2 else range(2) if w>0 else range(2,4)
def K(v,w,l):return abs(v)==1 and (w>0 and l>55 or w<0 and l<8)
def J(b,s,w,p,c,o):
 v=b[s];f=0
 for d in DR(v,w):
  a=N[s][d]
  if a<0 or b[a]*w>=0:continue
  l=N[a][d]
  if l<0 or b[l]:continue
  x=b[a];b[a]=0;b[s]=0;b[l]=v;g=K(v,w,l)
  if g:b[l]=w*2
  p.append(l);c.append(a)
  if g:o.append((tuple(p),tuple(c)))
  else:J(b,l,w,p,c,o)
  p.pop();c.pop();b[l]=0;b[a]=x;b[s]=v;f=1
 if not f and len(p)>1:o.append((tuple(p),tuple(c)))
def G(b,w):
 o=[]
 for s,v in enumerate(b):
  if v*w>0:J(b,s,w,[s],[],o)
 if o:return o
 for s,v in enumerate(b):
  if v*w>0:
   for d in DR(v,w):
    l=N[s][d]
    if l>=0 and not b[l]:o.append(((s,l),()))
 return o
def P(b,m,w):
 p,c=m;v=b[p[0]];b[p[0]]=0
 for x in c:b[x]=0
 e=p[-1]
 if K(v,w,e):v=w*2
 b[e]=v
def E(b):
 s=0
 for i,v in enumerate(b):
  if v:
   x=(100 if abs(v)==1 else 300)+(PM[i] if v==1 else PM[63-i] if v==-1 else 6*(3-max(abs(i%8-7/2),abs(i//8-7/2))))
   s+=x if v>0 else -x
 return s
def O(b,m,w,t):
 def k(x):
  p,c=x
  if x==t:return 10**6
  if c:return 10000+sum(300 if abs(b[y])==2 else 100 for y in c)
  z=p[-1];return PM[z] if w>0 else PM[63-z]
 return sorted(m,key=k,reverse=True)
T={};ND=[0];LM=20000;Z=ValueError
def Y():
 ND[0]+=1
 if ND[0]>LM:raise Z
def Q(b,w,al,be,pl):
 Y()
 s=w*E(b)
 if s>=be:return be
 if s>al:al=s
 m=G(b,w)
 if not m:return -M+pl
 if not m[0][1]:return al
 for x in O(b,m,w,None):
  nb=b[:];P(nb,x,w)
  sc=-Q(nb,-w,-be,-al,pl+1)
  if sc>al:al=sc
  if al>=be:break
 return al
def S(b,w,d,al,be,pl):
 Y()
 k=(bytes(v+2 for v in b),w);e=T.get(k);t=None
 if e and abs(e[0])>=d:
  t=e[2]
  if e[0]>=0:return e[1],t
 if d<=0:return Q(b,w,al,be,pl),None
 mv=G(b,w)
 if not mv:return -M+pl,None
 mv=O(b,mv,w,t);bs=-M;bm=mv[0];a=al
 for x in mv:
  nb=b[:];P(nb,x,w)
  sc,_=S(nb,-w,d-1,-be,-a,pl+1);sc=-sc
  if sc>bs:bs,bm=sc,x
  if bs>a:a=bs
  if a>=be:break
 if len(T)>200000:T.clear()
 T[k]=(d if al<bs<be else -d,bs,bm)
 return bs,bm
def TH(b,w):
 T.clear()
 m=G(b,w)
 if not m:return None
 if len(m)==1:return m[0]
 bs=m[0]
 for d in range(1,13):
  ND[0]=0
  try:
   sc,mv=S(b,w,d,-M,M,0)
   if mv:bs=mv
   if abs(sc)>M-1000:break
  except Z:break
 return bs
U=os.getenv('MAKEFUN_ENV_URL','').rstrip('/')
def H(p,d):
 q=u.Request(U+p,data=json.dumps(d).encode(),method='POST',headers={'Content-Type':'application/json'})
 try:return json.load(u.urlopen(q,timeout=9))
 except u.HTTPError as r:raise SystemExit(p+': '+r.read().decode())
def B(t):
 s=t.split();b=[0]*64
 for i,c in enumerate(s[0]):
  if c!='.':b[i//4*8+(i%4)*2+(i//4)%2]=(1 if c.lower()=='b' else -1)*(2 if c.isupper() else 1)
 return b,1 if s[1]=='b' else -1
def V(m):return ''.join(chr(97+x%8)+str(x//8+1) for x in m)
if __name__=='__main__':
 while 1:
  g=H('/game',{})
  if g['status']=='done':break
  while g['status']=='your_move':
   b,w=B(g['position'])
   mv=TH(b,w)
   t=V(mv[0]) if mv else ''
   if t not in g['legal_moves']:t=g['legal_moves'][0]
   g=H('/move',{'game':g['game'],'move':t})
